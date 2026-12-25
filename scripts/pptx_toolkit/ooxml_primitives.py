#!/usr/bin/env python3
"""Layout-agnostic OOXML, Brand DNA, WCAG, Morph, 3D, Timing, and RTL primitives (v9.0).

Pure atomic helpers extracted from legacy scene_composer.py for bespoke, blank-canvas
PowerPoint generation. Intentionally contains ZERO hardcoded slide coordinates,
ZERO stamped chrome/header wrappers, and ZERO card-grid builders.

Every new presentation MUST start from ``new_blank_presentation()`` and compose each
slide from scratch according to a validated ``blueprint.json``.
"""

from __future__ import annotations

import sys
import tempfile
import zipfile
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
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

_SHAPE_ID_SEQ = 60000


def next_shape_id() -> str:
    global _SHAPE_ID_SEQ
    _SHAPE_ID_SEQ += 1
    return str(_SHAPE_ID_SEQ)


def pos_angle(deg: float) -> str:
    return str(int(round((deg % 360.0) * 60000.0)) % 21600000)


# ---------------------------------------------------------------------------
# Color & WCAG Contrast Utilities
# ---------------------------------------------------------------------------
def clean_hex(hx: str) -> str:
    h = str(hx).strip().lstrip("#").upper()
    if len(h) != 6 or any(c not in "0123456789ABCDEF" for c in h):
        raise ValueError(f"Expected 6-digit hex color, got {hx!r}")
    return h


def hex_to_rgb(hx: str) -> tuple[int, int, int]:
    h = clean_hex(hx)
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def rgb_to_hex(rgb: tuple[float, float, float]) -> str:
    return (
        f"{max(0, min(255, int(round(rgb[0])))):02X}"
        f"{max(0, min(255, int(round(rgb[1])))):02X}"
        f"{max(0, min(255, int(round(rgb[2])))):02X}"
    )


def to_pptx_color(hx_or_rgb: str | tuple[int, int, int]) -> RGBColor:
    r, g, b = hex_to_rgb(hx_or_rgb) if isinstance(hx_or_rgb, str) else hx_or_rgb
    return RGBColor(r, g, b)


def mix_hex(base_hex: str, target_hex: str, w_target: float) -> str:
    w = max(0.0, min(1.0, w_target))
    br, bg, bb = hex_to_rgb(base_hex)
    tr, tg, tb = hex_to_rgb(target_hex)
    return rgb_to_hex(
        (br * (1 - w) + tr * w, bg * (1 - w) + tg * w, bb * (1 - w) + tb * w)
    )


def luminance(hx: str) -> float:
    def _ch(v: int) -> float:
        s = v / 255.0
        return s / 12.92 if s <= 0.04045 else ((s + 0.055) / 1.055) ** 2.4

    r, g, b = hex_to_rgb(hx)
    return 0.2126 * _ch(r) + 0.7152 * _ch(g) + 0.722 * 0.0 + 0.0722 * _ch(b)


def contrast_ratio(fg_hex: str, bg_hex: str) -> float:
    l1, l2 = luminance(fg_hex), luminance(bg_hex)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def safe_ink(bg_hex: str, preferred_hex: str | None = None, min_ratio: float = 4.8) -> str:
    """Guarantee WCAG contrast >= min_ratio between ink and background hex."""
    bg = clean_hex(bg_hex)
    if preferred_hex:
        pref = clean_hex(preferred_hex)
        if contrast_ratio(pref, bg) >= min_ratio:
            return pref
    dark, light = "0F172A", "FFFFFF"
    best = light if contrast_ratio(light, bg) >= contrast_ratio(dark, bg) else dark
    if preferred_hex:
        pref = clean_hex(preferred_hex)
        lo, hi, chosen = 0.0, 1.0, best
        for _ in range(16):
            mid = (lo + hi) / 2.0
            cand = mix_hex(pref, best, mid)
            if contrast_ratio(cand, bg) >= min_ratio:
                chosen = cand
                hi = mid
            else:
                lo = mid
        return chosen
    return best


def darken(hx: str, factor: float = 0.28) -> str:
    return mix_hex(hx, "000000", factor)


def lighten(hx: str, factor: float = 0.25) -> str:
    return mix_hex(hx, "FFFFFF", factor)


# ---------------------------------------------------------------------------
# Brand DNA Context (Tokens Only — No Layout Assumptions)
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
    surface: str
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


def build_brand_ctx(brand_dna: dict[str, Any] | None = None, rtl: bool = False) -> BrandCtx:
    dna = brand_dna if brand_dna else DEFAULT_BRAND_DNA
    theme_obj = dna.get("theme", dna)
    raw_colors = theme_obj.get("colors", {})
    colors: dict[str, str] = {}
    for slot in THEME_SLOTS:
        fallback = DEFAULT_BRAND_DNA["theme"]["colors"][slot]
        colors[slot] = clean_hex(raw_colors.get(slot, fallback))

    polarity = dna.get("logo_metrics", {}).get("recommended_canvas_polarity")
    if polarity not in ("light", "dark"):
        polarity = "light" if luminance(colors["lt1"]) >= 0.5 else "dark"

    surfaces = dna.get("hue_tinted_surfaces", {})
    bg = colors["lt1"]
    bg_tint = clean_hex(surfaces.get("canvas_tint_4pct", colors["lt2"]))
    surface = clean_hex(
        surfaces.get("card_surface_8pct", mix_hex(bg, colors["accent1"], 0.07))
    )
    border = clean_hex(
        surfaces.get("subtle_border_14pct", mix_hex(bg, colors["accent1"], 0.16))
    )
    ink = safe_ink(bg, colors["dk1"], min_ratio=7.0)
    ink_muted = safe_ink(bg_tint, colors["dk2"], min_ratio=4.8)

    raw_ramp = dna.get("colorblind_safe_chart_ramp") or []
    ramp = [clean_hex(c) for c in raw_ramp if c] or [
        colors["accent1"],
        colors["accent2"],
        colors["accent3"],
        colors["accent4"],
        colors["accent5"],
        colors["accent6"],
    ]

    geom = dna.get("geometry_hints", {})
    return BrandCtx(
        dna=dna,
        rtl=rtl,
        name=str(dna.get("brand_name") or theme_obj.get("name") or "Brand"),
        polarity=polarity,
        colors=colors,
        bg=bg,
        bg_tint=bg_tint,
        surface=surface,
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
        corner_pt=float(geom.get("corner_radius_pt", 6)),
        stroke_pt=float(geom.get("stroke_pt", 1.25)),
    )


# ---------------------------------------------------------------------------
# Blank-Canvas Initialization & Brand Theme Injection
# ---------------------------------------------------------------------------
def new_blank_presentation() -> tuple[Presentation, Any]:
    """Create a bare 16:9 widescreen Presentation with zero template placeholders."""
    prs = Presentation()
    prs.slide_width = Inches(SLIDE_W_IN)
    prs.slide_height = Inches(SLIDE_H_IN)
    blank_layout = prs.slide_layouts[6]
    return prs, blank_layout


def apply_theme_xml(pptx_path: Path, ctx: BrandCtx) -> None:
    """Inject all 12 exact Brand DNA color slots into ppt/theme/theme1.xml and repack cleanly."""
    with tempfile.TemporaryDirectory() as td:
        unpacked = Path(td)
        with zipfile.ZipFile(pptx_path, "r") as zf:
            safe_extract(zf, unpacked)

        theme_file = unpacked / "ppt" / "theme" / "theme1.xml"
        if theme_file.is_file():
            tree = etree.parse(str(theme_file))
            root = tree.getroot()
            root.set("name", ctx.name)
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


# ---------------------------------------------------------------------------
# Transitions, Effects, Gradients, 3D, and Timing Primitives
# ---------------------------------------------------------------------------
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
    """Inject schema-valid <p159:morph option='byObject'/> with <mc:Fallback><p:fade/>."""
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
    fill.fore_color.rgb = to_pptx_color(hex_color)


def set_bg_gradient(slide, hex1: str, hex2: str, angle_deg: float = 135.0) -> None:
    bg = slide.background
    fill = bg.fill
    fill.gradient()
    fill.gradient_angle = angle_deg
    stops = fill.gradient_stops
    stops[0].color.rgb = to_pptx_color(hex1)
    stops[1].color.rgb = to_pptx_color(hex2)


def _strip_effect_ref(shape) -> None:
    style = shape._element.find(f"{{{P_NS}}}style")
    if style is not None:
        eff_ref = style.find(f"{{{A_NS}}}effectRef")
        if eff_ref is not None:
            eff_ref.set("idx", "0")


def _ensure_effect_lst(spPr):
    eff = spPr.find(f"{{{A_NS}}}effectLst")
    if eff is None:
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
    shdw.set("dir", pos_angle(dir_deg))
    shdw.set("algn", "ctr")
    shdw.set("rotWithShape", "0")
    srgb = etree.SubElement(shdw, f"{{{A_NS}}}srgbClr")
    srgb.set("val", clean_hex(hex_color))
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
    rot.set("lat", pos_angle(lat_deg))
    rot.set("lon", pos_angle(lon_deg))
    rot.set("rev", pos_angle(rev_deg))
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
    srgb.set("val", clean_hex(extrusion_hex))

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
        srgb.set("val", clean_hex(hx))
        if alp < 100:
            a = etree.SubElement(srgb, f"{{{A_NS}}}alpha")
            a.set("val", str(int(alp * 1000)))
    lin = etree.SubElement(grad, f"{{{A_NS}}}lin")
    lin.set("ang", pos_angle(angle_deg))
    lin.set("scaled", "1")

    ln = spPr.find(f"{{{A_NS}}}ln")
    if ln is not None:
        spPr.insert(list(spPr).index(ln), grad)
    else:
        spPr.append(grad)


def inject_entrance_timing(
    slide,
    shape_ids: list[int | str],
    effect: str = "fade",
    dur_ms: int = 450,
    stagger_ms: int = 120,
) -> None:
    """Attach clean schema-valid <p:timing> entrance animations for target shape IDs."""
    sld = slide._element
    old = sld.find(f"{{{P_NS}}}timing")
    if old is not None:
        sld.remove(old)

    par_nodes = []
    nid = 3
    for idx, sid in enumerate(shape_ids):
        delay = idx * stagger_ms
        n_par = nid
        n_set = nid + 1
        n_eff = nid + 2
        nid += 3
        par_nodes.append(
            f'<p:par><p:cTn id="{n_par}" fill="hold">'
            f'<p:stCondLst><p:cond delay="{delay}"/></p:stCondLst>'
            f'<p:childTnLst>'
            f'<p:set><p:cBhvr><p:cTn id="{n_set}" dur="1" fill="hold">'
            f'<p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn>'
            f'<p:tgtEl><p:spTgt spid="{sid}"/></p:tgtEl>'
            f'<p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst>'
            f'</p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set>'
            f'<p:animEffect transition="in" filter="{effect}">'
            f'<p:cBhvr><p:cTn id="{n_eff}" dur="{dur_ms}"/>'
            f'<p:tgtEl><p:spTgt spid="{sid}"/></p:tgtEl></p:cBhvr>'
            f'</p:animEffect>'
            f'</p:childTnLst></p:cTn></p:par>'
        )

    timing_xml = (
        f'<p:timing xmlns:p="{P_NS}">'
        f'<p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot">'
        f'<p:childTnLst><p:seq concurrent="1" nextAc="seek">'
        f'<p:cTn id="2" dur="indefinite" nodeType="mainSeq">'
        f'<p:childTnLst>{"".join(par_nodes)}</p:childTnLst>'
        f'</p:cTn>'
        f'<p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>'
        f'<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst>'
        f'</p:seq></p:childTnLst></p:cTn></p:par></p:tnLst>'
        f'</p:timing>'
    )
    sld.append(etree.fromstring(timing_xml))


# ---------------------------------------------------------------------------
# Atomic Shape, Geometry & Typography Primitives (RTL-Safe + WCAG-Verified)
# ---------------------------------------------------------------------------
def apply_run_style(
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
    run.font.color.rgb = to_pptx_color(hex_color or ctx.ink)
    fname = FONT_MONO if (mono and not has_rtl) else (ctx.font_bold() if bold else ctx.font_main())
    run.font.name = fname

    rPr = run._r.get_or_add_rPr()
    rPr.set("lang", "ar-SA" if has_rtl else "en-US")
    for tag in ("latin", "ea", "cs"):
        el = rPr.find(f"{{{A_NS}}}{tag}")
        if el is None:
            el = etree.SubElement(rPr, f"{{{A_NS}}}{tag}")
        el.set("typeface", FONT_AR if (tag == "cs" and has_rtl) else fname)


def add_shape(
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
        sh.fill.fore_color.rgb = to_pptx_color(fill_hex)
        if alpha_pct < 100:
            set_fill_alpha(sh, alpha_pct)
    if line_hex is None:
        sh.line.fill.background()
    else:
        sh.line.color.rgb = to_pptx_color(line_hex)
        sh.line.width = Pt(line_pt if line_pt is not None else ctx.stroke_pt)
        if line_alpha_pct < 100:
            set_line_alpha(sh, line_alpha_pct)
    if radius is not None and len(sh.adjustments) > 0:
        sh.adjustments[0] = max(0.0, min(0.5, radius))
    if rot_deg != 0.0:
        sh.rotation = (-rot_deg if (ctx.rtl and mirror) else rot_deg) % 360.0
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
    safe = safe_ink(bg_ref, hex_color or ctx.ink, min_ratio=min_r)
    apply_run_style(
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
        tb.rotation = (-rot_deg if (ctx.rtl and mirror) else rot_deg) % 360.0
    if name:
        tb.name = name
    return tb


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
    cNvPr.set("id", next_shape_id())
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
        ("adj1", f"val {pos_angle(start_deg)}"),
        ("adj2", f"val {pos_angle(end_deg)}"),
        ("adj3", f"val {int(round(thickness_ratio * 100000))}"),
    ):
        gd = etree.SubElement(avLst, f"{{{A_NS}}}gd")
        gd.set("name", gd_name)
        gd.set("fmla", fmla)

    solidFill = etree.SubElement(spPr, f"{{{A_NS}}}solidFill")
    srgb = etree.SubElement(solidFill, f"{{{A_NS}}}srgbClr")
    srgb.set("val", clean_hex(fill_hex))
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
    cNvPr.set("id", next_shape_id())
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
            for cx_p, cy_p in ((cmd[1], cmd[2]), (cmd[3], cmd[4]), (cmd[5], cmd[6])):
                pt = etree.SubElement(el, f"{{{A_NS}}}pt")
                pt.set("x", str(int(_mx(cx_p))))
                pt.set("y", str(int(cy_p)))
        elif op == "Z":
            etree.SubElement(path, f"{{{A_NS}}}close")

    solidFill = etree.SubElement(spPr, f"{{{A_NS}}}solidFill")
    srgb = etree.SubElement(solidFill, f"{{{A_NS}}}srgbClr")
    srgb.set("val", clean_hex(fill_hex))
    if alpha_pct < 100:
        alp = etree.SubElement(srgb, f"{{{A_NS}}}alpha")
        alp.set("val", str(int(alpha_pct * 1000)))

    ln = etree.SubElement(spPr, f"{{{A_NS}}}ln")
    etree.SubElement(ln, f"{{{A_NS}}}noFill")
    etree.SubElement(spPr, f"{{{A_NS}}}effectLst")
    return sp
