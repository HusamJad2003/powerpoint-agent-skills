#!/usr/bin/env python3
"""Brand-DNA-powered 16-scene PowerPoint composer (LTR + Arabic RTL + Morph + 3D).

Generates schema-valid, 16:9 widescreen (13.333" x 7.5") multi-slide PowerPoint decks
using native OOXML geometry, <p159:morph option="byObject"/> with <mc:Fallback><p:fade/></mc:Fallback>,
genuine <a:scene3d>/<a:sp3d> 3D perspective & extrusions, native editable charts,
Brand DNA color/geometry injection, and clean ZIP packing (0 dir entries, ZIP_STORED
[Content_Types].xml).

Usage:
    python scripts/pptx_toolkit/scene_composer.py --list-scenes [--json]
    python scripts/pptx_toolkit/scene_composer.py --demo --brand-dna dna.json -o out_en.pptx
    python scripts/pptx_toolkit/scene_composer.py --demo --brand-dna dna.json --rtl -o out_ar.pptx
    python scripts/pptx_toolkit/scene_composer.py --scenes bento_morph_drilldown,scqa_executive_decision -o sel.pptx
"""

from __future__ import annotations

import argparse
import json
import math
import sys
import tempfile
import zipfile
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable

from lxml import etree
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

_SCRIPT_DIR = Path(__file__).resolve().parent
if str(_SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPT_DIR))

from office.helpers import rezip, safe_extract  # noqa: E402

# ---------------------------------------------------------------------------
# OOXML Namespaces & Canvas Constants
# ---------------------------------------------------------------------------
A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
P_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"
C_NS = "http://schemas.openxmlformats.org/drawingml/2006/chart"
MC_NS = "http://schemas.openxmlformats.org/markup-compatibility/2006"
P14_NS = "http://schemas.microsoft.com/office/powerpoint/2010/main"
P159_NS = "http://schemas.microsoft.com/office/powerpoint/2015/09/main"

SLIDE_W_IN = 13.333
SLIDE_H_IN = 7.5
EMU_PER_IN = 914400
EMU_PER_PT = 12700

FONT_EN = "Segoe UI"
FONT_EN_BOLD = "Segoe UI Semibold"
FONT_AR = "Tahoma"
FONT_MONO = "Consolas"

THEME_SLOTS = (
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

# Default non-Office editorial palette (used when --brand-dna is omitted)
DEFAULT_BRAND_DNA: dict[str, Any] = {
    "brand_name": "Editorial Studio",
    "theme": {
        "name": "Editorial Studio",
        "colors": {
            "dk1": "0F172A",
            "lt1": "FFFFFF",
            "dk2": "334155",
            "lt2": "F4F7FA",
            "accent1": "0B5D7A",
            "accent2": "0F766E",
            "accent3": "C26A18",
            "accent4": "287271",
            "accent5": "7C3A5C",
            "accent6": "4E6E81",
            "hlink": "0B5D7A",
            "folHlink": "287271",
        },
    },
    "hue_tinted_surfaces": {
        "canvas_tint_4pct": "F4F7FA",
        "card_surface_8pct": "E9F0F4",
        "subtle_border_14pct": "D6E2E9",
    },
    "colorblind_safe_chart_ramp": [
        "0B5D7A",
        "D55E00",
        "009E73",
        "CC79A7",
        "E69F00",
        "56B4E9",
    ],
    "logo_metrics": {"recommended_canvas_polarity": "light"},
    "geometry_hints": {
        "style": "balanced_corporate",
        "corner_radius_pt": 6,
        "stroke_pt": 1.25,
    },
}

_SHAPE_ID_SEQ = 50000


def _next_id() -> str:
    global _SHAPE_ID_SEQ
    _SHAPE_ID_SEQ += 1
    return str(_SHAPE_ID_SEQ)


def _pos_angle(deg: float) -> str:
    return str(int(round((deg % 360.0) * 60000.0)) % 21600000)


# ---------------------------------------------------------------------------
# Color & WCAG Contrast Utilities
# ---------------------------------------------------------------------------
def _clean_hex(hx: str) -> str:
    h = str(hx).strip().lstrip("#").upper()
    if len(h) != 6 or any(c not in "0123456789ABCDEF" for c in h):
        raise ValueError(f"Expected 6-digit hex color, got {hx!r}")
    return h


def _hex_to_rgb_tuple(hx: str) -> tuple[int, int, int]:
    h = _clean_hex(hx)
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def _rgb_to_hex(rgb: tuple[int, int, int]) -> str:
    return f"{max(0, min(255, int(round(rgb[0])))):02X}{max(0, min(255, int(round(rgb[1])))):02X}{max(0, min(255, int(round(rgb[2])))):02X}"


def _to_pptx_color(hx_or_rgb: str | tuple[int, int, int]) -> RGBColor:
    if isinstance(hx_or_rgb, str):
        r, g, b = _hex_to_rgb_tuple(hx_or_rgb)
    else:
        r, g, b = hx_or_rgb
    return RGBColor(r, g, b)


def _mix_hex(base_hex: str, target_hex: str, w_target: float) -> str:
    w = max(0.0, min(1.0, w_target))
    br, bg, bb = _hex_to_rgb_tuple(base_hex)
    tr, tg, tb = _hex_to_rgb_tuple(target_hex)
    return _rgb_to_hex((br * (1 - w) + tr * w, bg * (1 - w) + tg * w, bb * (1 - w) + tb * w))


def _luminance(hx: str) -> float:
    def _ch(v: int) -> float:
        s = v / 255.0
        return s / 12.92 if s <= 0.04045 else ((s + 0.055) / 1.055) ** 2.4

    r, g, b = _hex_to_rgb_tuple(hx)
    return 0.2126 * _ch(r) + 0.7152 * _ch(g) + 0.0722 * _ch(b)


def _contrast_ratio(fg_hex: str, bg_hex: str) -> float:
    l1, l2 = _luminance(fg_hex), _luminance(bg_hex)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def _safe_ink(bg_hex: str, preferred_hex: str | None = None, min_ratio: float = 4.8) -> str:
    """Guarantee WCAG contrast >= min_ratio between ink and background hex."""
    bg = _clean_hex(bg_hex)
    if preferred_hex:
        pref = _clean_hex(preferred_hex)
        if _contrast_ratio(pref, bg) >= min_ratio:
            return pref
    dark = "0F172A"
    light = "FFFFFF"
    best = light if _contrast_ratio(light, bg) >= _contrast_ratio(dark, bg) else dark
    if preferred_hex:
        pref = _clean_hex(preferred_hex)
        target = best
        lo, hi = 0.0, 1.0
        chosen = target
        for _ in range(16):
            mid = (lo + hi) / 2.0
            cand = _mix_hex(pref, target, mid)
            if _contrast_ratio(cand, bg) >= min_ratio:
                chosen = cand
                hi = mid
            else:
                lo = mid
        return chosen
    return best


def _darken(hx: str, factor: float = 0.28) -> str:
    return _mix_hex(hx, "000000", factor)


def _lighten(hx: str, factor: float = 0.25) -> str:
    return _mix_hex(hx, "FFFFFF", factor)


# ---------------------------------------------------------------------------
# Brand Palette Context
# ---------------------------------------------------------------------------
@dataclass
class BrandCtx:
    dna: dict[str, Any]
    rtl: bool
    name: str
    polarity: str
    colors: dict[str, str]
    bg: str
    bg_tint: str
    card: str
    border: str
    ink: str
    ink_muted: str
    accent1: str
    accent2: str
    accent3: str
    accent4: str
    accent5: str
    accent6: str
    ramp: list[str]
    corner_pt: float
    stroke_pt: float

    def font_main(self) -> str:
        return FONT_AR if self.rtl else FONT_EN

    def font_bold(self) -> str:
        return FONT_AR if self.rtl else FONT_EN_BOLD

    def x(self, x_in: float, w_in: float) -> float:
        """Mirror horizontal coordinate cleanly in RTL mode."""
        return (SLIDE_W_IN - x_in - w_in) if self.rtl else x_in

    def align_lead(self) -> PP_ALIGN:
        return PP_ALIGN.RIGHT if self.rtl else PP_ALIGN.LEFT

    def align_trail(self) -> PP_ALIGN:
        return PP_ALIGN.LEFT if self.rtl else PP_ALIGN.RIGHT

    def rad_adj(self, w_in: float, h_in: float, scale: float = 1.0) -> float:
        min_pt = max(12.0, min(w_in, h_in) * 72.0)
        return max(0.02, min(0.42, (self.corner_pt * scale) / min_pt))

    def tr(self, en_text: str, ar_text: str) -> str:
        return ar_text if self.rtl else en_text


def build_brand_ctx(brand_dna: dict[str, Any] | None, rtl: bool) -> BrandCtx:
    dna = brand_dna if brand_dna else DEFAULT_BRAND_DNA
    theme_obj = dna.get("theme", dna)
    raw_colors = theme_obj.get("colors", {})
    colors: dict[str, str] = {}
    for slot in THEME_SLOTS:
        fallback = DEFAULT_BRAND_DNA["theme"]["colors"][slot]
        colors[slot] = _clean_hex(raw_colors.get(slot, fallback))

    polarity = dna.get("logo_metrics", {}).get("recommended_canvas_polarity")
    if polarity not in ("light", "dark"):
        polarity = "light" if _luminance(colors["lt1"]) >= 0.5 else "dark"

    surfaces = dna.get("hue_tinted_surfaces", {})
    bg = colors["lt1"]
    bg_tint = _clean_hex(surfaces.get("canvas_tint_4pct", colors["lt2"]))
    card = _clean_hex(
        surfaces.get("card_surface_8pct", _mix_hex(bg, colors["accent1"], 0.07))
    )
    border = _clean_hex(
        surfaces.get("subtle_border_14pct", _mix_hex(bg, colors["accent1"], 0.16))
    )

    ink = _safe_ink(bg, colors["dk1"], min_ratio=7.0)
    ink_muted = _safe_ink(bg_tint, colors["dk2"], min_ratio=4.8)

    raw_ramp = dna.get("colorblind_safe_chart_ramp") or []
    ramp = [_clean_hex(c) for c in raw_ramp if c] or [
        colors["accent1"],
        colors["accent2"],
        colors["accent3"],
        colors["accent4"],
        colors["accent5"],
        colors["accent6"],
    ]

    geom = dna.get("geometry_hints", {})
    corner_pt = float(geom.get("corner_radius_pt", 6))
    stroke_pt = float(geom.get("stroke_pt", 1.25))

    return BrandCtx(
        dna=dna,
        rtl=rtl,
        name=str(dna.get("brand_name") or theme_obj.get("name") or "Brand"),
        polarity=polarity,
        colors=colors,
        bg=bg,
        bg_tint=bg_tint,
        card=card,
        border=border,
        ink=ink,
        ink_muted=ink_muted,
        accent1=colors["accent1"],
        accent2=colors["accent2"],
        accent3=colors["accent3"],
        accent4=colors["accent4"],
        accent5=colors["accent5"],
        accent6=colors["accent6"],
        ramp=ramp,
        corner_pt=corner_pt,
        stroke_pt=stroke_pt,
    )


# ---------------------------------------------------------------------------
# OOXML Theme, Transitions & Effects Helpers
# ---------------------------------------------------------------------------
def _apply_theme_xml(pptx_path: Path, ctx: BrandCtx) -> None:
    """Inject all 12 exact Brand DNA color slots into ppt/theme/theme1.xml and repack cleanly."""
    with tempfile.TemporaryDirectory() as td:
        unpacked = Path(td)
        with zipfile.ZipFile(pptx_path, "r") as zf:
            safe_extract(zf, unpacked)

        theme_file = unpacked / "ppt" / "theme" / "theme1.xml"
        if theme_file.is_file():
            tree = etree.parse(str(theme_file))
            root = tree.getroot()
            theme_el = root
            theme_el.set("name", ctx.name)
            clr_scheme = root.find(f".//{{{A_NS}}}clrScheme")
            if clr_scheme is not None:
                clr_scheme.set("name", ctx.name)
                for slot in THEME_SLOTS:
                    node = clr_scheme.find(f"{{{A_NS}}}{slot}")
                    if node is None:
                        continue
                    for ch in list(node):
                        node.remove(ch)
                    srgb = etree.SubElement(node, f"{{{A_NS}}}srgbClr")
                    srgb.set("val", ctx.colors[slot])
            theme_file.write_bytes(
                etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)
            )

        rezip(unpacked, pptx_path)


def _clear_transitions(slide) -> None:
    sld = slide._element
    for ch in list(sld):
        if ch.tag == f"{{{P_NS}}}transition":
            sld.remove(ch)
        elif ch.tag == f"{{{MC_NS}}}AlternateContent" and (
            ch.find(f".//{{{P159_NS}}}morph") is not None
            or ch.find(f".//{{{P_NS}}}transition") is not None
        ):
            sld.remove(ch)


def _insert_transition_node(slide, el) -> None:
    sld = slide._element
    clr = sld.find(f"{{{P_NS}}}clrMapOvr")
    if clr is not None:
        idx = list(sld).index(clr) + 1
    else:
        csld = sld.find(f"{{{P_NS}}}cSld")
        idx = list(sld).index(csld) + 1 if csld is not None else len(sld)
    sld.insert(idx, el)


def inject_morph(slide, duration_ms: int = 900, adv_ms: int = 0) -> None:
    """Inject schema-valid <mc:AlternateContent><p159:morph option='byObject'/> + <mc:Fallback><p:fade/>."""
    _clear_transitions(slide)
    spd = "fast" if duration_ms <= 650 else ("med" if duration_ms <= 1200 else "slow")
    adv_attr = f' advTm="{adv_ms}"' if adv_ms > 0 else ""
    xml = (
        f'<mc:AlternateContent xmlns:mc="{MC_NS}" xmlns:p="{P_NS}" xmlns:p159="{P159_NS}">'
        f'<mc:Choice Requires="p159">'
        f'<p:transition spd="{spd}" advClick="1"{adv_attr} p14:dur="{duration_ms}" xmlns:p14="{P14_NS}">'
        f'<p159:morph option="byObject"/>'
        f"</p:transition>"
        f"</mc:Choice>"
        f"<mc:Fallback>"
        f'<p:transition spd="{spd}" advClick="1"{adv_attr}>'
        f"<p:fade/>"
        f"</p:transition>"
        f"</mc:Fallback>"
        f"</mc:AlternateContent>"
    )
    _insert_transition_node(slide, etree.fromstring(xml))


def inject_fade(slide, duration_ms: int = 500) -> None:
    _clear_transitions(slide)
    xml = (
        f'<p:transition xmlns:p="{P_NS}" xmlns:p14="{P14_NS}" spd="fast" advClick="1" p14:dur="{duration_ms}">'
        f"<p:fade/>"
        f"</p:transition>"
    )
    _insert_transition_node(slide, etree.fromstring(xml))


def set_bg(slide, hex_color: str) -> None:
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = _to_pptx_color(hex_color)


def _strip_effect_ref(shape) -> None:
    style = shape._element.find(f"{{{P_NS}}}style")
    if style is not None:
        eff_ref = style.find(f"{{{A_NS}}}effectRef")
        if eff_ref is not None:
            eff_ref.set("idx", "0")


def _ensure_effect_lst(spPr):
    eff = spPr.find(f"{{{A_NS}}}effectLst")
    if eff is None:
        # Insert before scene3d/sp3d/extLst to preserve CT_ShapeProperties sequence
        eff = etree.Element(f"{{{A_NS}}}effectLst")
        insert_idx = len(spPr)
        for i, ch in enumerate(spPr):
            if ch.tag in (f"{{{A_NS}}}scene3d", f"{{{A_NS}}}sp3d", f"{{{A_NS}}}extLst"):
                insert_idx = i
                break
        spPr.insert(insert_idx, eff)
    return eff


def set_fill_alpha(shape, alpha_pct: int) -> None:
    spPr = shape._element.spPr
    solid = spPr.find(f"{{{A_NS}}}solidFill")
    if solid is None or len(solid) == 0:
        return
    clr = solid[0]
    for old in clr.findall(f"{{{A_NS}}}alpha"):
        clr.remove(old)
    a = etree.SubElement(clr, f"{{{A_NS}}}alpha")
    a.set("val", str(max(0, min(100, int(alpha_pct))) * 1000))


def set_line_alpha(shape, alpha_pct: int) -> None:
    spPr = shape._element.spPr
    ln = spPr.find(f"{{{A_NS}}}ln")
    if ln is None:
        return
    solid = ln.find(f"{{{A_NS}}}solidFill")
    if solid is None or len(solid) == 0:
        return
    clr = solid[0]
    for old in clr.findall(f"{{{A_NS}}}alpha"):
        clr.remove(old)
    a = etree.SubElement(clr, f"{{{A_NS}}}alpha")
    a.set("val", str(max(0, min(100, int(alpha_pct))) * 1000))


def add_shadow(
    shape,
    blur_pt: float = 12,
    dist_pt: float = 4,
    alpha_pct: int = 18,
    hex_color: str = "000000",
    dir_deg: float = 90,
) -> None:
    eff = _ensure_effect_lst(shape._element.spPr)
    shdw = etree.SubElement(eff, f"{{{A_NS}}}outerShdw")
    shdw.set("blurRad", str(int(blur_pt * EMU_PER_PT)))
    shdw.set("dist", str(int(dist_pt * EMU_PER_PT)))
    shdw.set("dir", _pos_angle(dir_deg))
    shdw.set("algn", "ctr")
    shdw.set("rotWithShape", "0")
    srgb = etree.SubElement(shdw, f"{{{A_NS}}}srgbClr")
    srgb.set("val", _clean_hex(hex_color))
    alp = etree.SubElement(srgb, f"{{{A_NS}}}alpha")
    alp.set("val", str(int(alpha_pct * 1000)))


def add_3d(
    shape,
    lat_deg: float = 8,
    lon_deg: float = -18,
    rev_deg: float = 1.5,
    depth_pt: float = 12,
    extrusion_hex: str = "1E293B",
    bevel_prst: str = "circle",
) -> None:
    """Attach schema-valid <a:scene3d> and <a:sp3d> in exact CT_ShapeProperties order."""
    spPr = shape._element.spPr
    for tag in ("scene3d", "sp3d"):
        old = spPr.find(f"{{{A_NS}}}{tag}")
        if old is not None:
            spPr.remove(old)

    _ensure_effect_lst(spPr)

    ext_lst = spPr.find(f"{{{A_NS}}}extLst")
    insert_at = list(spPr).index(ext_lst) if ext_lst is not None else len(spPr)

    scene3d = etree.Element(f"{{{A_NS}}}scene3d")
    cam = etree.SubElement(scene3d, f"{{{A_NS}}}camera")
    cam.set("prst", "perspectiveRelaxedModerately")
    rot = etree.SubElement(cam, f"{{{A_NS}}}rot")
    rot.set("lat", _pos_angle(lat_deg))
    rot.set("lon", _pos_angle(lon_deg))
    rot.set("rev", _pos_angle(rev_deg))
    lgt = etree.SubElement(scene3d, f"{{{A_NS}}}lightRig")
    lgt.set("rig", "threePt")
    lgt.set("dir", "t")

    sp3d = etree.Element(f"{{{A_NS}}}sp3d")
    sp3d.set("extrusionH", str(int(depth_pt * EMU_PER_PT)))
    bevel_t = etree.SubElement(sp3d, f"{{{A_NS}}}bevelT")
    bevel_t.set("w", str(int(3.0 * EMU_PER_PT)))
    bevel_t.set("h", str(int(1.8 * EMU_PER_PT)))
    bevel_t.set("prst", bevel_prst)
    ext_clr = etree.SubElement(sp3d, f"{{{A_NS}}}extrusionClr")
    srgb = etree.SubElement(ext_clr, f"{{{A_NS}}}srgbClr")
    srgb.set("val", _clean_hex(extrusion_hex))

    spPr.insert(insert_at, scene3d)
    spPr.insert(insert_at + 1, sp3d)


def set_grad_fill(
    shape,
    hex1: str,
    hex2: str,
    angle_deg: float = 90.0,
    alpha1: int = 100,
    alpha2: int = 100,
) -> None:
    spPr = shape._element.spPr
    for tag in ("noFill", "solidFill", "gradFill"):
        old = spPr.find(f"{{{A_NS}}}{tag}")
        if old is not None:
            spPr.remove(old)
    grad = etree.Element(f"{{{A_NS}}}gradFill")
    grad.set("rotWithShape", "1")
    gsLst = etree.SubElement(grad, f"{{{A_NS}}}gsLst")
    for pos, hx, alp in ((0, hex1, alpha1), (100000, hex2, alpha2)):
        gs = etree.SubElement(gsLst, f"{{{A_NS}}}gs")
        gs.set("pos", str(pos))
        srgb = etree.SubElement(gs, f"{{{A_NS}}}srgbClr")
        srgb.set("val", _clean_hex(hx))
        if alp < 100:
            a = etree.SubElement(srgb, f"{{{A_NS}}}alpha")
            a.set("val", str(int(alp * 1000)))
    lin = etree.SubElement(grad, f"{{{A_NS}}}lin")
    lin.set("ang", _pos_angle(angle_deg))
    lin.set("scaled", "1")

    ln = spPr.find(f"{{{A_NS}}}ln")
    if ln is not None:
        spPr.insert(list(spPr).index(ln), grad)
    else:
        spPr.append(grad)


# ---------------------------------------------------------------------------
# Shape & Typography Builders (RTL-Safe + Contrast-Verified)
# ---------------------------------------------------------------------------
def _apply_run_style(
    p,
    text: str,
    ctx: BrandCtx,
    size: float = 13,
    hex_color: str | None = None,
    bold: bool = False,
    italic: bool = False,
    align: PP_ALIGN | None = None,
    line_spacing: float = 1.16,
    mono: bool = False,
) -> None:
    if align is None:
        align = ctx.align_lead()
    p.alignment = align
    p.line_spacing = line_spacing
    p.space_before = Pt(0)
    p.space_after = Pt(0)

    has_rtl = any("\u0600" <= ch <= "\u06FF" for ch in text)
    pPr = p._p.get_or_add_pPr()
    pPr.set("rtl", "1" if (ctx.rtl and has_rtl) else "0")
    algn_map = {
        PP_ALIGN.LEFT: "l",
        PP_ALIGN.RIGHT: "r",
        PP_ALIGN.CENTER: "ctr",
        PP_ALIGN.JUSTIFY: "just",
    }
    pPr.set("algn", algn_map[align])

    run = p.add_run()
    run.text = text
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = _to_pptx_color(hex_color or ctx.ink)
    fname = FONT_MONO if (mono and not has_rtl) else (ctx.font_bold() if bold else ctx.font_main())
    run.font.name = fname

    rPr = run._r.get_or_add_rPr()
    rPr.set("lang", "ar-SA" if has_rtl else "en-US")
    for tag in ("latin", "ea", "cs"):
        el = rPr.find(f"{{{A_NS}}}{tag}")
        if el is None:
            el = etree.SubElement(rPr, f"{{{A_NS}}}{tag}")
        el.set("typeface", FONT_AR if (tag == "cs" and has_rtl) else fname)


def add_rect(
    slide,
    ctx: BrandCtx,
    x: float,
    y: float,
    w: float,
    h: float,
    shape_type=MSO_SHAPE.RECTANGLE,
    fill_hex: str | None = None,
    line_hex: str | None = None,
    line_pt: float | None = None,
    alpha_pct: int = 100,
    line_alpha_pct: int = 100,
    radius: float | None = None,
    rot_deg: float = 0.0,
    name: str | None = None,
    mirror: bool = True,
):
    px = ctx.x(x, w) if mirror else x
    sh = slide.shapes.add_shape(shape_type, Inches(px), Inches(y), Inches(w), Inches(h))
    _strip_effect_ref(sh)
    if fill_hex is None:
        sh.fill.background()
    else:
        sh.fill.solid()
        sh.fill.fore_color.rgb = _to_pptx_color(fill_hex)
        if alpha_pct < 100:
            set_fill_alpha(sh, alpha_pct)
    if line_hex is None:
        sh.line.fill.background()
    else:
        sh.line.color.rgb = _to_pptx_color(line_hex)
        sh.line.width = Pt(line_pt if line_pt is not None else ctx.stroke_pt)
        if line_alpha_pct < 100:
            set_line_alpha(sh, line_alpha_pct)
    if radius is not None and len(sh.adjustments) > 0:
        sh.adjustments[0] = max(0.0, min(0.5, radius))
    if rot_deg != 0.0:
        sh.rotation = ((-rot_deg if (ctx.rtl and mirror) else rot_deg) % 360.0)
    if name:
        sh.name = name
    return sh


def add_label(
    slide,
    ctx: BrandCtx,
    x: float,
    y: float,
    w: float,
    h: float,
    text: str,
    size: float = 13,
    hex_color: str | None = None,
    bg_hex_for_contrast: str | None = None,
    bold: bool = False,
    italic: bool = False,
    align: PP_ALIGN | None = None,
    anchor: MSO_ANCHOR = MSO_ANCHOR.TOP,
    line_spacing: float = 1.15,
    mono: bool = False,
    rot_deg: float = 0.0,
    name: str | None = None,
    mirror: bool = True,
):
    px = ctx.x(x, w) if mirror else x
    tb = slide.shapes.add_textbox(Inches(px), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = Inches(0.02)
    tf.margin_right = Inches(0.02)
    tf.margin_top = Inches(0.0)
    tf.margin_bottom = Inches(0.0)
    bg_ref = bg_hex_for_contrast or ctx.bg
    min_r = 3.2 if (size >= 18 or (size >= 14 and bold)) else 4.8
    safe = _safe_ink(bg_ref, hex_color or ctx.ink, min_ratio=min_r)
    _apply_run_style(
        tf.paragraphs[0],
        text,
        ctx,
        size=size,
        hex_color=safe,
        bold=bold,
        italic=italic,
        align=align,
        line_spacing=line_spacing,
        mono=mono,
    )
    if rot_deg != 0.0:
        tb.rotation = ((-rot_deg if (ctx.rtl and mirror) else rot_deg) % 360.0)
    if name:
        tb.name = name
    return tb


def add_card_text(
    slide,
    ctx: BrandCtx,
    x: float,
    y: float,
    w: float,
    h: float,
    text: str,
    fill_hex: str,
    line_hex: str | None = None,
    line_pt: float | None = None,
    text_hex: str | None = None,
    size: float = 12,
    bold: bool = False,
    align: PP_ALIGN = PP_ALIGN.CENTER,
    anchor: MSO_ANCHOR = MSO_ANCHOR.MIDDLE,
    radius: float | None = None,
    name: str | None = None,
    mirror: bool = True,
    alpha_pct: int = 100,
    shape_type=MSO_SHAPE.ROUNDED_RECTANGLE,
):
    sh = add_rect(
        slide,
        ctx,
        x,
        y,
        w,
        h,
        shape_type=shape_type,
        fill_hex=fill_hex,
        line_hex=line_hex,
        line_pt=line_pt,
        radius=ctx.rad_adj(w, h) if radius is None else radius,
        name=name,
        mirror=mirror,
        alpha_pct=alpha_pct,
    )
    tf = sh.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = Inches(0.08)
    tf.margin_right = Inches(0.08)
    tf.margin_top = Inches(0.04)
    tf.margin_bottom = Inches(0.04)
    min_r = 3.2 if (size >= 18 or (size >= 14 and bold)) else 4.8
    safe = _safe_ink(fill_hex, text_hex, min_ratio=min_r)
    _apply_run_style(tf.paragraphs[0], text, ctx, size=size, hex_color=safe, bold=bold, align=align)
    return sh


def add_scene_header(
    slide,
    ctx: BrandCtx,
    scene_id: str,
    kicker: str,
    title: str,
    step_label: str,
    bg_hex: str | None = None,
    name_prefix: str = "hdr",
) -> None:
    """Clean editorial scene header with consistent spacing and zero accent-line slop."""
    bg_ref = bg_hex or ctx.bg
    add_label(
        slide,
        ctx,
        0.60,
        0.34,
        9.4,
        0.26,
        kicker,
        size=9.5,
        hex_color=ctx.accent1,
        bg_hex_for_contrast=bg_ref,
        bold=True,
        mono=True,
        name=f"{name_prefix}_kicker",
    )
    add_label(
        slide,
        ctx,
        0.60,
        0.58,
        10.2,
        0.56,
        title,
        size=24,
        hex_color=ctx.ink,
        bg_hex_for_contrast=bg_ref,
        bold=True,
        name=f"{name_prefix}_title",
    )
    add_card_text(
        slide,
        ctx,
        11.20,
        0.38,
        1.53,
        0.36,
        step_label,
        fill_hex=ctx.card,
        line_hex=ctx.border,
        text_hex=ctx.ink_muted,
        size=9,
        bold=True,
        radius=0.45,
        name=f"{name_prefix}_step",
    )
    add_label(
        slide,
        ctx,
        0.60,
        7.08,
        8.0,
        0.24,
        f"{ctx.name}  |  {scene_id}",
        size=8.5,
        hex_color=ctx.ink_muted,
        bg_hex_for_contrast=bg_ref,
        mono=True,
        name=f"{name_prefix}_foot",
    )


def add_block_arc(
    slide,
    ctx: BrandCtx,
    cx: float,
    cy: float,
    radius_in: float,
    start_deg: float,
    end_deg: float,
    thickness_ratio: float,
    fill_hex: str,
    name: str,
    alpha_pct: int = 100,
):
    mcx = (SLIDE_W_IN - cx) if ctx.rtl else cx
    sp = etree.SubElement(slide.shapes._spTree, f"{{{P_NS}}}sp")
    nvSpPr = etree.SubElement(sp, f"{{{P_NS}}}nvSpPr")
    cNvPr = etree.SubElement(nvSpPr, f"{{{P_NS}}}cNvPr")
    cNvPr.set("id", _next_id())
    cNvPr.set("name", name)
    etree.SubElement(nvSpPr, f"{{{P_NS}}}cNvSpPr")
    etree.SubElement(nvSpPr, f"{{{P_NS}}}nvPr")

    spPr = etree.SubElement(sp, f"{{{P_NS}}}spPr")
    xfrm = etree.SubElement(spPr, f"{{{A_NS}}}xfrm")
    off = etree.SubElement(xfrm, f"{{{A_NS}}}off")
    off.set("x", str(int(round((mcx - radius_in) * EMU_PER_IN))))
    off.set("y", str(int(round((cy - radius_in) * EMU_PER_IN))))
    ext = etree.SubElement(xfrm, f"{{{A_NS}}}ext")
    diam = int(round(2.0 * radius_in * EMU_PER_IN))
    ext.set("cx", str(diam))
    ext.set("cy", str(diam))

    prstGeom = etree.SubElement(spPr, f"{{{A_NS}}}prstGeom")
    prstGeom.set("prst", "blockArc")
    avLst = etree.SubElement(prstGeom, f"{{{A_NS}}}avLst")
    for gd_name, fmla in (
        ("adj1", f"val {_pos_angle(start_deg)}"),
        ("adj2", f"val {_pos_angle(end_deg)}"),
        ("adj3", f"val {int(round(thickness_ratio * 100000))}"),
    ):
        gd = etree.SubElement(avLst, f"{{{A_NS}}}gd")
        gd.set("name", gd_name)
        gd.set("fmla", fmla)

    solidFill = etree.SubElement(spPr, f"{{{A_NS}}}solidFill")
    srgb = etree.SubElement(solidFill, f"{{{A_NS}}}srgbClr")
    srgb.set("val", _clean_hex(fill_hex))
    if alpha_pct < 100:
        alp = etree.SubElement(srgb, f"{{{A_NS}}}alpha")
        alp.set("val", str(int(alpha_pct * 1000)))

    ln = etree.SubElement(spPr, f"{{{A_NS}}}ln")
    etree.SubElement(ln, f"{{{A_NS}}}noFill")
    etree.SubElement(spPr, f"{{{A_NS}}}effectLst")
    return sp


def add_custom_poly(
    slide,
    ctx: BrandCtx,
    x: float,
    y: float,
    w: float,
    h: float,
    commands: list[tuple],
    fill_hex: str,
    name: str,
    alpha_pct: int = 100,
    path_w: int = 1000,
    path_h: int = 1000,
):
    px = ctx.x(x, w)
    sp = etree.SubElement(slide.shapes._spTree, f"{{{P_NS}}}sp")
    nvSpPr = etree.SubElement(sp, f"{{{P_NS}}}nvSpPr")
    cNvPr = etree.SubElement(nvSpPr, f"{{{P_NS}}}cNvPr")
    cNvPr.set("id", _next_id())
    cNvPr.set("name", name)
    etree.SubElement(nvSpPr, f"{{{P_NS}}}cNvSpPr")
    etree.SubElement(nvSpPr, f"{{{P_NS}}}nvPr")

    spPr = etree.SubElement(sp, f"{{{P_NS}}}spPr")
    xfrm = etree.SubElement(spPr, f"{{{A_NS}}}xfrm")
    off = etree.SubElement(xfrm, f"{{{A_NS}}}off")
    off.set("x", str(int(round(px * EMU_PER_IN))))
    off.set("y", str(int(round(y * EMU_PER_IN))))
    ext = etree.SubElement(xfrm, f"{{{A_NS}}}ext")
    ext.set("cx", str(int(round(w * EMU_PER_IN))))
    ext.set("cy", str(int(round(h * EMU_PER_IN))))

    custGeom = etree.SubElement(spPr, f"{{{A_NS}}}custGeom")
    etree.SubElement(custGeom, f"{{{A_NS}}}avLst")
    etree.SubElement(custGeom, f"{{{A_NS}}}gdLst")
    etree.SubElement(custGeom, f"{{{A_NS}}}ahLst")
    etree.SubElement(custGeom, f"{{{A_NS}}}cxnLst")
    rect = etree.SubElement(custGeom, f"{{{A_NS}}}rect")
    for k, v in (("l", "0"), ("t", "0"), ("r", "r"), ("b", "b")):
        rect.set(k, v)
    pathLst = etree.SubElement(custGeom, f"{{{A_NS}}}pathLst")
    path = etree.SubElement(pathLst, f"{{{A_NS}}}path")
    path.set("w", str(path_w))
    path.set("h", str(path_h))

    def _mx(val: int) -> int:
        return (path_w - val) if ctx.rtl else val

    for cmd in commands:
        op = cmd[0]
        if op == "M":
            el = etree.SubElement(path, f"{{{A_NS}}}moveTo")
            pt = etree.SubElement(el, f"{{{A_NS}}}pt")
            pt.set("x", str(int(_mx(cmd[1]))))
            pt.set("y", str(int(cmd[2])))
        elif op == "L":
            el = etree.SubElement(path, f"{{{A_NS}}}lnTo")
            pt = etree.SubElement(el, f"{{{A_NS}}}pt")
            pt.set("x", str(int(_mx(cmd[1]))))
            pt.set("y", str(int(cmd[2])))
        elif op == "C":
            el = etree.SubElement(path, f"{{{A_NS}}}cubicBezTo")
            for idx in (1, 3, 5):
                pt = etree.SubElement(el, f"{{{A_NS}}}pt")
                pt.set("x", str(int(_mx(cmd[idx]))))
                pt.set("y", str(int(cmd[idx + 1])))
        elif op == "Z":
            etree.SubElement(path, f"{{{A_NS}}}close")

    solidFill = etree.SubElement(spPr, f"{{{A_NS}}}solidFill")
    srgb = etree.SubElement(solidFill, f"{{{A_NS}}}srgbClr")
    srgb.set("val", _clean_hex(fill_hex))
    if alpha_pct < 100:
        alp = etree.SubElement(srgb, f"{{{A_NS}}}alpha")
        alp.set("val", str(int(alpha_pct * 1000)))
    ln = etree.SubElement(spPr, f"{{{A_NS}}}ln")
    etree.SubElement(ln, f"{{{A_NS}}}noFill")
    etree.SubElement(spPr, f"{{{A_NS}}}effectLst")
    return sp


# ---------------------------------------------------------------------------
# 16 Scene Builders (Exact IDs & Compound Motion Mechanics)
# ---------------------------------------------------------------------------
def scene_01_cinematic_title_cutout(prs: Presentation, ctx: BrandCtx) -> None:
    """Masked geometric cutout hero opening -> Morph zoom-in reveal (2 slides)."""
    blank = prs.slide_layouts[6]
    for step in (0, 1):
        sl = prs.slides.add_slide(blank)
        set_bg(sl, ctx.accent1 if step == 0 else ctx.bg)
        # Full-bleed color morph slab
        add_rect(sl, ctx, 0, 0, SLIDE_W_IN, SLIDE_H_IN,
                 fill_hex=ctx.accent1 if step == 0 else ctx.bg_tint, name="!!s01_bg")
        # Architectural diagonal cutout frame that zooms off-canvas on Morph
        if step == 0:
            add_custom_poly(
                sl, ctx, 6.2, -0.4, 7.6, 8.3,
                [("M", 220, 0), ("L", 1000, 0), ("L", 1000, 1000), ("L", 0, 1000), ("Z",)],
                fill_hex=_darken(ctx.accent1, 0.22), name="!!s01_cut_a",
            )
            add_rect(sl, ctx, 8.1, 1.55, 3.8, 4.4, MSO_SHAPE.ROUNDED_RECTANGLE,
                     fill_hex=ctx.bg, radius=ctx.rad_adj(3.8, 4.4, 1.5), name="!!s01_portal")
            add_rect(sl, ctx, 8.65, 2.25, 2.7, 3.0, MSO_SHAPE.OVAL,
                     fill_hex=ctx.accent3, alpha_pct=92, name="!!s01_orb")
            add_label(sl, ctx, 0.75, 1.85, 6.8, 0.35, ctx.tr("STRATEGY DECK 2026", "العرض الاستراتيجي 2026"),
                      size=11, hex_color=ctx.bg, bg_hex_for_contrast=ctx.accent1, bold=True, mono=True, name="!!s01_kick")
            add_label(sl, ctx, 0.75, 2.28, 6.8, 1.75, ctx.tr("BUILT TO\nTRANSFORM", "مصمم\nللتحول"),
                      size=54, hex_color=ctx.bg, bg_hex_for_contrast=ctx.accent1, bold=True, line_spacing=0.98, name="!!s01_hero")
            add_label(sl, ctx, 0.75, 4.35, 5.6, 0.90,
                      ctx.tr("Masked cutout portal glides open via Morph zoom-in.", "بوابة هندسية تنفتح بحركة Morph متدرجة نحو العنوان."),
                      size=15, hex_color=ctx.bg, bg_hex_for_contrast=ctx.accent1, name="!!s01_sub")
            inject_fade(sl, 550)
        else:
            add_custom_poly(
                sl, ctx, 11.4, -0.4, 2.4, 8.3,
                [("M", 220, 0), ("L", 1000, 0), ("L", 1000, 1000), ("L", 0, 1000), ("Z",)],
                fill_hex=ctx.accent1, name="!!s01_cut_a",
            )
            add_rect(sl, ctx, 0.65, 1.50, 10.2, 4.9, MSO_SHAPE.ROUNDED_RECTANGLE,
                     fill_hex=ctx.bg, line_hex=ctx.border, radius=ctx.rad_adj(10.2, 4.9), name="!!s01_portal")
            add_rect(sl, ctx, 9.20, 1.85, 1.25, 1.25, MSO_SHAPE.OVAL,
                     fill_hex=ctx.accent3, alpha_pct=92, name="!!s01_orb")
            add_label(sl, ctx, 1.10, 2.00, 7.6, 0.35, ctx.tr("EXECUTIVE BRIEFING", "الموجز التنفيذي"),
                      size=11, hex_color=ctx.accent1, bg_hex_for_contrast=ctx.bg, bold=True, mono=True, name="!!s01_kick")
            add_label(sl, ctx, 1.10, 2.48, 7.8, 1.10, ctx.tr("Three Pillars Drive Growth", "ثلاث ركائز تقود النمو"),
                      size=36, hex_color=ctx.ink, bg_hex_for_contrast=ctx.bg, bold=True, name="!!s01_hero")
            add_label(sl, ctx, 1.10, 3.68, 7.4, 0.72,
                      ctx.tr("Unified platform velocity, disciplined cost governance, and rapid regional rollout.", "سرعة موحدة للمنصة، وحوكمة منضبطة للتكاليف، وتوسع إقليمي متسارع."),
                      size=15, hex_color=ctx.ink_muted, bg_hex_for_contrast=ctx.bg, name="!!s01_sub")
            for idx, (lbl, val) in enumerate([
                (ctx.tr("REVENUE TARGET", "مستهدف الإيرادات"), "+38%"),
                (ctx.tr("CYCLE REDUCTION", "تقليص الدورة"), "-42%"),
                (ctx.tr("CLIENT RETENTION", "الاحتفاظ بالعملاء"), "94%"),
            ]):
                cx = 1.10 + idx * 3.10
                add_card_text(sl, ctx, cx, 4.78, 2.82, 1.15, f"{val}\n{lbl}",
                              fill_hex=ctx.card, line_hex=ctx.border, text_hex=ctx.ink,
                              size=16, bold=True, name=f"s01_kpi_{idx}")
            inject_morph(sl, 900)


def scene_02_panoramic_morph_timeline(prs: Presentation, ctx: BrandCtx) -> None:
    """Off-canvas multi-beat panoramic Morph camera pan across 4 milestones (2 slides)."""
    blank = prs.slide_layouts[6]
    milestones = [
        ("Q1", ctx.tr("Discovery", "الاكتشاف"), ctx.tr("Audit workflows & KPIs", "مراجعة المسارات والمؤشرات"), ctx.accent1),
        ("Q2", ctx.tr("Architecture", "الهيكلة"), ctx.tr("Core system blueprint", "مخطط النظام الأساسي"), ctx.accent2),
        ("Q3", ctx.tr("Pilot Launch", "الإطلاق التجريبي"), ctx.tr("Two flagship regions", "إطلاق في منطقتين رئيسيتين"), ctx.accent3),
        ("Q4", ctx.tr("Full Scale", "التوسع الشامل"), ctx.tr("Enterprise rollout live", "تشغيل مؤسسي كامل"), ctx.accent4),
    ]
    for step in (0, 1):
        sl = prs.slides.add_slide(blank)
        set_bg(sl, ctx.bg_tint)
        add_scene_header(
            sl, ctx, "panoramic_morph_timeline",
            ctx.tr("PANORAMIC CAMERA TRACK", "مسار الكاميرا البانورامية"),
            ctx.tr("Phases Q1–Q2 in Focus", "التركيز على الربعين 1 و2") if step == 0 else ctx.tr("Panning to Q3–Q4 Launch", "الانتقال إلى الربعين 3 و4"),
            f"{step + 1} / 2", bg_hex=ctx.bg_tint, name_prefix="s02_hdr",
        )
        pan_shift = 0.0 if step == 0 else -7.60
        # Continuous panoramic rail track
        add_rect(sl, ctx, 0.70 + pan_shift, 3.66, 18.8, 0.14, MSO_SHAPE.ROUNDED_RECTANGLE,
                 fill_hex=ctx.border, radius=0.5, name="!!s02_rail")
        # Highlighted active span bar
        active_x = 0.85 if step == 0 else 4.95
        add_rect(sl, ctx, active_x, 3.63, 7.20, 0.20, MSO_SHAPE.ROUNDED_RECTANGLE,
                 fill_hex=ctx.accent1, radius=0.5, name="!!s02_span")

        for i, (q, title, desc, clr) in enumerate(milestones):
            bx = 0.90 + i * 4.85 + pan_shift
            is_focus = (i in (0, 1)) if step == 0 else (i in (2, 3))
            card_h = 2.65 if is_focus else 2.05
            card_y = 4.18 if is_focus else 4.48
            sh = add_rect(sl, ctx, bx, card_y, 3.95, card_h, MSO_SHAPE.ROUNDED_RECTANGLE,
                          fill_hex=ctx.bg, line_hex=clr if is_focus else ctx.border,
                          line_pt=2.0 if is_focus else 1.0, radius=ctx.rad_adj(3.95, card_h),
                          name=f"!!s02_card_{i}")
            if is_focus:
                add_shadow(sh, blur_pt=14, dist_pt=5, alpha_pct=14)
            add_card_text(sl, ctx, bx + 1.48, 3.22, 0.98, 0.98, q,
                          fill_hex=clr, text_hex="FFFFFF", size=18, bold=True,
                          shape_type=MSO_SHAPE.OVAL, radius=0.5, name=f"!!s02_node_{i}")
            add_label(sl, ctx, bx + 0.30, card_y + 0.38, 3.35, 0.45, title,
                      size=19 if is_focus else 15, hex_color=ctx.ink, bg_hex_for_contrast=ctx.bg,
                      bold=True, align=PP_ALIGN.CENTER, name=f"!!s02_t_{i}")
            add_label(sl, ctx, bx + 0.30, card_y + 0.95, 3.35, 0.72, desc,
                      size=12.5, hex_color=ctx.ink_muted, bg_hex_for_contrast=ctx.bg,
                      align=PP_ALIGN.CENTER, name=f"!!s02_d_{i}")
            add_card_text(sl, ctx, bx + 0.85, card_y + card_h - 0.58, 2.25, 0.36,
                          ctx.tr("KEY MILESTONE", "معلم رئيسي") if is_focus else ctx.tr("SCHEDULED", "مجدول"),
                          fill_hex=ctx.card, text_hex=clr, size=8.5, bold=True, radius=0.45,
                          name=f"!!s02_p_{i}")
        inject_fade(sl, 450) if step == 0 else inject_morph(sl, 1000)


def scene_03_bento_morph_drilldown(prs: Presentation, ctx: BrandCtx) -> None:
    """6-card Bento Grid -> Morph drill-down zooming 1 active card + dimmed siblings (2 slides)."""
    blank = prs.slide_layouts[6]
    cards = [
        ("01", ctx.tr("Revenue Mix", "توزيع الإيرادات"), "$4.8M", ctx.tr("Recurring ARR grew 31% YoY.", "نمو الإيراد المتكرر 31% سنوياً."), ctx.accent1),
        ("02", ctx.tr("Margin Lift", "تحسن الهامش"), "24.6%", ctx.tr("Automation cut unit overhead.", "الأتمتة خفضت تكلفة الوحدة."), ctx.accent2),
        ("03", ctx.tr("NPS Score", "رضا العملاء"), "+64", ctx.tr("Top quartile enterprise score.", "ضمن أعلى شريحة مؤسسية."), ctx.accent3),
        ("04", ctx.tr("Cycle Time", "زمن التنفيذ"), "3.2d", ctx.tr("Down from 5.6 days in Q1.", "انخفض من 5.6 يوم في الربع 1."), ctx.accent4),
        ("05", ctx.tr("Team Load", "طاقة الفريق"), "86%", ctx.tr("Balanced across 4 squads.", "توزيع متوازن على 4 فرق."), ctx.accent5),
        ("06", ctx.tr("Risk Index", "مؤشر المخاطر"), "Low", ctx.tr("Zero overdue critical gates.", "صفر بوابات حرجة متأخرة."), ctx.accent6),
    ]
    for step in (0, 1):
        sl = prs.slides.add_slide(blank)
        set_bg(sl, ctx.bg_tint)
        add_scene_header(
            sl, ctx, "bento_morph_drilldown",
            ctx.tr("BENTO MORPH DRILL-DOWN", "تفصيل شبكة بينتو التفاعلية"),
            ctx.tr("Six Signals at a Glance", "ستة مؤشرات في نظرة واحدة") if step == 0 else ctx.tr("Spotlight: Revenue Expansion", "التركيز: توسع الإيرادات"),
            f"{step + 1} / 2", bg_hex=ctx.bg_tint, name_prefix="s03_hdr",
        )
        for i, (num, label, metric, desc, clr) in enumerate(cards):
            col, row = i % 3, i // 3
            if step == 0:
                bx = 0.65 + col * 4.10
                by = 1.50 + row * 2.68
                bw, bh = 3.83, 2.40
                alp = 100
                f_hex = ctx.bg
                txt_clr = ctx.ink
                num_clr = clr
            else:
                if i == 0:
                    bx, by, bw, bh = 0.65, 1.50, 7.60, 5.10
                    alp = 100
                    f_hex = clr
                    txt_clr = _safe_ink(clr, "FFFFFF", 4.8)
                    num_clr = txt_clr
                else:
                    bx = 8.58
                    by = 1.50 + (i - 1) * 1.04
                    bw, bh = 4.10, 0.90
                    alp = 85
                    f_hex = ctx.card
                    txt_clr = ctx.ink_muted
                    num_clr = clr

            sh = add_rect(sl, ctx, bx, by, bw, bh, MSO_SHAPE.ROUNDED_RECTANGLE,
                          fill_hex=f_hex, line_hex=ctx.border if not (step == 1 and i == 0) else None,
                          radius=ctx.rad_adj(bw, bh), alpha_pct=alp, name=f"!!s03_box_{i}")
            if step == 0 or i == 0:
                add_shadow(sh, blur_pt=12, dist_pt=4, alpha_pct=12)

            if step == 1 and i > 0:
                add_label(sl, ctx, bx + 0.25, by + 0.22, 2.4, 0.44, f"{num}  {label}",
                          size=12, hex_color=txt_clr, bg_hex_for_contrast=f_hex, bold=True,
                          anchor=MSO_ANCHOR.MIDDLE, name=f"!!s03_lbl_{i}")
                add_label(sl, ctx, bx + 2.75, by + 0.20, 1.15, 0.46, metric,
                          size=15, hex_color=num_clr, bg_hex_for_contrast=f_hex, bold=True,
                          align=ctx.align_trail(), anchor=MSO_ANCHOR.MIDDLE, name=f"!!s03_val_{i}")
            else:
                add_label(sl, ctx, bx + 0.34, by + 0.28, bw - 0.68, 0.30, f"{num}  {label}",
                          size=12 if step == 0 else 15, hex_color=num_clr, bg_hex_for_contrast=f_hex,
                          bold=True, name=f"!!s03_lbl_{i}")
                add_label(sl, ctx, bx + 0.34, by + 0.68, bw - 0.68, 0.85 if step == 0 else 1.35, metric,
                          size=36 if step == 0 else 68, hex_color=txt_clr, bg_hex_for_contrast=f_hex,
                          bold=True, name=f"!!s03_val_{i}")
                add_label(sl, ctx, bx + 0.34, by + 1.56 if step == 0 else by + 2.35, bw - 0.68, 0.60, desc,
                          size=12 if step == 0 else 18, hex_color=txt_clr if (step == 1 and i == 0) else ctx.ink_muted,
                          bg_hex_for_contrast=f_hex, name=f"!!s03_desc_{i}")

            if step == 1 and i == 0:
                add_card_text(sl, ctx, bx + 0.38, by + 3.65, 2.15, 0.90,
                              ctx.tr("ENTERPRISE\n68% Share", "المؤسسات\nحصة 68%"),
                              fill_hex=_darken(clr, 0.24), text_hex="FFFFFF", size=12, bold=True, name="s03_det_0")
                add_card_text(sl, ctx, bx + 2.72, by + 3.65, 2.15, 0.90,
                              ctx.tr("MID-MARKET\n22% Share", "المتوسط\nحصة 22%"),
                              fill_hex=_darken(clr, 0.24), text_hex="FFFFFF", size=12, bold=True, name="s03_det_1")
                add_card_text(sl, ctx, bx + 5.06, by + 3.65, 2.15, 0.90,
                              ctx.tr("EXPANSION\n+10% NRR", "التوسع\n+10% نمو"),
                              fill_hex=_darken(clr, 0.24), text_hex="FFFFFF", size=12, bold=True, name="s03_det_2")
        inject_fade(sl, 450) if step == 0 else inject_morph(sl, 950)


def scene_04_3d_perspective_flip(prs: Presentation, ctx: BrandCtx) -> None:
    """Genuine <a:scene3d> + <a:sp3d> 3D perspective card flip reveal (2 slides)."""
    blank = prs.slide_layouts[6]
    cards = [
        ("01", ctx.tr("DISCOVER", "استكشاف"), ctx.tr("Map customer friction & value leaks.", "رسم نقاط الاحتكاك وفجوات القيمة."), ctx.accent1),
        ("02", ctx.tr("DESIGN", "تصميم"), ctx.tr("Prototype workflows & governance gates.", "نمذجة المسارات وبوابات الحوكمة."), ctx.accent2),
        ("03", ctx.tr("DELIVER", "تنفيذ"), ctx.tr("Scale live with measurable telemetry.", "توسيع الإنتاج بمؤشرات قياس حية."), ctx.accent3),
    ]
    for step in (0, 1):
        sl = prs.slides.add_slide(blank)
        set_bg(sl, ctx.bg_tint)
        add_scene_header(
            sl, ctx, "3d_perspective_flip",
            ctx.tr("NATIVE 3D EXTRUSION & CAMERA", "عمق وكاميرا ثلاثية الأبعاد أصلية"),
            ctx.tr("Angled 3D Perspective Cards", "بطاقات بمنظور ثلاثي الأبعاد") if step == 0 else ctx.tr("Flipped to Strategic Detail", "تدوير لعرض التفاصيل الاستراتيجية"),
            f"{step + 1} / 2", bg_hex=ctx.bg_tint, name_prefix="s04_hdr",
        )
        for i, (num, title, desc, clr) in enumerate(cards):
            bx = 0.85 + i * 4.00
            by = 1.85 if step == 0 else 1.72
            lat = 10 if step == 0 else 2
            lon = (-20 + i * 20) if step == 0 else 0
            if ctx.rtl:
                lon = -lon
            face_hex = clr if step == 0 else ctx.bg
            sh = add_rect(sl, ctx, bx, by, 3.60, 4.45, MSO_SHAPE.ROUNDED_RECTANGLE,
                          fill_hex=face_hex, line_hex=None if step == 0 else clr, line_pt=2.0,
                          radius=ctx.rad_adj(3.60, 4.45), name=f"!!s04_slab_{i}")
            add_3d(sh, lat_deg=lat, lon_deg=lon, rev_deg=0, depth_pt=14 if step == 0 else 6,
                   extrusion_hex=_darken(clr, 0.30))
            add_shadow(sh, blur_pt=16, dist_pt=8, alpha_pct=20)
            fg = _safe_ink(face_hex, "FFFFFF" if step == 0 else ctx.ink, 4.8)
            add_label(sl, ctx, bx + 0.36, by + 0.45, 2.88, 0.72, num,
                      size=40, hex_color=fg, bg_hex_for_contrast=face_hex, bold=True, name=f"!!s04_num_{i}")
            add_label(sl, ctx, bx + 0.36, by + 1.45, 2.88, 0.56, title,
                      size=22, hex_color=fg, bg_hex_for_contrast=face_hex, bold=True, name=f"!!s04_t_{i}")
            add_label(sl, ctx, bx + 0.36, by + 2.22, 2.88, 1.35,
                      desc if step == 1 else ctx.tr("Tap next to reveal execution plan.", "انتقل لإظهار خطة التنفيذ."),
                      size=13.5, hex_color=fg if step == 0 else ctx.ink_muted,
                      bg_hex_for_contrast=face_hex, name=f"!!s04_d_{i}")
        inject_fade(sl, 450) if step == 0 else inject_morph(sl, 950)


def scene_05_3d_exploded_layers(prs: Presentation, ctx: BrandCtx) -> None:
    """Stacked 3D isometric architecture layers -> Morph vertical explosion + callouts (2 slides)."""
    blank = prs.slide_layouts[6]
    layers = [
        (ctx.tr("L4  Experience Layer", "ط4  واجهة المستخدم"), ctx.tr("Web, Mobile & Executive BI", "الويب والجوال ولوحات القيادة"), ctx.accent1),
        (ctx.tr("L3  Orchestration AI", "ط3  تنسيق الذكاء الاصطناعي"), ctx.tr("Copilot Agents & Workflow Rules", "وكلاء كوبيلوت وقواعد التدفق"), ctx.accent2),
        (ctx.tr("L2  API & Integration", "ط2  الواجهات والتكامل"), ctx.tr("REST, Webhooks & Sync Queues", "واجهات برمجية وطوابير مزامنة"), ctx.accent3),
        (ctx.tr("L1  Data Foundation", "ط1  بنية البيانات"), ctx.tr("Governed Lakehouse & Backups", "مستودع بيانات محوكَم ونسخ احتياطي"), ctx.accent4),
    ]
    for step in (0, 1):
        sl = prs.slides.add_slide(blank)
        set_bg(sl, ctx.bg_tint)
        add_scene_header(
            sl, ctx, "3d_exploded_layers",
            ctx.tr("3D EXPLODED ARCHITECTURE", "معمارية ثلاثية الأبعاد مفككة"),
            ctx.tr("Compact Stack View", "العرض المكدّس") if step == 0 else ctx.tr("Exploded Layer Inspection", "تفكيك الطبقات مع الشرح"),
            f"{step + 1} / 2", bg_hex=ctx.bg_tint, name_prefix="s05_hdr",
        )
        for i, (name_txt, desc, clr) in enumerate(layers):
            lx = 1.25 if step == 0 else 0.85
            lw = 5.45 if step == 0 else 4.95
            ly = (2.65 + i * 0.62) if step == 0 else (1.58 + i * 1.28)
            lh = 0.78 if step == 0 else 0.88
            sh = add_rect(sl, ctx, lx, ly, lw, lh, MSO_SHAPE.ROUNDED_RECTANGLE,
                          fill_hex=clr, radius=ctx.rad_adj(lw, lh), name=f"!!s05_lay_{i}")
            add_3d(sh, lat_deg=24 if step == 0 else 12, lon_deg=-12 if not ctx.rtl else 12,
                   depth_pt=12, extrusion_hex=_darken(clr, 0.32), bevel_prst="angle")
            add_label(sl, ctx, lx + 0.32, ly + 0.22, lw - 0.64, 0.44, name_txt,
                      size=14, hex_color=_safe_ink(clr, "FFFFFF", 4.8), bg_hex_for_contrast=clr,
                      bold=True, anchor=MSO_ANCHOR.MIDDLE, name=f"!!s05_lt_{i}")
            cx = 7.45 if step == 0 else 6.45
            cal_alpha = 0 if step == 0 else 100
            if cal_alpha > 0:
                add_card_text(sl, ctx, cx, ly + 0.04, 5.95, 0.78, f"{name_txt}  —  {desc}",
                              fill_hex=ctx.bg, line_hex=clr, line_pt=1.5, text_hex=ctx.ink,
                              size=12.5, bold=False, align=ctx.align_lead(), name=f"!!s05_cal_{i}")
        inject_fade(sl, 450) if step == 0 else inject_morph(sl, 1000)


def scene_06_parallax_depth_scroll(prs: Presentation, ctx: BrandCtx) -> None:
    """3-layer differential-scale Morph parallax (bg slow / mid medium / fg fast) (2 slides)."""
    blank = prs.slide_layouts[6]
    for step in (0, 1):
        sl = prs.slides.add_slide(blank)
        set_bg(sl, ctx.bg)
        # Background giant watermark word moves slowly (-0.6")
        bg_x = 0.40 if step == 0 else -0.35
        add_label(sl, ctx, bg_x, 1.95, 12.8, 3.3,
                  ctx.tr("SCALE", "توسع"), size=180, hex_color=ctx.border,
                  bg_hex_for_contrast=ctx.bg, bold=True, align=PP_ALIGN.CENTER, name="!!s06_bg_word")
        # Midground translucent horizon circles move medium (-1.8")
        m_dx = 0.0 if step == 0 else -1.80
        add_rect(sl, ctx, 7.60 + m_dx, 1.50, 4.8, 4.8, MSO_SHAPE.OVAL,
                 fill_hex=ctx.accent2, alpha_pct=22, name="!!s06_mid_orb")
        add_rect(sl, ctx, 2.20 + m_dx * 0.6, 4.10, 2.6, 2.6, MSO_SHAPE.OVAL,
                 fill_hex=ctx.accent3, alpha_pct=20, name="!!s06_mid_orb2")

        add_scene_header(
            sl, ctx, "parallax_depth_scroll",
            ctx.tr("3-LAYER PARALLAX DEPTH", "عمق بارالاكس ثلاثي الطبقات"),
            ctx.tr("Global Ambition", "الطموح العالمي") if step == 0 else ctx.tr("Local Execution Precision", "دقة التنفيذ المحلي"),
            f"{step + 1} / 2", bg_hex=ctx.bg, name_prefix="s06_hdr",
        )
        # Foreground hero card shifts fast (-3.1")
        fg_x = 1.00 if step == 0 else 4.95
        sh = add_rect(sl, ctx, fg_x, 2.05, 7.35, 3.85, MSO_SHAPE.ROUNDED_RECTANGLE,
                      fill_hex=ctx.accent1 if step == 0 else ctx.bg,
                      line_hex=None if step == 0 else ctx.accent1, line_pt=2.0,
                      radius=ctx.rad_adj(7.35, 3.85), name="!!s06_fg_card")
        add_shadow(sh, blur_pt=18, dist_pt=8, alpha_pct=18)
        fg_bg = ctx.accent1 if step == 0 else ctx.bg
        fg_ink = _safe_ink(fg_bg, "FFFFFF" if step == 0 else ctx.ink, 4.8)
        add_label(sl, ctx, fg_x + 0.50, 2.65, 6.35, 1.05,
                  ctx.tr("Three Speeds Create Depth", "ثلاث سرعات تصنع العمق") if step == 0 else ctx.tr("Every Layer Guides Focus", "كل طبقة توجه الانتباه"),
                  size=30, hex_color=fg_ink, bg_hex_for_contrast=fg_bg, bold=True, name="!!s06_fg_t")
        add_label(sl, ctx, fg_x + 0.50, 3.82, 6.35, 1.25,
                  ctx.tr("Background drifts softly, mid orbs glide steadily, and the foreground message accelerates straight into view.", "تتحرك الخلفية بهدوء، والطبقة الوسطى بانسيابية، بينما تتقدم البطاقة الأمامية مباشرة إلى بؤرة التركيز."),
                  size=15, hex_color=fg_ink, bg_hex_for_contrast=fg_bg, name="!!s06_fg_d")
        inject_fade(sl, 450) if step == 0 else inject_morph(sl, 1000)


def scene_07_liquid_glass_lens(prs: Presentation, ctx: BrandCtx) -> None:
    """Frosted glass Morph lens gliding across 4 KPI milestones (2 slides)."""
    blank = prs.slide_layouts[6]
    items = [
        ("01", ctx.tr("Awareness", "الوعي"), "1.4M"),
        ("02", ctx.tr("Trials", "التجارب"), "48K"),
        ("03", ctx.tr("Paid Seats", "الاشتراكات"), "9.2K"),
        ("04", ctx.tr("Advocates", "السفراء"), "3.8K"),
    ]
    for step in (0, 1):
        sl = prs.slides.add_slide(blank)
        set_bg(sl, ctx.bg_tint)
        add_scene_header(
            sl, ctx, "liquid_glass_lens",
            ctx.tr("FROSTED GLASS LENS GLIDE", "عدسة زجاجية منزلقة عبر المؤشرات"),
            ctx.tr("Stage 1 Highlighted", "تسليط الضوء على المرحلة 1") if step == 0 else ctx.tr("Lens Glides to Stage 3", "انزلاق العدسة للمرحلة 3"),
            f"{step + 1} / 2", bg_hex=ctx.bg_tint, name_prefix="s07_hdr",
        )
        # Soft ambient color orbs behind glass lens
        add_rect(sl, ctx, 1.3 + (step * 5.8), 1.85, 3.2, 3.2, MSO_SHAPE.OVAL,
                 fill_hex=ctx.accent1, alpha_pct=24, name="!!s07_glow1")
        add_rect(sl, ctx, 8.2 - (step * 1.4), 3.30, 2.8, 2.8, MSO_SHAPE.OVAL,
                 fill_hex=ctx.accent3, alpha_pct=22, name="!!s07_glow2")

        active_idx = 0 if step == 0 else 2
        for i, (num, label, val) in enumerate(items):
            bx = 0.72 + i * 3.04
            add_rect(sl, ctx, bx, 2.55, 2.75, 2.45, MSO_SHAPE.ROUNDED_RECTANGLE,
                     fill_hex=ctx.bg, line_hex=ctx.border, radius=ctx.rad_adj(2.75, 2.45),
                     name=f"!!s07_tile_{i}")
            add_label(sl, ctx, bx + 0.25, 2.88, 2.25, 0.30, f"{num}  {label}",
                      size=11.5, hex_color=ctx.ink_muted, bg_hex_for_contrast=ctx.bg, bold=True, align=PP_ALIGN.CENTER, name=f"!!s07_tl_{i}")
            add_label(sl, ctx, bx + 0.25, 3.45, 2.25, 0.85, val,
                      size=34, hex_color=ctx.accent1 if i == active_idx else ctx.ink,
                      bg_hex_for_contrast=ctx.bg, bold=True, align=PP_ALIGN.CENTER, name=f"!!s07_tv_{i}")

        # Sliding frosted-glass frame lens
        lx = 0.56 + active_idx * 3.04
        lens = add_rect(sl, ctx, lx, 2.18, 3.07, 3.18, MSO_SHAPE.ROUNDED_RECTANGLE,
                        fill_hex=ctx.accent1, line_hex=ctx.accent1, line_pt=2.5,
                        alpha_pct=12, radius=ctx.rad_adj(3.07, 3.18, 1.4), name="!!s07_lens")
        add_shadow(lens, blur_pt=18, dist_pt=6, alpha_pct=16)
        add_card_text(sl, ctx, lx + 0.58, 5.56, 1.90, 0.40,
                      ctx.tr("ACTIVE LENS", "العدسة النشطة"),
                      fill_hex=ctx.accent1, text_hex="FFFFFF", size=9.5, bold=True, radius=0.45,
                      name="!!s07_badge")
        inject_fade(sl, 450) if step == 0 else inject_morph(sl, 950)


def scene_08_split_before_after(prs: Presentation, ctx: BrandCtx) -> None:
    """Dynamic 50/50 -> 22/78 split reveal shifting focus problem -> solution (2 slides)."""
    blank = prs.slide_layouts[6]
    for step in (0, 1):
        sl = prs.slides.add_slide(blank)
        set_bg(sl, ctx.bg)
        left_w = 6.666 if step == 0 else 2.95
        right_x = left_w
        right_w = SLIDE_W_IN - left_w

        l_hex = ctx.card
        r_hex = ctx.accent1
        add_rect(sl, ctx, 0, 0, left_w, SLIDE_H_IN, fill_hex=l_hex, name="!!s08_left")
        add_rect(sl, ctx, right_x, 0, right_w, SLIDE_H_IN, fill_hex=r_hex, name="!!s08_right")

        add_label(sl, ctx, 0.55, 1.40, max(1.9, left_w - 1.1), 0.35,
                  ctx.tr("BEFORE", "قبل"), size=10.5, hex_color=ctx.ink_muted,
                  bg_hex_for_contrast=l_hex, bold=True, mono=True, name="!!s08_lk")
        add_label(sl, ctx, 0.55, 1.88, max(1.9, left_w - 1.1), 1.40,
                  ctx.tr("Fragmented\nManual Ops", "عمليات\nيدوية مبعثرة") if step == 0 else ctx.tr("Manual\nOps", "عمليات\nيدوية"),
                  size=32 if step == 0 else 22, hex_color=ctx.ink, bg_hex_for_contrast=l_hex,
                  bold=True, name="!!s08_lt")
        if step == 0:
            add_label(sl, ctx, 0.55, 3.65, 5.4, 1.5,
                      ctx.tr("Slow handoffs across spreadsheets, lost audit trails, and 14-day reporting lag.", "تأخير التنسيق عبر الجداول، وضياع سجل التدقيق، وتأخر التقارير 14 يوماً."),
                      size=15, hex_color=ctx.ink_muted, bg_hex_for_contrast=l_hex, name="s08_ld")

        rfg = _safe_ink(r_hex, "FFFFFF", 4.8)
        add_label(sl, ctx, right_x + 0.65, 1.40, right_w - 1.3, 0.35,
                  ctx.tr("AFTER  —  FUTURE STATE", "بعد  —  الحالة المستهدفة"),
                  size=10.5, hex_color=rfg, bg_hex_for_contrast=r_hex, bold=True, mono=True, name="!!s08_rk")
        add_label(sl, ctx, right_x + 0.65, 1.88, right_w - 1.3, 1.40,
                  ctx.tr("Unified\nLive Platform", "منصة موحدة\nوفورية"),
                  size=34 if step == 0 else 44, hex_color=rfg, bg_hex_for_contrast=r_hex,
                  bold=True, name="!!s08_rt")
        if step == 1:
            for idx, (m_val, m_lbl) in enumerate([
                ("15 min", ctx.tr("Live Executive Close", "إغلاق تنفيذي فوري")),
                ("100%", ctx.tr("Audited Data Lineage", "تتبع كامل للبيانات")),
                ("3.4x", ctx.tr("Faster Team Throughput", "إنتاجية أعلى للفريق")),
            ]):
                add_card_text(sl, ctx, right_x + 0.65 + idx * 3.05, 4.10, 2.75, 1.55,
                              f"{m_val}\n{m_lbl}", fill_hex=_darken(r_hex, 0.25),
                              text_hex="FFFFFF", size=18, bold=True, name=f"s08_kpi_{idx}")
        add_label(sl, ctx, right_x + 0.65, 7.05, 5.0, 0.26, f"{ctx.name}  |  split_before_after",
                  size=8.5, hex_color=rfg, bg_hex_for_contrast=r_hex, mono=True, name="s08_foot")
        inject_fade(sl, 450) if step == 0 else inject_morph(sl, 950)


def scene_09_radial_orbit_carousel(prs: Presentation, ctx: BrandCtx) -> None:
    """5-node 3D ellipse orbit carousel rotating spotlight into foreground (2 slides)."""
    blank = prs.slide_layouts[6]
    nodes = [
        ("01", ctx.tr("Strategy", "الاستراتيجية"), ctx.accent1),
        ("02", ctx.tr("Data", "البيانات"), ctx.accent2),
        ("03", ctx.tr("People", "الأفراد"), ctx.accent3),
        ("04", ctx.tr("Ops", "العمليات"), ctx.accent4),
        ("05", ctx.tr("Impact", "الأثر"), ctx.accent5),
    ]
    cx0, cy0, rx, ry = 6.666, 3.85, 4.15, 1.48
    for step in (0, 1):
        sl = prs.slides.add_slide(blank)
        set_bg(sl, ctx.bg_tint)
        add_scene_header(
            sl, ctx, "radial_orbit_carousel",
            ctx.tr("3D RADIAL ORBIT CAROUSEL", "دوران مداري ثلاثي الأبعاد"),
            ctx.tr("Orbit Node 01 Front", "العقدة 01 في المقدمة") if step == 0 else ctx.tr("Rotated to Node 02 Front", "تدوير نحو العقدة 02"),
            f"{step + 1} / 2", bg_hex=ctx.bg_tint, name_prefix="s09_hdr",
        )
        # Ellipse orbital track
        add_rect(sl, ctx, cx0 - rx, cy0 - ry, 2 * rx, 2 * ry, MSO_SHAPE.OVAL,
                 fill_hex=None, line_hex=ctx.border, line_pt=2.0, name="!!s09_track", mirror=False)
        # Central hub
        hub = add_card_text(sl, ctx, cx0 - 1.15, cy0 - 0.65, 2.30, 1.30,
                            ctx.tr("CORE\nMODEL", "النموذج\nالمركزي"),
                            fill_hex=ctx.bg, line_hex=ctx.accent1, line_pt=2.0, text_hex=ctx.ink,
                            size=15, bold=True, shape_type=MSO_SHAPE.OVAL, name="!!s09_hub", mirror=False)
        add_shadow(hub, blur_pt=12, dist_pt=4, alpha_pct=12)

        # Position 5 nodes around ellipse, shift angle by 72° on slide 2
        offset_deg = 90.0 if step == 0 else (90.0 - 72.0)
        for i, (num, title, clr) in enumerate(nodes):
            ang = math.radians(offset_deg + i * 72.0)
            nx = cx0 + rx * math.cos(ang)
            ny = cy0 + ry * math.sin(ang)
            depth = (math.sin(ang) + 1.0) / 2.0  # 1 = front/bottom, 0 = back/top
            w = 1.55 + depth * 0.90
            h = 0.85 + depth * 0.45
            is_front = (depth > 0.94)
            sh = add_card_text(sl, ctx, nx - w / 2, ny - h / 2, w, h, f"{num}  {title}",
                               fill_hex=clr if is_front else ctx.bg,
                               line_hex=clr, line_pt=2.0 if is_front else 1.25,
                               text_hex="FFFFFF" if is_front else ctx.ink,
                               size=15 if is_front else 11.5, bold=True,
                               radius=ctx.rad_adj(w, h, 1.4),
                               alpha_pct=100 if is_front else int(72 + depth * 28),
                               name=f"!!s09_node_{i}", mirror=False)
            if is_front:
                add_shadow(sh, blur_pt=16, dist_pt=6, alpha_pct=22)
        inject_fade(sl, 450) if step == 0 else inject_morph(sl, 1000)


def scene_10_counterweight_kpi_gauges(prs: Presentation, ctx: BrandCtx) -> None:
    """3 segmented blockArc gauges with counterweight Morph needle sweeps (2 slides)."""
    blank = prs.slide_layouts[6]
    gauges = [
        (ctx.tr("SPI SCHEDULE", "مؤشر الجدول SPI"), 0.82, 0.97, ctx.accent1),
        (ctx.tr("CPI COST", "مؤشر التكلفة CPI"), 0.74, 1.04, ctx.accent2),
        (ctx.tr("QUALITY SCORE", "مؤشر الجودة"), 0.68, 0.94, ctx.accent3),
    ]
    for step in (0, 1):
        sl = prs.slides.add_slide(blank)
        set_bg(sl, ctx.bg_tint)
        add_scene_header(
            sl, ctx, "counterweight_kpi_gauges",
            ctx.tr("COUNTERWEIGHT RATIO GAUGES", "مقاييس نسبية بعقارب متحركة"),
            ctx.tr("Baseline Reading (Q1)", "قراءة خط الأساس (الربع 1)") if step == 0 else ctx.tr("Post-Recovery Reading (Q3)", "قراءة ما بعد التحسين (الربع 3)"),
            f"{step + 1} / 2", bg_hex=ctx.bg_tint, name_prefix="s10_hdr",
        )
        for i, (lbl, v0, v1, clr) in enumerate(gauges):
            gcx = 2.45 + i * 4.22
            gcy = 4.35
            val = v0 if step == 0 else v1
            # Clean arc backing segments (180..360 deg semicircle)
            add_block_arc(sl, ctx, gcx, gcy, 1.65, 180, 240, 0.16, ctx.accent5, name=f"!!s10_segR_{i}")
            add_block_arc(sl, ctx, gcx, gcy, 1.65, 240, 300, 0.16, ctx.accent3, name=f"!!s10_segA_{i}")
            add_block_arc(sl, ctx, gcx, gcy, 1.65, 300, 360, 0.16, ctx.accent2, name=f"!!s10_segG_{i}")

            # Symmetric needle centered at pivot so rotation pivots smoothly around (gcx, gcy)
            norm = max(0.0, min(1.0, (val - 0.5) / 0.7))
            angle_deg = -85.0 + norm * 170.0
            add_rect(sl, ctx, gcx - 0.06, gcy - 1.35, 0.12, 2.70, MSO_SHAPE.RECTANGLE,
                     fill_hex=ctx.ink, rot_deg=angle_deg, name=f"!!s10_ndl_{i}")
            # Hide bottom half counterweight with clean tinted mask card? Better: clean pivot cap + transparent bottom!
            add_rect(sl, ctx, gcx - 1.75, gcy + 0.02, 3.50, 1.60, MSO_SHAPE.RECTANGLE,
                     fill_hex=ctx.bg_tint, name=f"!!s10_msk_{i}")
            add_rect(sl, ctx, gcx - 0.24, gcy - 0.24, 0.48, 0.48, MSO_SHAPE.OVAL,
                     fill_hex=clr, line_hex=ctx.bg, line_pt=2.0, name=f"!!s10_piv_{i}")
            add_label(sl, ctx, gcx - 1.50, gcy + 0.42, 3.0, 0.55, f"{val:.2f}",
                      size=30, hex_color=ctx.ink, bg_hex_for_contrast=ctx.bg_tint,
                      bold=True, align=PP_ALIGN.CENTER, name=f"!!s10_val_{i}")
            add_label(sl, ctx, gcx - 1.55, gcy + 1.00, 3.1, 0.36, lbl,
                      size=11, hex_color=ctx.ink_muted, bg_hex_for_contrast=ctx.bg_tint,
                      bold=True, align=PP_ALIGN.CENTER, name=f"!!s10_lbl_{i}")
        inject_fade(sl, 450) if step == 0 else inject_morph(sl, 950)


def scene_11_3d_glass_liquid_tubes(prs: Presentation, ctx: BrandCtx) -> None:
    """4 translucent 3D glass cylinders with rising Morph liquid KPI columns (2 slides)."""
    blank = prs.slide_layouts[6]
    tubes = [
        (ctx.tr("Phase 1", "المرحلة 1"), 0.42, 0.96, ctx.accent1),
        (ctx.tr("Phase 2", "المرحلة 2"), 0.28, 0.84, ctx.accent2),
        (ctx.tr("Phase 3", "المرحلة 3"), 0.18, 0.68, ctx.accent3),
        (ctx.tr("Phase 4", "المرحلة 4"), 0.10, 0.46, ctx.accent4),
    ]
    for step in (0, 1):
        sl = prs.slides.add_slide(blank)
        set_bg(sl, ctx.bg_tint)
        add_scene_header(
            sl, ctx, "3d_glass_liquid_tubes",
            ctx.tr("3D GLASS LIQUID KPI TUBES", "أنابيب زجاجية ثلاثية الأبعاد"),
            ctx.tr("Launch Readiness Snapshot", "جاهزية الإطلاق الأولية") if step == 0 else ctx.tr("Rising Completion Progress", "ارتفاع نسب الإنجاز"),
            f"{step + 1} / 2", bg_hex=ctx.bg_tint, name_prefix="s11_hdr",
        )
        tube_w, tube_h, base_y = 1.65, 3.85, 5.75
        for i, (lbl, p0, p1, clr) in enumerate(tubes):
            tx = 1.55 + i * 2.86
            pct = p0 if step == 0 else p1
            # Outer glass cylinder shell
            add_rect(sl, ctx, tx, base_y - tube_h, tube_w, tube_h, MSO_SHAPE.CAN,
                     fill_hex=ctx.bg, line_hex=ctx.border, line_pt=1.5, alpha_pct=62,
                     name=f"!!s11_shell_{i}")
            # Rising liquid column inside
            liq_h = max(0.45, tube_h * pct)
            add_rect(sl, ctx, tx + 0.08, base_y - liq_h, tube_w - 0.16, liq_h - 0.04,
                     MSO_SHAPE.CAN, fill_hex=clr, alpha_pct=90, name=f"!!s11_liq_{i}")
            # Value & label
            add_label(sl, ctx, tx - 0.2, base_y + 0.18, tube_w + 0.4, 0.44, f"{int(pct * 100)}%",
                      size=22, hex_color=clr, bg_hex_for_contrast=ctx.bg_tint,
                      bold=True, align=PP_ALIGN.CENTER, name=f"!!s11_pct_{i}")
            add_label(sl, ctx, tx - 0.2, base_y + 0.62, tube_w + 0.4, 0.30, lbl,
                      size=11.5, hex_color=ctx.ink_muted, bg_hex_for_contrast=ctx.bg_tint,
                      bold=True, align=PP_ALIGN.CENTER, name=f"!!s11_lbl_{i}")
        inject_fade(sl, 450) if step == 0 else inject_morph(sl, 950)


def scene_12_accordion_workspace_tabs(prs: Presentation, ctx: BrandCtx) -> None:
    """5 full-height sliding folder spines expanding the active panel via Morph (2 slides)."""
    blank = prs.slide_layouts[6]
    panels = [
        ("01", ctx.tr("Scope", "النطاق"), ctx.tr("Signed 100% WBS with zero open assumptions.", "نطاق معتمد بالكامل دون افتراضات مفتوحة."), ctx.accent1),
        ("02", ctx.tr("Schedule", "الجدول"), ctx.tr("Critical path compressed by 11 workdays via SS lag.", "ضغط المسار الحرج 11 يوم عمل عبر علاقات SS."), ctx.accent2),
        ("03", ctx.tr("Budget", "الميزانية"), ctx.tr("Contingency reserve holding at 8.4% of BAC.", "احتياطي الطوارئ ثابت عند 8.4% من الميزانية."), ctx.accent3),
        ("04", ctx.tr("Quality", "الجودة"), ctx.tr("Automated schema & contrast gates passing 100%.", "بوابات الفحص الآلي للتنسيق والتباين ناجحة."), ctx.accent4),
        ("05", ctx.tr("Handover", "التسليم"), ctx.tr("Training playbooks & SLA ownership confirmed.", "أدلة التدريب وملكية مستوى الخدمة معتمدة."), ctx.accent5),
    ]
    for step in (0, 1):
        sl = prs.slides.add_slide(blank)
        set_bg(sl, ctx.bg)
        active = 0 if step == 0 else 2
        cur_x = 0.60
        spine_w = 1.05
        open_w = SLIDE_W_IN - 1.20 - 4 * spine_w - 4 * 0.12
        for i, (num, title, desc, clr) in enumerate(panels):
            is_open = (i == active)
            pw = open_w if is_open else spine_w
            sh = add_rect(sl, ctx, cur_x, 1.35, pw, 5.45, MSO_SHAPE.ROUNDED_RECTANGLE,
                          fill_hex=clr if is_open else ctx.card,
                          line_hex=clr if not is_open else None, line_pt=1.25,
                          radius=ctx.rad_adj(pw, 5.45), name=f"!!s12_pan_{i}")
            if is_open:
                add_shadow(sh, blur_pt=14, dist_pt=5, alpha_pct=15)
                fg = _safe_ink(clr, "FFFFFF", 4.8)
                add_label(sl, ctx, cur_x + 0.55, 2.05, pw - 1.10, 0.70, num,
                          size=44, hex_color=fg, bg_hex_for_contrast=clr, bold=True, name=f"!!s12_pn_{i}")
                add_label(sl, ctx, cur_x + 0.55, 3.00, pw - 1.10, 0.75, title,
                          size=30, hex_color=fg, bg_hex_for_contrast=clr, bold=True, name=f"!!s12_pt_{i}")
                add_label(sl, ctx, cur_x + 0.55, 3.92, pw - 1.10, 1.40, desc,
                          size=16, hex_color=fg, bg_hex_for_contrast=clr, name=f"!!s12_pd_{i}")
            else:
                add_label(sl, ctx, cur_x + 0.12, 1.80, pw - 0.24, 0.50, num,
                          size=18, hex_color=clr, bg_hex_for_contrast=ctx.card, bold=True,
                          align=PP_ALIGN.CENTER, name=f"!!s12_pn_{i}")
                add_label(sl, ctx, cur_x + 0.08, 3.60, pw - 0.16, 0.55, title,
                          size=12.5, hex_color=ctx.ink, bg_hex_for_contrast=ctx.card, bold=True,
                          align=PP_ALIGN.CENTER, name=f"!!s12_pt_{i}")
            cur_x += pw + 0.12

        add_scene_header(
            sl, ctx, "accordion_workspace_tabs",
            ctx.tr("ACCORDION WORKSPACE TABS", "تبويبات مساحة العمل المنزلقة"),
            ctx.tr("Active Panel: Scope", "اللوحة النشطة: النطاق") if step == 0 else ctx.tr("Expanded Panel: Budget", "اللوحة الموسعة: الميزانية"),
            f"{step + 1} / 2", bg_hex=ctx.bg, name_prefix="s12_hdr",
        )
        inject_fade(sl, 450) if step == 0 else inject_morph(sl, 950)


def scene_13_interlocking_drawers(prs: Presentation, ctx: BrandCtx) -> None:
    """Z-order masked sliding drawer cards pulling out from anchor pills (2 slides)."""
    blank = prs.slide_layouts[6]
    drawers = [
        ("A", ctx.tr("Acquisition", "الاستقطاب"), ctx.tr("CAC fell 22% via organic hubs.", "انخفضت تكلفة الاستقطاب 22%."), ctx.accent1),
        ("B", ctx.tr("Activation", "التفعيل"), ctx.tr("Day-7 activation reached 61%.", "بلغ التفعيل في اليوم السابع 61%."), ctx.accent2),
        ("C", ctx.tr("Expansion", "التوسع"), ctx.tr("Net revenue retention hits 118%.", "صافي الاحتفاظ بالإيراد بلغ 118%."), ctx.accent3),
    ]
    for step in (0, 1):
        sl = prs.slides.add_slide(blank)
        set_bg(sl, ctx.bg_tint)
        add_scene_header(
            sl, ctx, "interlocking_drawers",
            ctx.tr("INTERLOCKING SLIDING DRAWERS", "أدراج متداخلة قابلة للسحب"),
            ctx.tr("Drawers Docked", "الأدراج مطوية") if step == 0 else ctx.tr("Active Drawer Extracted", "سحب الدرج النشط"),
            f"{step + 1} / 2", bg_hex=ctx.bg_tint, name_prefix="s13_hdr",
        )
        for i, (code, title, desc, clr) in enumerate(drawers):
            ry = 1.75 + i * 1.70
            is_pulled = (step == 1 and i == 1)
            drawer_x = 4.25 if is_pulled else 1.45
            drawer_w = 8.15 if is_pulled else 3.80
            # Sliding drawer drawn FIRST so it emerges from behind anchor pill
            add_card_text(sl, ctx, drawer_x, ry + 0.08, drawer_w, 1.12,
                          f"{title}  —  {desc}" if is_pulled else title,
                          fill_hex=ctx.bg, line_hex=clr if is_pulled else ctx.border,
                          line_pt=2.0 if is_pulled else 1.0, text_hex=ctx.ink,
                          size=16 if is_pulled else 13, bold=is_pulled,
                          align=ctx.align_lead(), name=f"!!s13_drw_{i}")
            # Fixed anchor pill mask sitting on top in Z-order
            pill = add_card_text(sl, ctx, 0.75, ry, 3.65, 1.28, f"{code}   {title}",
                                 fill_hex=clr, text_hex="FFFFFF", size=19, bold=True,
                                 radius=ctx.rad_adj(3.65, 1.28, 1.4), name=f"!!s13_pil_{i}")
            add_shadow(pill, blur_pt=12, dist_pt=4, alpha_pct=16)
        inject_fade(sl, 450) if step == 0 else inject_morph(sl, 950)


def scene_14_newspaper_macro_zoom(prs: Presentation, ctx: BrandCtx) -> None:
    """Multi-column editorial spread zooming smoothly into 1 hero story (2 slides)."""
    blank = prs.slide_layouts[6]
    cols = [
        (ctx.tr("MARKET BRIEF", "موجز السوق"), ctx.tr("Regional demand climbed 29% across enterprise buyers.", "ارتفع الطلب الإقليمي بنسبة 29% لدى عملاء المؤسسات.")),
        (ctx.tr("FLAGSHIP INSIGHT", "الرؤية الرئيسية"), ctx.tr("Automated Governance Saved 4,200 Hours", "الحوكمة الآلية وفّرت 4,200 ساعة عمل")),
        (ctx.tr("FIELD NOTES", "ملاحظات الميدان"), ctx.tr("Adoption hit 91% within six weeks of kickoff.", "بلغ التبني 91% خلال ستة أسابيع من الإطلاق.")),
    ]
    for step in (0, 1):
        sl = prs.slides.add_slide(blank)
        set_bg(sl, ctx.bg)
        add_scene_header(
            sl, ctx, "newspaper_macro_zoom",
            ctx.tr("EDITORIAL MACRO ZOOM", "تكبير تحريري من النظرة الشاملة"),
            ctx.tr("3-Column Broadsheet", "الصفحة التحريرية الكاملة") if step == 0 else ctx.tr("Hero Story Zoom", "تكبير القصة المحورية"),
            f"{step + 1} / 2", bg_hex=ctx.bg, name_prefix="s14_hdr",
        )
        for i, (kicker, head) in enumerate(cols):
            if step == 0:
                bx = 0.65 + i * 4.10
                by, bw, bh = 1.55, 3.83, 5.10
                f_hex = ctx.card if i != 1 else ctx.accent1
                fg = _safe_ink(f_hex, "FFFFFF" if i == 1 else ctx.ink, 4.8)
            else:
                if i == 1:
                    bx, by, bw, bh = 0.65, 1.55, 12.03, 5.10
                    f_hex = ctx.accent1
                    fg = _safe_ink(f_hex, "FFFFFF", 4.8)
                else:
                    bx = -3.8 if i == 0 else 13.8
                    by, bw, bh = 1.55, 3.20, 5.10
                    f_hex = ctx.card
                    fg = ctx.ink
            sh = add_rect(sl, ctx, bx, by, bw, bh, MSO_SHAPE.ROUNDED_RECTANGLE,
                          fill_hex=f_hex, line_hex=ctx.border if i != 1 else None,
                          radius=ctx.rad_adj(bw, bh), name=f"!!s14_col_{i}")
            if i == 1:
                add_shadow(sh, blur_pt=16, dist_pt=6, alpha_pct=18)
            add_label(sl, ctx, bx + 0.42, by + 0.48, bw - 0.84, 0.34, kicker,
                      size=10.5 if step == 0 else 13, hex_color=fg, bg_hex_for_contrast=f_hex,
                      bold=True, mono=True, name=f"!!s14_ck_{i}")
            add_label(sl, ctx, bx + 0.42, by + 1.05, bw - 0.84, 2.50, head,
                      size=20 if (step == 0 or i != 1) else 42, hex_color=fg,
                      bg_hex_for_contrast=f_hex, bold=True, name=f"!!s14_ch_{i}")
            if step == 1 and i == 1:
                add_label(sl, ctx, bx + 0.42, by + 3.45, 9.6, 1.0,
                          ctx.tr("Cross-functional validation eliminated manual reconciliation loops across 14 operating sites, unlocking real-time executive confidence.", "أزال التحقق المشترك حلقات المطابقة اليدوية عبر 14 موقعاً تشغيلياً، مما عزز ثقة الإدارة بالبيانات الفورية."),
                          size=17, hex_color=fg, bg_hex_for_contrast=f_hex, name="s14_body")
        inject_fade(sl, 450) if step == 0 else inject_morph(sl, 950)


def scene_15_scqa_executive_decision(prs: Presentation, ctx: BrandCtx) -> None:
    """Consulting SCQA Action-Title + native editable column chart + Recommendation card (2 slides)."""
    blank = prs.slide_layouts[6]
    # Slide 1: Situation & Complication -> Question
    sl1 = prs.slides.add_slide(blank)
    set_bg(sl1, ctx.bg_tint)
    add_scene_header(
        sl1, ctx, "scqa_executive_decision",
        ctx.tr("SCQA CONSULTING BRIEF", "إطار الاستشارة التنفيذية SCQA"),
        ctx.tr("Context & Tension", "السياق والتحدي"), "1 / 2", bg_hex=ctx.bg_tint, name_prefix="s15a_hdr",
    )
    scq = [
        ("S", ctx.tr("Situation", "الوضع الحالي"), ctx.tr("Core business grew 28% across two flagship markets.", "نما العمل الأساسي 28% عبر سوقين رئيسيين."), ctx.accent1),
        ("C", ctx.tr("Complication", "التحدي"), ctx.tr("Manual reporting lags by 14 days, masking margin drift.", "تأخر التقارير اليدوية 14 يوماً يخفي تراجع الهوامش."), ctx.accent3),
        ("Q", ctx.tr("Key Question", "السؤال المحوري"), ctx.tr("How do we halve close time without inflating headcount?", "كيف نقلص زمن الإغلاق للنصف دون زيادة الموظفين؟"), ctx.accent2),
    ]
    for i, (code, label, text, clr) in enumerate(scq):
        cx = 0.65 + i * 4.10
        sh = add_rect(sl1, ctx, cx, 1.85, 3.83, 4.45, MSO_SHAPE.ROUNDED_RECTANGLE,
                      fill_hex=ctx.bg, line_hex=clr, line_pt=1.75, radius=ctx.rad_adj(3.83, 4.45), name=f"!!s15_blk_{i}")
        add_shadow(sh, blur_pt=10, dist_pt=3, alpha_pct=10)
        add_card_text(sl1, ctx, cx + 0.35, 2.25, 0.78, 0.78, code,
                      fill_hex=clr, text_hex="FFFFFF", size=24, bold=True, shape_type=MSO_SHAPE.OVAL, name=f"s15_c_{i}")
        add_label(sl1, ctx, cx + 0.35, 3.30, 3.13, 0.48, label,
                  size=20, hex_color=ctx.ink, bg_hex_for_contrast=ctx.bg, bold=True, name=f"s15_l_{i}")
        add_label(sl1, ctx, cx + 0.35, 3.92, 3.13, 1.80, text,
                  size=15, hex_color=ctx.ink_muted, bg_hex_for_contrast=ctx.bg, name=f"s15_t_{i}")
    inject_fade(sl1, 450)

    # Slide 2: Answer — Action Title + Native Editable Column Chart + Recommendation Card
    sl2 = prs.slides.add_slide(blank)
    set_bg(sl2, ctx.bg)
    add_scene_header(
        sl2, ctx, "scqa_executive_decision",
        ctx.tr("ANSWER  —  RECOMMENDED DECISION", "الإجابة  —  القرار الموصى به"),
        ctx.tr("Automating close unlocks $1.4M annualized margin lift", "أتمتة الإغلاق تحقق زيادة سنوية قدرها 1.4 مليون دولار"),
        "2 / 2", bg_hex=ctx.bg, name_prefix="s15b_hdr",
    )

    chart_data = CategoryChartData()
    chart_data.categories = ["Q1", "Q2", "Q3", "Q4"]
    chart_data.add_series(ctx.tr("Baseline ($M)", "خط الأساس"), (1.8, 2.0, 2.1, 2.2))
    chart_data.add_series(ctx.tr("Target ($M)", "المستهدف"), (2.0, 2.5, 3.1, 3.6))
    cx = ctx.x(0.65, 7.60)
    gf = sl2.shapes.add_chart(
        XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(cx), Inches(1.55), Inches(7.60), Inches(4.95), chart_data
    )
    chart = gf.chart
    chart.has_title = False
    chart.has_legend = True
    chart.legend.position = XL_LEGEND_POSITION.BOTTOM
    chart.legend.include_in_layout = False
    for idx, ser in enumerate(chart.series):
        ser.format.fill.solid()
        ser.format.fill.fore_color.rgb = _to_pptx_color(ctx.ramp[idx % len(ctx.ramp)])
    chart.value_axis.has_major_gridlines = True
    chart.value_axis.major_gridlines.format.line.color.rgb = _to_pptx_color(ctx.border)
    chart.category_axis.tick_labels.font.name = ctx.font_main()
    chart.category_axis.tick_labels.font.size = Pt(11)
    chart.value_axis.tick_labels.font.name = ctx.font_main()
    chart.value_axis.tick_labels.font.size = Pt(10)

    # Recommendation & Objection-Killer Card
    rec_x = 8.60
    sh_rec = add_rect(sl2, ctx, rec_x, 1.55, 4.08, 4.95, MSO_SHAPE.ROUNDED_RECTANGLE,
                      fill_hex=ctx.accent1, radius=ctx.rad_adj(4.08, 4.95), name="!!s15_blk_0")
    add_shadow(sh_rec, blur_pt=14, dist_pt=5, alpha_pct=16)
    rfg = _safe_ink(ctx.accent1, "FFFFFF", 4.8)
    add_label(sl2, ctx, rec_x + 0.36, 1.92, 3.36, 0.34,
              ctx.tr("DECISION ASK", "القرار المطلوب"),
              size=10, hex_color=rfg, bg_hex_for_contrast=ctx.accent1, bold=True, mono=True, name="s15_rk")
    add_label(sl2, ctx, rec_x + 0.36, 2.34, 3.36, 1.05,
              ctx.tr("Approve $280K Phase-1\nAutomation Pilot", "اعتماد المرحلة الأولى\nبميزانية 280 ألف دولار"),
              size=19, hex_color=rfg, bg_hex_for_contrast=ctx.accent1, bold=True, name="s15_rt")
    add_card_text(sl2, ctx, rec_x + 0.36, 3.62, 3.36, 1.15,
                  ctx.tr("Payback: 7 months\nBreak-even: Q3 Year 1", "الاسترداد: 7 أشهر\nالتعادل: الربع 3 من السنة 1"),
                  fill_hex=_darken(ctx.accent1, 0.25), text_hex="FFFFFF", size=13, bold=True, name="s15_rbox")
    add_label(sl2, ctx, rec_x + 0.36, 5.05, 3.36, 1.10,
              ctx.tr("Risk Mitigation: Parallel dual-run for 2 cycles guarantees zero close disruption.", "إدارة المخاطر: التشغيل الموازي لدورتين يضمن عدم انقطاع الإغلاق."),
              size=11.5, hex_color=rfg, bg_hex_for_contrast=ctx.accent1, name="s15_rnote")
    inject_morph(sl2, 900)


def scene_16_interactive_hub_closing(prs: Presentation, ctx: BrandCtx) -> None:
    """Multi-tile executive navigation hub + CTA closing scene (1 slide)."""
    blank = prs.slide_layouts[6]
    sl = prs.slides.add_slide(blank)
    set_bg(sl, ctx.accent1)
    fg = _safe_ink(ctx.accent1, "FFFFFF", 4.8)
    add_label(sl, ctx, 0.70, 0.72, 11.9, 0.32,
              ctx.tr("INTERACTIVE EXECUTIVE HUB  —  NEXT STEPS", "المركز التنفيذي التفاعلي  —  الخطوات التالية"),
              size=10.5, hex_color=fg, bg_hex_for_contrast=ctx.accent1, bold=True, mono=True, name="s16_kick")
    add_label(sl, ctx, 0.70, 1.12, 10.6, 0.85,
              ctx.tr("Ready to Launch Phase One", "جاهزون لإطلاق المرحلة الأولى"),
              size=38, hex_color=fg, bg_hex_for_contrast=ctx.accent1, bold=True, name="s16_title")

    hubs = [
        ("01", ctx.tr("Roadmap", "خارطة الطريق"), ctx.tr("Jump to Q1–Q4 timeline", "الانتقال للجدول الزمني")),
        ("02", ctx.tr("Architecture", "المعمارية"), ctx.tr("Review 4-layer stack", "مراجعة الطبقات الأربع")),
        ("03", ctx.tr("Financials", "الماليات"), ctx.tr("Inspect SCQA model", "فحص نموذج القرار")),
        ("04", ctx.tr("Governance", "الحوكمة"), ctx.tr("Open RAIDD register", "فتح سجل المخاطر")),
    ]
    for i, (num, title, sub) in enumerate(hubs):
        col, row = i % 2, i // 2
        bx = 0.70 + col * 6.08
        by = 2.40 + row * 1.92
        tile_bg = _darken(ctx.accent1, 0.22)
        sh = add_rect(sl, ctx, bx, by, 5.75, 1.60, MSO_SHAPE.ROUNDED_RECTANGLE,
                      fill_hex=tile_bg, line_hex=_lighten(ctx.accent1, 0.35), line_pt=1.0,
                      radius=ctx.rad_adj(5.75, 1.60), name=f"s16_hub_{i}")
        add_shadow(sh, blur_pt=10, dist_pt=3, alpha_pct=18)
        tfg = _safe_ink(tile_bg, "FFFFFF", 4.8)
        add_label(sl, ctx, bx + 0.38, by + 0.36, 0.90, 0.80, num,
                  size=30, hex_color=tfg, bg_hex_for_contrast=tile_bg, bold=True,
                  anchor=MSO_ANCHOR.MIDDLE, name=f"s16_hn_{i}")
        add_label(sl, ctx, bx + 1.38, by + 0.32, 3.95, 0.50, title,
                  size=20, hex_color=tfg, bg_hex_for_contrast=tile_bg, bold=True, name=f"s16_ht_{i}")
        add_label(sl, ctx, bx + 1.38, by + 0.86, 3.95, 0.44, sub,
                  size=13, hex_color=tfg, bg_hex_for_contrast=tile_bg, name=f"s16_hs_{i}")

    add_card_text(sl, ctx, 0.70, 6.42, 4.10, 0.58,
                  ctx.tr("DECISION: APPROVE PILOT KICKOFF", "القرار: اعتماد انطلاق المرحلة التجريبية"),
                  fill_hex=ctx.accent3, text_hex="FFFFFF", size=11, bold=True, radius=0.45, name="s16_cta")
    add_label(sl, ctx, 5.20, 6.58, 7.40, 0.28, f"{ctx.name}  |  interactive_hub_closing",
              size=9, hex_color=fg, bg_hex_for_contrast=ctx.accent1, align=ctx.align_trail(), mono=True, name="s16_foot")
    inject_fade(sl, 550)


# ---------------------------------------------------------------------------
# Native OOXML <p:timing> Helpers (Canonical PowerPoint Zoom + Motion Path)
# ---------------------------------------------------------------------------
def inject_radial_bloom_timing(
    slide,
    target_specs: list[tuple[int, float, float, int]],
) -> None:
    """Attach canonical PowerPoint On-Click Zoom (0->100%) + Motion Path emerging from center circle.

    target_specs: list of (spid, dx_frac, dy_frac, dur_ms)
      where dx_frac = (cx_hub - cx_card) / SLIDE_W_IN and dy_frac = (cy_hub - cy_card) / SLIDE_H_IN.
    """
    sld_el = slide._element
    old = sld_el.find(f"{{{P_NS}}}timing")
    if old is not None:
        sld_el.remove(old)

    nid = [1]

    def _nid() -> str:
        val = str(nid[0])
        nid[0] += 1
        return val

    timing = etree.SubElement(sld_el, f"{{{P_NS}}}timing")
    tn_lst = etree.SubElement(timing, f"{{{P_NS}}}tnLst")
    root_par = etree.SubElement(tn_lst, f"{{{P_NS}}}par")
    root_ctn = etree.SubElement(
        root_par, f"{{{P_NS}}}cTn", id=_nid(), dur="indefinite", restart="never", nodeType="tmRoot"
    )
    root_child = etree.SubElement(root_ctn, f"{{{P_NS}}}childTnLst")

    seq = etree.SubElement(root_child, f"{{{P_NS}}}seq", concurrent="1", nextAc="seek")
    seq_ctn = etree.SubElement(seq, f"{{{P_NS}}}cTn", id=_nid(), dur="indefinite", nodeType="mainSeq")
    seq_child = etree.SubElement(seq_ctn, f"{{{P_NS}}}childTnLst")

    for spid, dx, dy, dur_ms in target_specs:
        p1 = etree.SubElement(seq_child, f"{{{P_NS}}}par")
        c1 = etree.SubElement(p1, f"{{{P_NS}}}cTn", id=_nid(), fill="hold")
        etree.SubElement(etree.SubElement(c1, f"{{{P_NS}}}stCondLst"), f"{{{P_NS}}}cond", delay="indefinite")
        ch1 = etree.SubElement(c1, f"{{{P_NS}}}childTnLst")

        p2 = etree.SubElement(ch1, f"{{{P_NS}}}par")
        c2 = etree.SubElement(p2, f"{{{P_NS}}}cTn", id=_nid(), fill="hold")
        etree.SubElement(etree.SubElement(c2, f"{{{P_NS}}}stCondLst"), f"{{{P_NS}}}cond", delay="0")
        ch2 = etree.SubElement(c2, f"{{{P_NS}}}childTnLst")

        p_ent = etree.SubElement(ch2, f"{{{P_NS}}}par")
        c_ent = etree.SubElement(
            p_ent, f"{{{P_NS}}}cTn", id=_nid(), presetID="23", presetClass="entr",
            presetSubtype="16", fill="hold", nodeType="clickEffect",
        )
        etree.SubElement(etree.SubElement(c_ent, f"{{{P_NS}}}stCondLst"), f"{{{P_NS}}}cond", delay="0")
        ch_e = etree.SubElement(c_ent, f"{{{P_NS}}}childTnLst")

        p_set = etree.SubElement(ch_e, f"{{{P_NS}}}set")
        cb_s = etree.SubElement(p_set, f"{{{P_NS}}}cBhvr")
        ct_s = etree.SubElement(cb_s, f"{{{P_NS}}}cTn", id=_nid(), dur="1", fill="hold")
        etree.SubElement(etree.SubElement(ct_s, f"{{{P_NS}}}stCondLst"), f"{{{P_NS}}}cond", delay="0")
        etree.SubElement(etree.SubElement(cb_s, f"{{{P_NS}}}tgtEl"), f"{{{P_NS}}}spTgt", spid=str(spid))
        etree.SubElement(etree.SubElement(cb_s, f"{{{P_NS}}}attrNameLst"), f"{{{P_NS}}}attrName").text = "style.visibility"
        etree.SubElement(etree.SubElement(p_set, f"{{{P_NS}}}to"), f"{{{P_NS}}}strVal", val="visible")

        zoom_dur = str(max(250, int(dur_ms * 0.85)))
        for attr in ("ppt_w", "ppt_h"):
            anim = etree.SubElement(ch_e, f"{{{P_NS}}}anim", calcmode="lin", valueType="num")
            cb = etree.SubElement(anim, f"{{{P_NS}}}cBhvr")
            etree.SubElement(cb, f"{{{P_NS}}}cTn", id=_nid(), dur=zoom_dur, fill="hold")
            etree.SubElement(etree.SubElement(cb, f"{{{P_NS}}}tgtEl"), f"{{{P_NS}}}spTgt", spid=str(spid))
            etree.SubElement(etree.SubElement(cb, f"{{{P_NS}}}attrNameLst"), f"{{{P_NS}}}attrName").text = attr
            tav_lst = etree.SubElement(anim, f"{{{P_NS}}}tavLst")
            t0 = etree.SubElement(tav_lst, f"{{{P_NS}}}tav", tm="0")
            etree.SubElement(etree.SubElement(t0, f"{{{P_NS}}}val"), f"{{{P_NS}}}fltVal", val="0")
            t1 = etree.SubElement(tav_lst, f"{{{P_NS}}}tav", tm="100000")
            etree.SubElement(etree.SubElement(t1, f"{{{P_NS}}}val"), f"{{{P_NS}}}strVal", val=f"#{attr}")

        p_mot = etree.SubElement(ch2, f"{{{P_NS}}}par")
        c_mot = etree.SubElement(
            p_mot, f"{{{P_NS}}}cTn", id=_nid(), presetID="51", presetClass="path",
            presetSubtype="0", accel="15000", decel="85000", fill="hold", nodeType="withEffect",
        )
        etree.SubElement(etree.SubElement(c_mot, f"{{{P_NS}}}stCondLst"), f"{{{P_NS}}}cond", delay="0")
        ch_m = etree.SubElement(c_mot, f"{{{P_NS}}}childTnLst")
        a_mot = etree.SubElement(
            ch_m, f"{{{P_NS}}}animMotion", origin="layout",
            path=f"M {dx:.5f} {dy:.5f} L 0 0", pathEditMode="relative", ptsTypes="",
        )
        cb_m = etree.SubElement(a_mot, f"{{{P_NS}}}cBhvr")
        etree.SubElement(cb_m, f"{{{P_NS}}}cTn", id=_nid(), dur=str(dur_ms), fill="hold")
        etree.SubElement(etree.SubElement(cb_m, f"{{{P_NS}}}tgtEl"), f"{{{P_NS}}}spTgt", spid=str(spid))
        an_m = etree.SubElement(cb_m, f"{{{P_NS}}}attrNameLst")
        etree.SubElement(an_m, f"{{{P_NS}}}attrName").text = "ppt_x"
        etree.SubElement(an_m, f"{{{P_NS}}}attrName").text = "ppt_y"

    prev_lst = etree.SubElement(seq, f"{{{P_NS}}}prevCondLst")
    pc = etree.SubElement(prev_lst, f"{{{P_NS}}}cond", evt="onPrev", delay="0")
    etree.SubElement(etree.SubElement(pc, f"{{{P_NS}}}tgtEl"), f"{{{P_NS}}}sldTgt")
    next_lst = etree.SubElement(seq, f"{{{P_NS}}}nextCondLst")
    nc = etree.SubElement(next_lst, f"{{{P_NS}}}cond", evt="onNext", delay="0")
    etree.SubElement(etree.SubElement(nc, f"{{{P_NS}}}tgtEl"), f"{{{P_NS}}}sldTgt")


def inject_waterfall_timing(
    slide,
    spids: list[int],
    stagger_ms: int = 110,
    dur_ms: int = 450,
    click_each: bool = False,
) -> None:
    """Attach executive calibrated Fade + gentle slide-in waterfall timing."""
    sld_el = slide._element
    old = sld_el.find(f"{{{P_NS}}}timing")
    if old is not None:
        sld_el.remove(old)

    nid = [1]

    def _nid() -> str:
        val = str(nid[0])
        nid[0] += 1
        return val

    timing = etree.SubElement(sld_el, f"{{{P_NS}}}timing")
    tn_lst = etree.SubElement(timing, f"{{{P_NS}}}tnLst")
    root_par = etree.SubElement(tn_lst, f"{{{P_NS}}}par")
    root_ctn = etree.SubElement(
        root_par, f"{{{P_NS}}}cTn", id=_nid(), dur="indefinite", restart="never", nodeType="tmRoot"
    )
    root_child = etree.SubElement(root_ctn, f"{{{P_NS}}}childTnLst")

    seq = etree.SubElement(root_child, f"{{{P_NS}}}seq", concurrent="1", nextAc="seek")
    seq_ctn = etree.SubElement(seq, f"{{{P_NS}}}cTn", id=_nid(), dur="indefinite", nodeType="mainSeq")
    seq_child = etree.SubElement(seq_ctn, f"{{{P_NS}}}childTnLst")

    if click_each:
        for spid in spids:
            p1 = etree.SubElement(seq_child, f"{{{P_NS}}}par")
            c1 = etree.SubElement(p1, f"{{{P_NS}}}cTn", id=_nid(), fill="hold")
            etree.SubElement(etree.SubElement(c1, f"{{{P_NS}}}stCondLst"), f"{{{P_NS}}}cond", delay="indefinite")
            ch1 = etree.SubElement(c1, f"{{{P_NS}}}childTnLst")
            p2 = etree.SubElement(ch1, f"{{{P_NS}}}par")
            c2 = etree.SubElement(p2, f"{{{P_NS}}}cTn", id=_nid(), fill="hold")
            etree.SubElement(etree.SubElement(c2, f"{{{P_NS}}}stCondLst"), f"{{{P_NS}}}cond", delay="0")
            ch2 = etree.SubElement(c2, f"{{{P_NS}}}childTnLst")
            p_e = etree.SubElement(ch2, f"{{{P_NS}}}par")
            c_e = etree.SubElement(
                p_e, f"{{{P_NS}}}cTn", id=_nid(), presetID="10", presetClass="entr",
                presetSubtype="0", fill="hold", nodeType="clickEffect",
            )
            etree.SubElement(etree.SubElement(c_e, f"{{{P_NS}}}stCondLst"), f"{{{P_NS}}}cond", delay="0")
            ch_e = etree.SubElement(c_e, f"{{{P_NS}}}childTnLst")
            ps = etree.SubElement(ch_e, f"{{{P_NS}}}set")
            cbs = etree.SubElement(ps, f"{{{P_NS}}}cBhvr")
            cts = etree.SubElement(cbs, f"{{{P_NS}}}cTn", id=_nid(), dur="1", fill="hold")
            etree.SubElement(etree.SubElement(cts, f"{{{P_NS}}}stCondLst"), f"{{{P_NS}}}cond", delay="0")
            etree.SubElement(etree.SubElement(cbs, f"{{{P_NS}}}tgtEl"), f"{{{P_NS}}}spTgt", spid=str(spid))
            etree.SubElement(etree.SubElement(cbs, f"{{{P_NS}}}attrNameLst"), f"{{{P_NS}}}attrName").text = "style.visibility"
            etree.SubElement(etree.SubElement(ps, f"{{{P_NS}}}to"), f"{{{P_NS}}}strVal", val="visible")
            ef = etree.SubElement(ch_e, f"{{{P_NS}}}animEffect", transition="in", filter="fade")
            cbf = etree.SubElement(ef, f"{{{P_NS}}}cBhvr")
            etree.SubElement(cbf, f"{{{P_NS}}}cTn", id=_nid(), dur=str(dur_ms))
            etree.SubElement(etree.SubElement(cbf, f"{{{P_NS}}}tgtEl"), f"{{{P_NS}}}spTgt", spid=str(spid))
    else:
        p1 = etree.SubElement(seq_child, f"{{{P_NS}}}par")
        c1 = etree.SubElement(p1, f"{{{P_NS}}}cTn", id=_nid(), fill="hold")
        etree.SubElement(etree.SubElement(c1, f"{{{P_NS}}}stCondLst"), f"{{{P_NS}}}cond", delay="indefinite")
        ch1 = etree.SubElement(c1, f"{{{P_NS}}}childTnLst")
        p2 = etree.SubElement(ch1, f"{{{P_NS}}}par")
        c2 = etree.SubElement(p2, f"{{{P_NS}}}cTn", id=_nid(), fill="hold")
        etree.SubElement(etree.SubElement(c2, f"{{{P_NS}}}stCondLst"), f"{{{P_NS}}}cond", delay="0")
        ch2 = etree.SubElement(c2, f"{{{P_NS}}}childTnLst")
        for idx, spid in enumerate(spids):
            p_e = etree.SubElement(ch2, f"{{{P_NS}}}par")
            c_e = etree.SubElement(
                p_e, f"{{{P_NS}}}cTn", id=_nid(), presetID="10", presetClass="entr",
                presetSubtype="0", fill="hold", nodeType="clickEffect" if idx == 0 else "withEffect",
            )
            etree.SubElement(etree.SubElement(c_e, f"{{{P_NS}}}stCondLst"), f"{{{P_NS}}}cond", delay=str(idx * stagger_ms))
            ch_e = etree.SubElement(c_e, f"{{{P_NS}}}childTnLst")
            ps = etree.SubElement(ch_e, f"{{{P_NS}}}set")
            cbs = etree.SubElement(ps, f"{{{P_NS}}}cBhvr")
            cts = etree.SubElement(cbs, f"{{{P_NS}}}cTn", id=_nid(), dur="1", fill="hold")
            etree.SubElement(etree.SubElement(cts, f"{{{P_NS}}}stCondLst"), f"{{{P_NS}}}cond", delay="0")
            etree.SubElement(etree.SubElement(cbs, f"{{{P_NS}}}tgtEl"), f"{{{P_NS}}}spTgt", spid=str(spid))
            etree.SubElement(etree.SubElement(cbs, f"{{{P_NS}}}attrNameLst"), f"{{{P_NS}}}attrName").text = "style.visibility"
            etree.SubElement(etree.SubElement(ps, f"{{{P_NS}}}to"), f"{{{P_NS}}}strVal", val="visible")
            ef = etree.SubElement(ch_e, f"{{{P_NS}}}animEffect", transition="in", filter="fade")
            cbf = etree.SubElement(ef, f"{{{P_NS}}}cBhvr")
            etree.SubElement(cbf, f"{{{P_NS}}}cTn", id=_nid(), dur=str(dur_ms))
            etree.SubElement(etree.SubElement(cbf, f"{{{P_NS}}}tgtEl"), f"{{{P_NS}}}spTgt", spid=str(spid))

    prev_lst = etree.SubElement(seq, f"{{{P_NS}}}prevCondLst")
    pc = etree.SubElement(prev_lst, f"{{{P_NS}}}cond", evt="onPrev", delay="0")
    etree.SubElement(etree.SubElement(pc, f"{{{P_NS}}}tgtEl"), f"{{{P_NS}}}sldTgt")
    next_lst = etree.SubElement(seq, f"{{{P_NS}}}nextCondLst")
    nc = etree.SubElement(next_lst, f"{{{P_NS}}}cond", evt="onNext", delay="0")
    etree.SubElement(etree.SubElement(nc, f"{{{P_NS}}}tgtEl"), f"{{{P_NS}}}sldTgt")


def scene_17_radial_bloom_onclick(prs: Presentation, ctx: BrandCtx) -> None:
    """On-Click Radial Bloom: 4 grouped cards emerge one-by-one from behind the central circle (1 slide)."""
    blank = prs.slide_layouts[6]
    sl = prs.slides.add_slide(blank)
    set_bg(sl, ctx.bg_tint)
    add_label(sl, ctx, 0.70, 0.55, 11.9, 0.32,
              ctx.tr("INTERACTIVE ON-CLICK RADIAL BLOOM", "انبثاق شعاعي تفاعلي عند النقر"),
              size=10.5, hex_color=ctx.accent2, bg_hex_for_contrast=ctx.bg_tint, bold=True, mono=True, name="s17_kick")
    add_label(sl, ctx, 0.70, 0.90, 11.9, 0.52,
              ctx.tr("Click 1–4 to Bloom Each Satellite Pillar Out From the Core", "اضغط 1–4 لإخراج كل ركيزة تدريجياً من داخل الدائرة المركزية"),
              size=24, hex_color=ctx.ink, bg_hex_for_contrast=ctx.bg_tint, bold=True, name="s17_title")

    cx_h, cy_h = SLIDE_W_IN / 2.0, 4.15
    nodes = [
        (ctx.x(0.65, 3.95), 1.85, ctx.tr("01 · Gulf Alliances", "01 · الخليج العربي"), ctx.tr("Co-funding & youth funds", "تمويل مشترك ومنح شبابية"), ctx.accent1),
        (ctx.x(8.73, 3.95), 1.85, ctx.tr("02 · Europe & UK", "02 · أوروبا وبريطانيا"), ctx.tr("CBVET & COIL consortia", "ائتلافات مهنية وتأهيل رقمي"), ctx.accent2),
        (ctx.x(0.65, 3.95), 4.55, ctx.tr("03 · Canada", "03 · كندا"), ctx.tr("Flexible local grants & research", "منح محلية مرنة وأبحاث أثر"), ctx.accent3),
        (ctx.x(8.73, 4.55), 4.55, ctx.tr("04 · United States", "04 · الولايات المتحدة"), ctx.tr("Digital bootcamps & subcontracting", "معسكرات رقمية وتعاقد فني"), ctx.accent4),
    ]
    specs: list[tuple[int, float, float, int]] = []
    for i, (qx, qy, head, body, clr) in enumerate(nodes):
        grp = sl.shapes.add_group_shape()
        grp.name = f"s17_bloom_card_{i}"
        bg_c = grp.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(qx), Inches(qy), Inches(3.95), Inches(1.75))
        bg_c.fill.solid()
        bg_c.fill.fore_color.rgb = _to_pptx_color(ctx.bg)
        bg_c.line.color.rgb = _to_pptx_color(clr)
        bg_c.line.width = Pt(1.5)
        add_shadow(bg_c, blur_pt=10, dist_pt=3, alpha_pct=12)
        hdr = grp.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(qx + 0.18), Inches(qy + 0.16), Inches(3.59), Inches(0.40))
        hdr.fill.solid()
        hdr.fill.fore_color.rgb = _to_pptx_color(clr)
        hdr.line.fill.background()
        _apply_run_style(hdr.text_frame.paragraphs[0], head, ctx, size=11, hex_color=_safe_ink(clr, "FFFFFF", 4.8), bold=True, align=PP_ALIGN.CENTER)
        tb = grp.shapes.add_textbox(Inches(qx + 0.20), Inches(qy + 0.72), Inches(3.55), Inches(0.85))
        tb.text_frame.word_wrap = True
        _apply_run_style(tb.text_frame.paragraphs[0], body, ctx, size=11.5, hex_color=ctx.ink, align=ctx.align_lead())
        dx = (cx_h - (qx + 1.975)) / SLIDE_W_IN
        dy = (cy_h - (qy + 0.875)) / SLIDE_H_IN
        specs.append((grp.shape_id, dx, dy, 680))

    # Central Circle added LAST so all 4 satellite cards emerge cleanly FROM BEHIND it!
    hub = sl.shapes.add_shape(MSO_SHAPE.OVAL, Inches(cx_h - 1.32), Inches(cy_h - 1.32), Inches(2.64), Inches(2.64))
    hub.name = "s17_center_hub"
    hub.fill.solid()
    hub.fill.fore_color.rgb = _to_pptx_color(ctx.accent1)
    hub.line.color.rgb = _to_pptx_color(ctx.accent3)
    hub.line.width = Pt(3.0)
    add_3d(hub, lat_deg=6, lon_deg=0, rev_deg=0, depth_pt=10, extrusion_hex=_darken(ctx.accent1, 0.25))
    hub_tf = hub.text_frame
    hub_tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    _apply_run_style(
        hub_tf.paragraphs[0],
        ctx.tr("CORE HUB\n4 Clicks -> Bloom", "النواة المركزية\n4 نقرات للانبثاق"),
        ctx, size=13, hex_color=_safe_ink(ctx.accent1, "FFFFFF", 4.8), bold=True, align=PP_ALIGN.CENTER,
    )
    inject_radial_bloom_timing(sl, specs)
    inject_fade(sl, 450)


def scene_18_split_crop_kinetic_hero(prs: Presentation, ctx: BrandCtx) -> None:
    """Split-Curtain Kinetic Hero Reveal: diagonal split doors part open via Morph (2 slides)."""
    blank = prs.slide_layouts[6]
    sl1 = prs.slides.add_slide(blank)
    set_bg(sl1, _darken(ctx.accent1, 0.18))
    d1 = add_rect(sl1, ctx, 0.0, 0.0, 6.75, 7.5, MSO_SHAPE.RECTANGLE, fill_hex=ctx.accent1, name="!!split_door_a")
    d2 = add_rect(sl1, ctx, 6.58, 0.0, 6.76, 7.5, MSO_SHAPE.RECTANGLE, fill_hex=_darken(ctx.accent1, 0.28), name="!!split_door_b")
    add_rect(sl1, ctx, 6.60, 0.60, 0.14, 6.30, MSO_SHAPE.RECTANGLE, fill_hex=ctx.accent3, name="!!split_seam")
    fg = _safe_ink(ctx.accent1, "FFFFFF", 4.8)
    add_label(sl1, ctx, 1.2, 2.55, 10.9, 1.25,
              ctx.tr("STRATEGIC TRANSFORMATION", "التحوّل الاستراتيجي 2026"),
              size=42, hex_color=fg, bg_hex_for_contrast=ctx.accent1, bold=True, align=PP_ALIGN.CENTER, name="!!split_title")
    inject_fade(sl1, 450)

    sl2 = prs.slides.add_slide(blank)
    set_bg(sl2, ctx.bg)
    add_rect(sl2, ctx, -6.50, 0.0, 6.75, 7.5, MSO_SHAPE.RECTANGLE, fill_hex=ctx.accent1, name="!!split_door_a")
    add_rect(sl2, ctx, 13.08, 0.0, 6.76, 7.5, MSO_SHAPE.RECTANGLE, fill_hex=_darken(ctx.accent1, 0.28), name="!!split_door_b")
    add_rect(sl2, ctx, 0.70, 1.52, 11.93, 0.08, MSO_SHAPE.RECTANGLE, fill_hex=ctx.accent3, name="!!split_seam")
    add_label(sl2, ctx, 0.70, 0.62, 11.93, 0.78,
              ctx.tr("STRATEGIC TRANSFORMATION", "التحوّل الاستراتيجي 2026"),
              size=28, hex_color=ctx.ink, bg_hex_for_contrast=ctx.bg, bold=True, align=ctx.align_lead(), name="!!split_title")
    for i, (val, lbl, clr) in enumerate([
        ("3.4×", ctx.tr("Throughput Lift", "نمو الطاقة التنفيذية"), ctx.accent1),
        ("94%", ctx.tr("Completion Rate", "معدل الإتمام الميداني"), ctx.accent2),
        ("$242K", ctx.tr("Year-1 Portfolio", "محفظة السنة الأولى"), ctx.accent3),
    ]):
        bx = 0.70 + i * 4.06
        add_card_text(sl2, ctx, bx, 2.25, 3.80, 2.85, f"{val}\n{lbl}", fill_hex=ctx.card, text_hex=clr, size=24, bold=True, name=f"s18_k_{i}")
    inject_morph(sl2, 1050)


def scene_19_infinite_zoom_blueprint(prs: Presentation, ctx: BrandCtx) -> None:
    """Infinite Nested Macro-to-Micro Zoom: glowing portal zooms full-screen via Morph (2 slides)."""
    blank = prs.slide_layouts[6]
    sl1 = prs.slides.add_slide(blank)
    set_bg(sl1, ctx.bg_tint)
    add_label(sl1, ctx, 0.70, 0.62, 11.9, 0.58,
              ctx.tr("Master Parametric Blueprint — Zoom Into Worked Example", "المخطط البارامتري العام — تكبير فوري للمثال العملي"),
              size=24, hex_color=ctx.ink, bg_hex_for_contrast=ctx.bg_tint, bold=True, name="s19_h1")
    add_card_text(sl1, ctx, 0.70, 1.55, 7.20, 4.95,
                  ctx.tr("Variables: R · N · K · H · α · F\nB_cohort = R × N", "المتغيرات: R · N · K · H · α · F\nميزانية الفوج = R × N"),
                  fill_hex=ctx.bg, text_hex=ctx.ink, size=18, bold=True, name="!!iz_macro")
    add_card_text(sl1, ctx, 8.30, 2.35, 4.30, 3.15,
                  ctx.tr("ZOOM PORTAL ->\nWorked Example\nR=$440 · N=20", "بوابة التكبير ->\nمثال عملي حي\nR=$440 · N=20"),
                  fill_hex=ctx.accent1, text_hex="FFFFFF", size=16, bold=True, name="!!iz_portal")
    inject_fade(sl1, 450)

    sl2 = prs.slides.add_slide(blank)
    set_bg(sl2, ctx.bg)
    add_card_text(sl2, ctx, -8.20, 1.55, 7.20, 4.95, "", fill_hex=ctx.bg, text_hex=ctx.ink, size=14, name="!!iz_macro")
    add_rect(sl2, ctx, 0.55, 0.55, 12.23, 6.40, MSO_SHAPE.ROUNDED_RECTANGLE,
             fill_hex=ctx.accent1, line_hex=ctx.accent3, line_pt=2.0, radius=0.05, name="!!iz_portal")
    fg = _safe_ink(ctx.accent1, "FFFFFF", 4.8)
    add_label(sl2, ctx, 0.95, 0.95, 11.4, 0.68,
              ctx.tr("Zoomed Worked Example: $440 × 20 = $8,800 per Cohort", "المثال العملي المكبّر: 440$ × 20 = 8,800$ لكل فوج"),
              size=24, hex_color=fg, bg_hex_for_contrast=ctx.accent1, bold=True, name="s19_h2")
    inject_morph(sl2, 1100)


def scene_20_mece_governance_waterfall(prs: Presentation, ctx: BrandCtx) -> None:
    """MECE 4-Lane Governance Swimlanes + 90-Day Chevron Trajectory with <p:timing> waterfall (1 slide)."""
    blank = prs.slide_layouts[6]
    sl = prs.slides.add_slide(blank)
    set_bg(sl, ctx.bg_tint)
    add_label(sl, ctx, 0.70, 0.52, 11.9, 0.54,
              ctx.tr("MECE Governance Architecture & 90-Day Impact Trajectory", "معمارية الحوكمة (MECE) ومسار قياس أثر الـ 90 يوماً"),
              size=24, hex_color=ctx.ink, bg_hex_for_contrast=ctx.bg_tint, bold=True, name="s20_title")

    lanes = [
        ("01", ctx.tr("Executive Finance", "الإدارة والمالية"), ctx.tr("Segregated accounts & sanctions screening", "الفصل المحاسبي وفحص العقوبات"), "0 Audit Findings", ctx.accent1),
        ("02", ctx.tr("Delivery Academy", "الأكاديمية والتدريب"), ctx.tr("24 vetted trainers & backup labs", "24 مدرباً موثقاً وقاعات بديلة"), "85%+ Completion", ctx.accent2),
        ("03", ctx.tr("Independent MEAL", "وحدة قياس الأثر"), ctx.tr("Pre/post baselines & OECD DAC audits", "التقييم القبلي والبعدي ومعايير OECD"), "80%+ Tracking", ctx.accent3),
        ("04", ctx.tr("Local Partners", "الشركاء المحليون"), ctx.tr("Safe outreach & safeguarding", "الاستقطاب الآمن والحماية والإتاحة"), "100% Access", ctx.accent4),
    ]
    spids: list[int] = []
    for i, (num, unit, desc, kpi, clr) in enumerate(lanes):
        ly = 1.28 + i * 0.96
        grp = sl.shapes.add_group_shape()
        grp.name = f"s20_lane_{i}"
        lx = ctx.x(0.70, 11.93)
        bar = grp.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(lx), Inches(ly), Inches(11.93), Inches(0.80))
        bar.fill.solid()
        bar.fill.fore_color.rgb = _to_pptx_color(ctx.bg)
        bar.line.color.rgb = _to_pptx_color(clr)
        bar.line.width = Pt(1.4)
        pill_x = ctx.x(0.86, 2.70)
        pill = grp.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(pill_x), Inches(ly + 0.14), Inches(2.70), Inches(0.52))
        pill.fill.solid()
        pill.fill.fore_color.rgb = _to_pptx_color(clr)
        pill.line.fill.background()
        _apply_run_style(pill.text_frame.paragraphs[0], f"{num} · {unit}", ctx, size=11, hex_color=_safe_ink(clr, "FFFFFF", 4.8), bold=True, align=PP_ALIGN.CENTER)
        tb = grp.shapes.add_textbox(Inches(ctx.x(3.80, 6.20)), Inches(ly + 0.16), Inches(6.20), Inches(0.48))
        _apply_run_style(tb.text_frame.paragraphs[0], desc, ctx, size=11.5, hex_color=ctx.ink, align=ctx.align_lead())
        kb = grp.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(ctx.x(10.20, 2.25)), Inches(ly + 0.16), Inches(2.25), Inches(0.48))
        kb.fill.solid()
        kb.fill.fore_color.rgb = _to_pptx_color(ctx.card)
        kb.line.color.rgb = _to_pptx_color(clr)
        _apply_run_style(kb.text_frame.paragraphs[0], kpi, ctx, size=10, hex_color=clr, bold=True, align=PP_ALIGN.CENTER)
        spids.append(grp.shape_id)

    # Bottom 4-step 90-day chevron ribbon
    for i, lbl in enumerate([
        ctx.tr("Day 0 · Graduation", "اليوم 0 · الاختتام"),
        ctx.tr("Day 30 · Portfolio", "اليوم 30 · التفعيل"),
        ctx.tr("Day 60 · Contracts", "اليوم 60 · العقود"),
        ctx.tr("Day 90 · Income", "اليوم 90 · الدخل"),
    ]):
        cx_ = ctx.x(0.70 + i * 3.04, 2.86)
        chev = sl.shapes.add_shape(MSO_SHAPE.CHEVRON, Inches(cx_), Inches(5.45), Inches(2.86), Inches(1.15))
        if ctx.rtl:
            chev.rotation = 180
        chev.fill.solid()
        cfill = ctx.accent3 if i == 3 else ctx.accent1
        chev.fill.fore_color.rgb = _to_pptx_color(cfill)
        chev.line.fill.background()
        add_label(sl, ctx, 0.70 + i * 3.04, 5.65, 2.86, 0.75, lbl,
                  size=11.5, hex_color=_safe_ink(cfill, "FFFFFF", 4.8), bg_hex_for_contrast=cfill,
                  bold=True, align=PP_ALIGN.CENTER, name=f"s20_ch_{i}")

    inject_waterfall_timing(sl, spids, stagger_ms=110, dur_ms=420)
    inject_fade(sl, 450)


# ---------------------------------------------------------------------------
# Scene Registry (20 Flagship Scenes)
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class SceneSpec:
    scene_id: str
    slides: int
    mechanic: str
    description: str
    builder: Callable[[Presentation, BrandCtx], None]


SCENE_REGISTRY: tuple[SceneSpec, ...] = (
    SceneSpec("cinematic_title_cutout", 2, "Custom cutout + Morph zoom-in", "Masked geometric cutout hero opening -> Morph zoom-in reveal", scene_01_cinematic_title_cutout),
    SceneSpec("panoramic_morph_timeline", 2, "Off-canvas Morph pan", "Off-canvas multi-beat panoramic Morph camera track across 4 milestones", scene_02_panoramic_morph_timeline),
    SceneSpec("bento_morph_drilldown", 2, "!! Morph expand + dim", "6-card Bento grid -> Morph card explosion + dimmed siblings", scene_03_bento_morph_drilldown),
    SceneSpec("3d_perspective_flip", 2, "scene3d + sp3d + Morph", "Genuine 3D perspective tilted cards -> Morph flip reveal", scene_04_3d_perspective_flip),
    SceneSpec("3d_exploded_layers", 2, "3D stack + Morph explode", "Layered 3D architecture stack -> Morph vertical explosion + callouts", scene_05_3d_exploded_layers),
    SceneSpec("parallax_depth_scroll", 2, "3-layer differential Morph", "Background slow / mid medium / foreground fast parallax scroll", scene_06_parallax_depth_scroll),
    SceneSpec("liquid_glass_lens", 2, "Translucent lens Morph", "Frosted glass lens gliding smoothly across KPI milestones", scene_07_liquid_glass_lens),
    SceneSpec("split_before_after", 2, "50/50 -> 22/78 split Morph", "Dynamic contrast split shifting focus from problem to solution", scene_08_split_before_after),
    SceneSpec("radial_orbit_carousel", 2, "5-node ellipse orbit Morph", "5-node 3D ellipse carousel rotating spotlight into foreground", scene_09_radial_orbit_carousel),
    SceneSpec("counterweight_kpi_gauges", 2, "blockArc + rotated Morph needle", "Segmented ratio gauges with counterweight needle sweeps", scene_10_counterweight_kpi_gauges),
    SceneSpec("3d_glass_liquid_tubes", 2, "3D cylinder + liquid Morph", "Translucent glass cylinders with rising liquid KPI columns", scene_11_3d_glass_liquid_tubes),
    SceneSpec("accordion_workspace_tabs", 2, "Accordion spine Morph", "Full-height sliding folder spines expanding active panels", scene_12_accordion_workspace_tabs),
    SceneSpec("interlocking_drawers", 2, "Z-order masked drawer Morph", "Sliding drawer cards pulling out from anchor pills", scene_13_interlocking_drawers),
    SceneSpec("newspaper_macro_zoom", 2, "Editorial macro zoom Morph", "Multi-column editorial spread zooming into 1 hero story", scene_14_newspaper_macro_zoom),
    SceneSpec("scqa_executive_decision", 2, "SCQA + native chart + Morph", "Action-Title + native PowerPoint chart + Recommendation card", scene_15_scqa_executive_decision),
    SceneSpec("interactive_hub_closing", 1, "Executive hub + CTA", "Multi-tile executive navigation hub and decision CTA closing scene", scene_16_interactive_hub_closing),
    SceneSpec("radial_bloom_onclick", 1, "<p:timing> Zoom + MotionPath", "4 grouped cards tucked behind central circle bloom out one-by-one on click", scene_17_radial_bloom_onclick),
    SceneSpec("split_crop_kinetic_hero", 2, "Split-Curtain Morph reveal", "Diagonal kinetic doors part open via Morph to reveal KPI summary", scene_18_split_crop_kinetic_hero),
    SceneSpec("infinite_zoom_blueprint", 2, "Nested macro-to-micro Morph", "Inset blueprint portal zooms full-screen via Morph into worked example", scene_19_infinite_zoom_blueprint),
    SceneSpec("mece_governance_waterfall", 1, "MECE lanes + <p:timing> waterfall", "4-lane horizontal MECE governance stack + 90-day chevron trajectory", scene_20_mece_governance_waterfall),
)

SCENE_MAP: dict[str, SceneSpec] = {s.scene_id: s for s in SCENE_REGISTRY}


def compose_deck(
    scene_ids: list[str],
    output_path: Path,
    brand_dna: dict[str, Any] | None = None,
    rtl: bool = False,
) -> dict[str, Any]:
    """Build a schema-valid, Brand-DNA-themed PPTX containing the requested scenes."""
    ctx = build_brand_ctx(brand_dna, rtl=rtl)
    prs = Presentation()
    prs.slide_width = Inches(SLIDE_W_IN)
    prs.slide_height = Inches(SLIDE_H_IN)

    for sid in scene_ids:
        if sid not in SCENE_MAP:
            raise ValueError(
                f"Unknown scene id {sid!r}. Valid IDs: {', '.join(SCENE_MAP)}"
            )
        SCENE_MAP[sid].builder(prs, ctx)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(output_path))
    _apply_theme_xml(output_path, ctx)

    return {
        "output": str(output_path),
        "brand": ctx.name,
        "rtl": rtl,
        "scenes": scene_ids,
        "slide_count": len(prs.slides),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Compose Brand-DNA-powered 16-scene PowerPoint decks (LTR + Arabic RTL)."
    )
    parser.add_argument("--list-scenes", action="store_true", help="List all 16 scene IDs and exit.")
    parser.add_argument("--json", action="store_true", help="Emit JSON output (for --list-scenes).")
    parser.add_argument("--demo", action="store_true", help="Build full deck covering all 16 scenes.")
    parser.add_argument("--scenes", help="Comma-separated scene IDs to compose.")
    parser.add_argument("--brand-dna", type=Path, help="Optional brand_dna.json from brand_dna.py.")
    parser.add_argument("--rtl", action="store_true", help="Mirror layout horizontally and bind Arabic RTL typography.")
    parser.add_argument("-o", "--output", type=Path, default=Path("composed_deck.pptx"), help="Output .pptx path.")
    args = parser.parse_args(argv)

    if args.list_scenes:
        if args.json:
            payload = [
                {
                    "id": s.scene_id,
                    "slides": s.slides,
                    "mechanic": s.mechanic,
                    "description": s.description,
                }
                for s in SCENE_REGISTRY
            ]
            print(json.dumps(payload, indent=2))
        else:
            total = sum(s.slides for s in SCENE_REGISTRY)
            print(f"Available Scenes ({len(SCENE_REGISTRY)} scenes, {total} demo slides):")
            for i, s in enumerate(SCENE_REGISTRY, start=1):
                print(f"  {i:2d}. {s.scene_id:<28} ({s.slides}s)  {s.mechanic} — {s.description}")
        return 0

    if not args.demo and not args.scenes:
        parser.error("Provide --demo, --scenes <id1,id2,...>, or --list-scenes.")

    if args.demo:
        selected = [s.scene_id for s in SCENE_REGISTRY]
    else:
        selected = [part.strip() for part in args.scenes.split(",") if part.strip()]

    dna = json.loads(args.brand_dna.read_text(encoding="utf-8")) if args.brand_dna else None
    result = compose_deck(selected, args.output, brand_dna=dna, rtl=args.rtl)
    print(
        f"Composed {result['slide_count']} slides ({len(result['scenes'])} scenes, "
        f"brand={result['brand']!r}, rtl={result['rtl']}) -> {result['output']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
