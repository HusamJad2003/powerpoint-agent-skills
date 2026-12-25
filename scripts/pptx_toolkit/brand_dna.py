"""Brand DNA extractor and PPTX brand/contrast auditor for powerpoint-agent-skills.

Extraction mode:
    python scripts/pptx_toolkit/brand_dna.py <logo_image> [--name "Brand"]
        [--mode auto|light|dark] [--out-theme theme.json] [--out-dna brand_dna.json]

Audit mode:
    python scripts/pptx_toolkit/brand_dna.py --audit-pptx <deck.pptx>
        [--brand-dna brand_dna.json] [--strict]

Uses Pillow + NumPy when installed, with a pure-Pillow fallback when NumPy is absent.
Outputs 12-slot theme.json compatible directly with scripts/pptx_toolkit/apply_theme.js.
"""

from __future__ import annotations

import argparse
import colorsys
import json
import math
import sys
import zipfile
from pathlib import Path
from typing import Any

from PIL import Image, ImageFilter

_SCRIPT_DIR = Path(__file__).resolve().parent
if str(_SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPT_DIR))

from office.helpers.xml_compat import et_fromstring  # noqa: E402

try:
    import numpy as np

    HAS_NUMPY = True
except ImportError:
    np = None  # type: ignore[assignment]
    HAS_NUMPY = False

SLOTS = (
    "dk1",
    "lt1",
    "dk2",
    "lt2",
    "accent1",
    "accent2",
    "accent3",
    "accent4",
    "accent5",
    "accent6",
    "hlink",
    "folHlink",
)

STOCK_OFFICE_COLORS = {
    "4472C4": "Stock Office Accent Blue",
    "ED7D31": "Stock Office Accent Orange",
    "5B9BD5": "Stock Office Legacy Blue",
    "A5A5A5": "Stock Office Neutral Gray",
}

# Colorblind-safe Okabe-Ito-inspired fallback palette (no stock Office blue/orange)
OKABE_ITO_ANCHORS = [
    (0, 114, 178),    # Blue
    (213, 94, 0),     # Vermillion
    (0, 158, 115),    # Bluish Green
    (204, 121, 167),  # Reddish Purple
    (230, 159, 0),    # Amber
    (86, 180, 233),   # Sky Blue
]

SCHEME_ALIAS = {
    "tx1": "dk1",
    "tx2": "dk2",
    "bg1": "lt1",
    "bg2": "lt2",
}


def clamp_byte(v: float) -> int:
    return max(0, min(255, int(round(v))))


def rgb_to_hex(rgb: tuple[int, int, int]) -> str:
    return f"{clamp_byte(rgb[0]):02X}{clamp_byte(rgb[1]):02X}{clamp_byte(rgb[2]):02X}"


def hex_to_rgb(hx: str) -> tuple[int, int, int]:
    cleaned = hx.strip().lstrip("#")
    if len(cleaned) != 6:
        raise ValueError(f"Expected 6-digit hex color, got {hx!r}")
    return (int(cleaned[0:2], 16), int(cleaned[2:4], 16), int(cleaned[4:6], 16))


def relative_luminance(rgb: tuple[int, int, int]) -> float:
    """WCAG 2.2 relative luminance (0.0 black .. 1.0 white)."""

    def _chan(c: int) -> float:
        s = c / 255.0
        return s / 12.92 if s <= 0.04045 else ((s + 0.055) / 1.055) ** 2.4

    r, g, b = rgb
    return 0.2126 * _chan(r) + 0.7152 * _chan(g) + 0.0722 * _chan(b)


def contrast_ratio(c1: tuple[int, int, int], c2: tuple[int, int, int]) -> float:
    """WCAG 2.2 contrast ratio (>= 1.0, max 21.0)."""
    l1 = relative_luminance(c1)
    l2 = relative_luminance(c2)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def mix_rgb(
    base: tuple[int, int, int], target: tuple[int, int, int], weight_target: float
) -> tuple[int, int, int]:
    w = max(0.0, min(1.0, weight_target))
    return (
        clamp_byte(base[0] * (1.0 - w) + target[0] * w),
        clamp_byte(base[1] * (1.0 - w) + target[1] * w),
        clamp_byte(base[2] * (1.0 - w) + target[2] * w),
    )


def color_distance(a: tuple[int, int, int], b: tuple[int, int, int]) -> float:
    return math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2)


def ensure_contrast(
    fg: tuple[int, int, int], bg: tuple[int, int, int], min_ratio: float = 4.5
) -> tuple[int, int, int]:
    """Shift foreground lightness toward black or white until WCAG contrast >= min_ratio."""
    if contrast_ratio(fg, bg) >= min_ratio:
        return fg
    bg_lum = relative_luminance(bg)
    target = (0, 0, 0) if bg_lum > 0.35 else (255, 255, 255)
    # Binary search interpolation preserving hue direction
    lo, hi = 0.0, 1.0
    best = target
    for _ in range(18):
        mid = (lo + hi) / 2.0
        cand = mix_rgb(fg, target, mid)
        if contrast_ratio(cand, bg) >= min_ratio:
            best = cand
            hi = mid
        else:
            lo = mid
    return best


def _hsv_of(rgb: tuple[int, int, int]) -> tuple[float, float, float]:
    return colorsys.rgb_to_hsv(rgb[0] / 255.0, rgb[1] / 255.0, rgb[2] / 255.0)


def _rotate_hue(rgb: tuple[int, int, int], deg: float, s_scale: float = 1.0, v_scale: float = 1.0) -> tuple[int, int, int]:
    h, s, v = _hsv_of(rgb)
    h2 = (h + deg / 360.0) % 1.0
    s2 = max(0.0, min(1.0, s * s_scale))
    v2 = max(0.0, min(1.0, v * v_scale))
    r, g, b = colorsys.hsv_to_rgb(h2, s2, v2)
    return (clamp_byte(r * 255), clamp_byte(g * 255), clamp_byte(b * 255))


def _kmeans_rgb_numpy(pixels: Any, k: int = 6, iters: int = 12) -> list[tuple[tuple[int, int, int], int]]:
    """Deterministic farthest-first seeded k-means on RGB pixel array."""
    n = len(pixels)
    if n == 0:
        return []
    k = max(1, min(k, n))
    pts = pixels.astype(np.float64)
    # Deterministic subsample for speed
    if n > 8000:
        step = max(1, n // 8000)
        pts = pts[::step]
        n = len(pts)

    # Seed 0 = most saturated chromatic-ish pixel near median brightness
    centers = [pts[0].copy()]
    for _ in range(1, k):
        dists = np.min(
            np.stack([np.sum((pts - c) ** 2, axis=1) for c in centers], axis=1),
            axis=1,
        )
        idx = int(np.argmax(dists))
        if dists[idx] < 1.0:
            break
        centers.append(pts[idx].copy())

    centers_arr = np.stack(centers, axis=0)
    labels = np.zeros(n, dtype=np.int32)
    for _ in range(iters):
        dists = np.sum((pts[:, None, :] - centers_arr[None, :, :]) ** 2, axis=2)
        new_labels = np.argmin(dists, axis=1)
        if np.array_equal(new_labels, labels):
            break
        labels = new_labels
        for ci in range(len(centers_arr)):
            mask = labels == ci
            if np.any(mask):
                centers_arr[ci] = np.mean(pts[mask], axis=0)

    out: list[tuple[tuple[int, int, int], int]] = []
    for ci in range(len(centers_arr)):
        cnt = int(np.sum(labels == ci))
        if cnt > 0:
            c = centers_arr[ci]
            out.append(((clamp_byte(c[0]), clamp_byte(c[1]), clamp_byte(c[2])), cnt))
    out.sort(key=lambda item: item[1], reverse=True)
    return out


def _cluster_rgb_pillow(rgb_list: list[tuple[int, int, int]], k: int = 6) -> list[tuple[tuple[int, int, int], int]]:
    """Pure-Pillow fallback color clustering using median-cut quantization."""
    if not rgb_list:
        return []
    sample = rgb_list[:10000]
    w = min(100, len(sample))
    h = (len(sample) + w - 1) // w
    pad = sample + [sample[-1]] * (w * h - len(sample))
    img = Image.new("RGB", (w, h))
    img.putdata(pad)
    q = img.quantize(colors=max(1, min(k, len(set(sample)))), method=Image.Quantize.MEDIANCUT)
    palette = q.getpalette() or []
    counts = q.getcolors() or []
    out: list[tuple[tuple[int, int, int], int]] = []
    for cnt, idx in sorted(counts, reverse=True):
        base = idx * 3
        if base + 2 < len(palette):
            out.append(((palette[base], palette[base + 1], palette[base + 2]), int(cnt)))
    return out


def _cluster_colors(rgb_list: list[tuple[int, int, int]], k: int = 6) -> list[tuple[tuple[int, int, int], int]]:
    if not rgb_list:
        return []
    if HAS_NUMPY:
        return _kmeans_rgb_numpy(np.array(rgb_list, dtype=np.uint8), k=k)
    return _cluster_rgb_pillow(rgb_list, k=k)


def _dedupe_colors(
    weighted: list[tuple[tuple[int, int, int], int]], min_dist: float = 42.0
) -> list[tuple[tuple[int, int, int], int]]:
    kept: list[tuple[tuple[int, int, int], int]] = []
    for col, cnt in weighted:
        if all(color_distance(col, existing) >= min_dist for existing, _ in kept):
            kept.append((col, cnt))
    return kept


def _estimate_geometry_hints(rgba: Image.Image) -> dict[str, Any]:
    """Heuristic corner/stroke estimator from logo alpha/edge silhouette."""
    w, h = rgba.size
    alpha = rgba.split()[3]
    alpha_extrema = alpha.getextrema()
    if alpha_extrema[0] < 250:
        # Build binary foreground mask from alpha
        mask_img = alpha.point(lambda a: 255 if a >= 128 else 0)
    else:
        # Fall back to edge contrast against corner background color
        gray = rgba.convert("L")
        bg = gray.getpixel((0, 0))
        mask_img = gray.point(lambda px: 255 if abs(px - bg) > 22 else 0)

    bbox = mask_img.getbbox()
    if not bbox:
        return {
            "style": "balanced_corporate",
            "corner_radius_pt": 6,
            "stroke_pt": 1.25,
            "bbox_fill_ratio": 0.0,
            "corner_occupancy": 0.0,
            "ortho_edge_ratio": 0.0,
            "vision_inspection_required": True,
        }

    cropped = mask_img.crop(bbox)
    cw, ch = max(1, cropped.size[0]), max(1, cropped.size[1])
    scaled = cropped.resize((96, 96), Image.Resampling.NEAREST)
    data = list(scaled.getdata())
    fg_pixels = sum(1 for v in data if v > 127)
    fill_ratio = fg_pixels / float(len(data))

    # Measure corner occupancy across 4 corner 14x14 patches
    corner_total = 0
    corner_fg = 0
    patch = 14
    for cy in (0, 96 - patch):
        for cx in (0, 96 - patch):
            for y in range(cy, cy + patch):
                row_off = y * 96
                for x in range(cx, cx + patch):
                    corner_total += 1
                    if data[row_off + x] > 127:
                        corner_fg += 1
    corner_occ = corner_fg / max(1, corner_total)

    # Estimate orthogonal vs diagonal edge energy
    edges = scaled.filter(ImageFilter.FIND_EDGES)
    if HAS_NUMPY:
        arr = np.array(scaled, dtype=np.float32)
        gx = np.abs(arr[:, 1:] - arr[:, :-1])
        gy = np.abs(arr[1:, :] - arr[:-1, :])
        # Trim to shared shape
        gx_c = gx[:-1, :]
        gy_c = gy[:, :-1]
        mag = gx_c + gy_c
        edge_mask = mag > 20.0
        if np.any(edge_mask):
            ortho_mask = (gx_c < 0.25 * gy_c) | (gy_c < 0.25 * gx_c)
            ortho_ratio = float(np.sum(edge_mask & ortho_mask)) / float(np.sum(edge_mask))
        else:
            ortho_ratio = 0.5
    else:
        edge_data = list(edges.getdata())
        edge_count = sum(1 for v in edge_data if v > 30)
        ortho_ratio = 0.65 if corner_occ > 0.45 else (0.35 if edge_count > 600 else 0.5)

    # Classify geometry personality (circles/pills have low corner occupancy)
    if corner_occ <= 0.14 and fill_ratio < 0.86:
        style = "organic_rounded"
        corner_radius_pt = 14
        stroke_pt = 1.5
    elif corner_occ >= 0.45 or (ortho_ratio >= 0.72 and fill_ratio >= 0.45):
        style = "sharp_architectural"
        corner_radius_pt = 2
        stroke_pt = 1.0
    elif ortho_ratio <= 0.42:
        style = "organic_rounded"
        corner_radius_pt = 14
        stroke_pt = 1.5
    else:
        style = "balanced_corporate"
        corner_radius_pt = 6
        stroke_pt = 1.25

    return {
        "style": style,
        "corner_radius_pt": corner_radius_pt,
        "stroke_pt": stroke_pt,
        "bbox_fill_ratio": round(fill_ratio, 3),
        "corner_occupancy": round(corner_occ, 3),
        "ortho_edge_ratio": round(ortho_ratio, 3),
        "vision_inspection_required": True,
    }


def extract_brand_dna(
    image_path: Path, brand_name: str = "Brand", mode: str = "auto"
) -> tuple[dict[str, Any], dict[str, Any]]:
    """Extract 12-slot theme.json and rich brand_dna.json from a logo image."""
    with Image.open(image_path) as raw_img:
        rgba_orig = raw_img.convert("RGBA")
        orig_w, orig_h = rgba_orig.size

    aspect = round(orig_w / max(1, orig_h), 3)
    if aspect > 1.2:
        orientation = "landscape"
    elif aspect < 0.82:
        orientation = "portrait"
    else:
        orientation = "square"

    # Downsample for fast pixel stats
    rgba_small = rgba_orig.copy()
    rgba_small.thumbnail((256, 256), Image.Resampling.LANCZOS)
    pixels = list(rgba_small.getdata())

    has_transparency = any(a < 250 for _, _, _, a in pixels)
    opaque = [(r, g, b) for r, g, b, a in pixels if a >= 128]
    if not opaque:
        opaque = [(r, g, b) for r, g, b, _ in pixels] or [(30, 41, 59)]

    # If logo has no transparency, ignore near-white/near-black uniform outer background
    bg_samples = [
        rgba_small.getpixel((x, y))[:3]
        for x in (0, rgba_small.width - 1)
        for y in (0, rgba_small.height - 1)
    ]
    avg_bg = (
        int(sum(c[0] for c in bg_samples) / len(bg_samples)),
        int(sum(c[1] for c in bg_samples) / len(bg_samples)),
        int(sum(c[2] for c in bg_samples) / len(bg_samples)),
    )
    fg_pixels = opaque
    if not has_transparency:
        filtered_bg = [c for c in opaque if color_distance(c, avg_bg) > 28]
        if len(filtered_bg) >= max(20, int(0.03 * len(opaque))):
            fg_pixels = filtered_bg

    # Chromatic pixels exclude neutral whites, grays, and near-blacks
    chromatic: list[tuple[int, int, int]] = []
    for rgb in fg_pixels:
        _, sat, val = _hsv_of(rgb)
        if sat >= 0.18 and 0.06 < val < 0.96:
            chromatic.append(rgb)

    is_monochrome = len(chromatic) < max(15, int(0.04 * len(fg_pixels)))
    mean_lum = sum(relative_luminance(c) for c in fg_pixels) / max(1, len(fg_pixels))
    is_dark_logo = mean_lum < 0.45

    if mode == "auto":
        canvas_polarity = "light" if is_dark_logo else "dark"
    else:
        canvas_polarity = mode

    # Cluster brand colors
    if not is_monochrome:
        raw_clusters = _dedupe_colors(_cluster_colors(chromatic, k=6), min_dist=42.0)
        primary = raw_clusters[0][0]
        secondary = (
            raw_clusters[1][0]
            if len(raw_clusters) > 1
            else _rotate_hue(primary, 32, s_scale=0.72, v_scale=0.92)
        )
        accent = (
            raw_clusters[2][0]
            if len(raw_clusters) > 2
            else _rotate_hue(primary, 165, s_scale=0.88, v_scale=0.95)
        )
    else:
        # Monochrome logo: tasteful architectural slate-neutral system (zero Office blue/orange)
        mono_clusters = _dedupe_colors(_cluster_colors(fg_pixels, k=4), min_dist=36.0)
        primary = mono_clusters[0][0] if mono_clusters else (30, 41, 59)
        # Ensure primary isn't pure white on light mode or pure black on dark mode
        if canvas_polarity == "light" and relative_luminance(primary) > 0.65:
            primary = (30, 41, 59)
        elif canvas_polarity == "dark" and relative_luminance(primary) < 0.08:
            primary = (226, 232, 240)
        secondary = mix_rgb(primary, (100, 116, 139), 0.55)
        accent = (15, 118, 110) if canvas_polarity == "light" else (212, 175, 55)

    # Derive hue-tinted surfaces & core text/background tokens
    if canvas_polarity == "light":
        lt1 = (255, 255, 255)
        lt2 = mix_rgb(lt1, primary, 0.04)
        card_surface = mix_rgb(lt1, primary, 0.08)
        subtle_border = mix_rgb(lt1, primary, 0.14)
        dk1 = ensure_contrast(mix_rgb((15, 23, 42), primary, 0.12), lt1, min_ratio=7.0)
        dk2 = ensure_contrast(mix_rgb((51, 65, 85), primary, 0.18), lt2, min_ratio=4.5)
        hlink = ensure_contrast(primary, lt1, min_ratio=4.5)
        fol_hlink = ensure_contrast(_rotate_hue(primary, 24, v_scale=0.82), lt1, min_ratio=4.5)
    else:
        lt1 = mix_rgb((15, 20, 28), primary, 0.08)
        lt2 = mix_rgb(lt1, (255, 255, 255), 0.05)
        card_surface = mix_rgb(lt1, (255, 255, 255), 0.09)
        subtle_border = mix_rgb(lt1, (255, 255, 255), 0.18)
        dk1 = ensure_contrast((248, 250, 252), lt1, min_ratio=7.0)
        dk2 = ensure_contrast(mix_rgb((203, 213, 225), primary, 0.12), lt2, min_ratio=4.5)
        hlink = ensure_contrast(mix_rgb(accent, (255, 255, 255), 0.25), lt1, min_ratio=4.5)
        fol_hlink = ensure_contrast(mix_rgb(secondary, (255, 255, 255), 0.28), lt1, min_ratio=4.5)

    # Guard against accidental stock Office colors in generated accent slots
    def _avoid_stock(rgb: tuple[int, int, int]) -> tuple[int, int, int]:
        if rgb_to_hex(rgb) in STOCK_OFFICE_COLORS:
            return _rotate_hue(rgb, 14, s_scale=0.92, v_scale=0.88)
        return rgb

    accent1 = _avoid_stock(primary)
    accent2 = _avoid_stock(secondary)
    accent3 = _avoid_stock(accent)
    accent4 = _avoid_stock(_rotate_hue(primary, 42, s_scale=0.78, v_scale=0.92))
    accent5 = _avoid_stock(_rotate_hue(accent, -36, s_scale=0.8, v_scale=0.9))
    accent6 = _avoid_stock(mix_rgb(primary, (100, 116, 139), 0.45))

    theme_colors = {
        "dk1": rgb_to_hex(dk1),
        "lt1": rgb_to_hex(lt1),
        "dk2": rgb_to_hex(dk2),
        "lt2": rgb_to_hex(lt2),
        "accent1": rgb_to_hex(accent1),
        "accent2": rgb_to_hex(accent2),
        "accent3": rgb_to_hex(accent3),
        "accent4": rgb_to_hex(accent4),
        "accent5": rgb_to_hex(accent5),
        "accent6": rgb_to_hex(accent6),
        "hlink": rgb_to_hex(hlink),
        "folHlink": rgb_to_hex(fol_hlink),
    }

    theme_json = {
        "name": brand_name,
        "colors": theme_colors,
    }

    # Colorblind-safe chart ramp anchored in brand primary + Okabe-Ito tonal separation
    chart_ramp = [rgb_to_hex(accent1)]
    for anchor in OKABE_ITO_ANCHORS:
        hx = rgb_to_hex(_avoid_stock(anchor))
        if all(color_distance(hex_to_rgb(hx), hex_to_rgb(c)) >= 48.0 for c in chart_ramp):
            chart_ramp.append(hx)
        if len(chart_ramp) >= 6:
            break

    geometry_hints = _estimate_geometry_hints(rgba_orig)

    # Clearspace & placement anchors for 13.333" x 7.5" widescreen slide
    logo_max_w = 1.8 if orientation == "landscape" else (1.1 if orientation == "square" else 0.85)
    logo_h = round(logo_max_w / aspect, 3)
    if logo_h > 0.72:
        logo_h = 0.72
        logo_max_w = round(logo_h * aspect, 3)

    brand_dna = {
        "brand_name": brand_name,
        "source_image": str(image_path),
        "backend": "numpy+pillow" if HAS_NUMPY else "pillow-only",
        "is_monochrome_logo": is_monochrome,
        "theme": theme_json,
        "hue_tinted_surfaces": {
            "canvas_tint_4pct": rgb_to_hex(mix_rgb(lt1, primary, 0.04)),
            "card_surface_8pct": rgb_to_hex(card_surface),
            "subtle_border_14pct": rgb_to_hex(subtle_border),
        },
        "colorblind_safe_chart_ramp": chart_ramp,
        "wcag_contrast_audit": {
            "dk1_on_lt1": round(contrast_ratio(dk1, lt1), 2),
            "dk2_on_lt2": round(contrast_ratio(dk2, lt2), 2),
            "hlink_on_lt1": round(contrast_ratio(hlink, lt1), 2),
            "lt1_on_dk1": round(contrast_ratio(lt1, dk1), 2),
            "all_body_text_pass_aa": (
                contrast_ratio(dk1, lt1) >= 4.5
                and contrast_ratio(dk2, lt2) >= 4.5
                and contrast_ratio(hlink, lt1) >= 4.5
            ),
        },
        "logo_metrics": {
            "width": orig_w,
            "height": orig_h,
            "aspect_ratio": aspect,
            "orientation": orientation,
            "has_transparency": has_transparency,
            "mean_luminance": round(mean_lum, 3),
            "is_dark_logo": is_dark_logo,
            "recommended_canvas_polarity": canvas_polarity,
            "placement_ltr": {
                "anchor": "top_left",
                "x_in": 0.59,
                "y_in": 0.35,
                "w_in": logo_max_w,
                "h_in": logo_h,
                "min_clearspace_in": round(max(0.18, logo_h * 0.35), 3),
            },
            "placement_rtl": {
                "anchor": "top_right",
                "x_in": round(13.333 - 0.59 - logo_max_w, 3),
                "y_in": 0.35,
                "w_in": logo_max_w,
                "h_in": logo_h,
                "min_clearspace_in": round(max(0.18, logo_h * 0.35), 3),
            },
        },
        "geometry_hints": geometry_hints,
    }
    return theme_json, brand_dna


def _local(tag: str) -> str:
    return tag.rsplit("}", 1)[-1] if "}" in tag else tag


def _parse_theme_colors(theme_bytes: bytes) -> dict[str, str]:
    root = et_fromstring(theme_bytes)
    colors: dict[str, str] = {}
    for elem in root.iter():
        if _local(elem.tag) == "clrScheme":
            for child in elem:
                slot = _local(child.tag)
                if slot not in SLOTS:
                    continue
                for sub in child.iter():
                    if _local(sub.tag) == "srgbClr" and sub.get("val"):
                        colors[slot] = sub.get("val", "").upper()
                        break
                    if _local(sub.tag) == "sysClr" and sub.get("lastClr"):
                        colors[slot] = sub.get("lastClr", "").upper()
                        break
            break
    return colors


def _resolve_solid_fill_hex(parent_elem: Any, theme_colors: dict[str, str]) -> str | None:
    """Resolve direct <a:solidFill> child to a 6-digit uppercase hex string."""
    solid = next((c for c in parent_elem if _local(c.tag) == "solidFill"), None)
    if solid is None:
        return None
    for sub in solid:
        name = _local(sub.tag)
        if name == "srgbClr" and sub.get("val") and len(sub.get("val", "")) == 6:
            return sub.get("val", "").upper()
        if name == "schemeClr" and sub.get("val"):
            # Skip modified alpha/luminance transforms for conservative accuracy
            if any(_local(m.tag) in ("lumMod", "lumOff", "tint", "shade", "alpha") for m in sub):
                return None
            slot = SCHEME_ALIAS.get(sub.get("val", ""), sub.get("val", ""))
            return theme_colors.get(slot)
    return None


def audit_pptx_brand(
    pptx_path: Path, brand_dna_path: Path | None = None
) -> tuple[list[str], list[str]]:
    """Audit a .pptx file for rogue stock Office colors, theme drift, and text contrast issues."""
    if not pptx_path.is_file() or not zipfile.is_zipfile(pptx_path):
        return [f"{pptx_path}: not a valid ZIP/.pptx package"], []

    errors: list[str] = []
    warnings: list[str] = []

    expected_colors: dict[str, str] = {}
    allowed_hexes: set[str] = set()
    if brand_dna_path is not None:
        dna_data = json.loads(brand_dna_path.read_text(encoding="utf-8"))
        theme_obj = dna_data.get("theme", dna_data)
        expected_colors = {
            k: str(v).upper().lstrip("#")
            for k, v in (theme_obj.get("colors", theme_obj)).items()
            if k in SLOTS
        }
        allowed_hexes = set(expected_colors.values())
        for v in dna_data.get("hue_tinted_surfaces", {}).values():
            allowed_hexes.add(str(v).upper().lstrip("#"))
        for v in dna_data.get("colorblind_safe_chart_ramp", []):
            allowed_hexes.add(str(v).upper().lstrip("#"))

    with zipfile.ZipFile(pptx_path, "r") as zf:
        names = set(zf.namelist())
        theme_colors: dict[str, str] = {}
        theme_part = "ppt/theme/theme1.xml"
        if theme_part in names:
            theme_colors = _parse_theme_colors(zf.read(theme_part))

            # (a) Rogue stock Office colors in theme1.xml
            for slot, hx in theme_colors.items():
                if hx in STOCK_OFFICE_COLORS and hx not in allowed_hexes:
                    warnings.append(
                        f"{theme_part}: slot '{slot}' uses {hx} ({STOCK_OFFICE_COLORS[hx]}). "
                        f"Apply extracted brand theme via apply_theme.js."
                    )

            # (b) Theme drift vs brand_dna.json
            if expected_colors:
                for slot in SLOTS:
                    exp = expected_colors.get(slot)
                    got = theme_colors.get(slot)
                    if exp and got and exp != got:
                        errors.append(
                            f"{theme_part}: theme drift on slot '{slot}' "
                            f"(expected {exp}, found {got})"
                        )
        else:
            warnings.append(f"{pptx_path.name}: missing {theme_part}")

        # Scan slides for rogue stock colors and text-on-solid-fill contrast violations
        slide_parts = sorted(
            n for n in names if n.startswith("ppt/slides/slide") and n.endswith(".xml")
        )
        for slide_name in slide_parts:
            root = et_fromstring(zf.read(slide_name))

            # (a) Slide-level rogue stock hex hits
            rogue_found: set[str] = set()
            for elem in root.iter():
                if _local(elem.tag) == "srgbClr":
                    val = (elem.get("val") or "").upper()
                    if val in STOCK_OFFICE_COLORS and val not in allowed_hexes:
                        rogue_found.add(val)
            if rogue_found:
                joined = ", ".join(sorted(rogue_found))
                warnings.append(
                    f"{slide_name}: contains rogue stock Office color(s): {joined}"
                )

            # (c) Shape solid fill vs run text solid fill contrast
            for sp in root.iter():
                if _local(sp.tag) != "sp":
                    continue
                sp_pr = next((c for c in sp if _local(c.tag) == "spPr"), None)
                tx_body = next((c for c in sp if _local(c.tag) == "txBody"), None)
                if sp_pr is None or tx_body is None:
                    continue
                bg_hex = _resolve_solid_fill_hex(sp_pr, theme_colors)
                if not bg_hex:
                    continue
                bg_rgb = hex_to_rgb(bg_hex)

                for run in tx_body.iter():
                    if _local(run.tag) != "r":
                        continue
                    r_pr = next((c for c in run if _local(c.tag) == "rPr"), None)
                    t_elem = next((c for c in run if _local(c.tag) == "t"), None)
                    if r_pr is None or t_elem is None or not (t_elem.text or "").strip():
                        continue
                    fg_hex = _resolve_solid_fill_hex(r_pr, theme_colors)
                    if not fg_hex:
                        continue
                    fg_rgb = hex_to_rgb(fg_hex)
                    sz_raw = r_pr.get("sz")
                    sz = int(sz_raw) if (sz_raw and sz_raw.isdigit()) else 1400
                    is_bold = r_pr.get("b", "0") in ("1", "true")
                    is_large = sz >= 1800 or (sz >= 1400 and is_bold)
                    min_req = 3.0 if is_large else 4.5
                    ratio = contrast_ratio(fg_rgb, bg_rgb)
                    if ratio < min_req:
                        snippet = (t_elem.text or "").strip()[:30]
                        warnings.append(
                            f"{slide_name}: low contrast {ratio:.2f}:1 (< {min_req:.1f}:1) "
                            f"for text {snippet!r} (#{fg_hex} on #{bg_hex})"
                        )

    return errors, warnings


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Extract Brand DNA & 12-slot theme.json from a logo, or audit a .pptx deck."
    )
    parser.add_argument("logo_image", nargs="?", help="Input logo image (PNG/JPG/WEBP)")
    parser.add_argument("--name", default="Brand", help="Brand display name for theme.json")
    parser.add_argument(
        "--mode",
        choices=("auto", "light", "dark"),
        default="auto",
        help="Target canvas polarity (default: auto from logo luminance)",
    )
    parser.add_argument("--out-theme", default=None, help="Output path for 12-slot theme.json")
    parser.add_argument("--out-dna", default=None, help="Output path for brand_dna.json")
    parser.add_argument(
        "--audit-pptx",
        default=None,
        help="Audit an existing .pptx for stock Office colors, theme drift, and contrast issues",
    )
    parser.add_argument(
        "--brand-dna",
        default=None,
        help="Optional brand_dna.json to check theme drift against during --audit-pptx",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Treat warnings as fatal errors (exit 1) during --audit-pptx",
    )
    args = parser.parse_args()

    if args.audit_pptx:
        deck_path = Path(args.audit_pptx)
        dna_path = Path(args.brand_dna) if args.brand_dna else None
        errors, warnings = audit_pptx_brand(deck_path, dna_path)
        for w in warnings:
            print(f"WARNING - {w}")
        for e in errors:
            print(f"ERROR - {e}")
        if errors or (args.strict and warnings):
            sys.exit(1)
        print(f"OK - Brand audit clean ({len(errors)} error(s), {len(warnings)} warning(s))")
        sys.exit(0)

    if not args.logo_image:
        parser.error("Provide a <logo_image> path for extraction, or use --audit-pptx <deck.pptx>.")

    logo_path = Path(args.logo_image)
    if not logo_path.is_file():
        sys.exit(f"Error: logo image not found: {logo_path}")

    theme_json, brand_dna = extract_brand_dna(logo_path, brand_name=args.name, mode=args.mode)

    if args.out_theme:
        out_t = Path(args.out_theme)
        out_t.parent.mkdir(parents=True, exist_ok=True)
        out_t.write_text(json.dumps(theme_json, indent=2), encoding="utf-8")
        print(f"Wrote theme -> {out_t}")

    if args.out_dna:
        out_d = Path(args.out_dna)
        out_d.parent.mkdir(parents=True, exist_ok=True)
        out_d.write_text(json.dumps(brand_dna, indent=2), encoding="utf-8")
        print(f"Wrote Brand DNA -> {out_d}")

    if not args.out_theme and not args.out_dna:
        print(json.dumps(brand_dna, indent=2))
    else:
        wcag = brand_dna["wcag_contrast_audit"]
        geom = brand_dna["geometry_hints"]
        lm = brand_dna["logo_metrics"]
        print(
            f"Brand DNA '{args.name}': polarity={lm['recommended_canvas_polarity']}, "
            f"accent1={theme_json['colors']['accent1']}, geometry={geom['style']} "
            f"(r={geom['corner_radius_pt']}pt, stroke={geom['stroke_pt']}pt), "
            f"WCAG_AA={wcag['all_body_text_pass_aa']} "
            f"(dk1/lt1={wcag['dk1_on_lt1']}:1)"
        )


if __name__ == "__main__":
    main()
