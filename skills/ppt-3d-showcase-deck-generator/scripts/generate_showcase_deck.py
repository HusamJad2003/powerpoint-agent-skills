#!/usr/bin/env python3
"""
Generate the 14-slide 16:9 bilingual (Arabic RTL + English) executive showcase deck:
    templates/Power_Skills_3D_Motion_Showcase.pptx

Features:
- 24-Skill Architecture across 6 Domains (zero external platform/source noise).
- Dark navy/slate + gold/cyan palette (#0B1220, #131E33, #F59E0B, #38BDF8, #F8FAFC).
- True Arabic RTL paragraphs using Dubai font (lang="ar-SA", <a:pPr rtl="1" algn="r"/>)
  with proper complex-script (<a:cs typeface="Dubai"/>) declarations.
  Arabic strings are NEVER manually reversed; English technical expressions stay in
  clean separate LTR paragraphs to guarantee flawless BiDi shaping in PowerPoint.
- Schema-valid OOXML <mc:AlternateContent> Morph transitions
  (http://schemas.microsoft.com/office/powerpoint/2015/09/main, <p159:morph option="byObject"/>)
  injected after <p:clrMapOvr> on slides 2..14.
- Valid ST_PositiveFixedAngle 3D camera rotations & blockArc donut rings.
- Zero hardcoded personal filesystem paths.

Usage:
    python generate_showcase_deck.py
    python generate_showcase_deck.py --output path/to/output.pptx
"""

from __future__ import annotations

import argparse
from pathlib import Path
from lxml import etree

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

# ---------------------------------------------------------------------------
# Namespaces & Palette
# ---------------------------------------------------------------------------
A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
P_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"
MC_NS = "http://schemas.openxmlformats.org/markup-compatibility/2006"
P14_NS = "http://schemas.microsoft.com/office/powerpoint/2010/main"
P159_NS = "http://schemas.microsoft.com/office/powerpoint/2015/09/main"

BG_DARK = RGBColor(0x0B, 0x12, 0x20)        # #0B1220
BG_DEEPER = RGBColor(0x07, 0x0D, 0x18)      # #070D18
CARD_BG = RGBColor(0x13, 0x1E, 0x33)        # #131E33
CARD_BG_ALT = RGBColor(0x1A, 0x29, 0x44)    # #1A2944
CARD_GLASS = RGBColor(0x1E, 0x2F, 0x4D)     # #1E2F4D
BORDER = RGBColor(0x26, 0x3A, 0x5C)         # #263A5C
BORDER_SOFT = RGBColor(0x1D, 0x2E, 0x4B)

GOLD = RGBColor(0xF5, 0x9E, 0x0B)           # #F59E0B
GOLD_SOFT = RGBColor(0xFC, 0xD3, 0x4D)      # #FCD34D
GOLD_DARK = RGBColor(0x78, 0x35, 0x0F)
CYAN = RGBColor(0x38, 0xBD, 0xF8)           # #38BDF8
CYAN_SOFT = RGBColor(0x7D, 0xD3, 0xFC)
CYAN_DARK = RGBColor(0x0C, 0x4A, 0x6E)
EMERALD = RGBColor(0x10, 0xB9, 0x81)
ROSE = RGBColor(0xF4, 0x3F, 0x5E)
VIOLET = RGBColor(0xA7, 0x8B, 0xFA)
SLATE_MID = RGBColor(0x33, 0x41, 0x55)

TEXT_WHITE = RGBColor(0xF8, 0xFA, 0xFC)     # #F8FAFC
TEXT_LIGHT = RGBColor(0xE2, 0xE8, 0xF0)
TEXT_MUTED = RGBColor(0x94, 0xA3, 0xB8)
TEXT_DIM = RGBColor(0x64, 0x74, 0x8B)

FONT_AR = "Dubai"
FONT_EN = "Dubai"
FONT_MONO = "Consolas"

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)
TOTAL_SLIDES = 14


# ---------------------------------------------------------------------------
# OOXML Helpers (Morph Transitions, RTL, Fonts, Shadows, Glow, 3D Tilt)
# ---------------------------------------------------------------------------
def inject_morph_transition(slide, option: str = "byObject", duration_ms: int = 900) -> None:
    """Inject schema-valid <mc:AlternateContent> Morph transition into a slide."""
    sld = slide._element
    for child in list(sld):
        if child.tag == f"{{{P_NS}}}transition":
            sld.remove(child)
        elif child.tag == f"{{{MC_NS}}}AlternateContent" and child.find(f".//{{{P159_NS}}}morph") is not None:
            sld.remove(child)

    spd = "fast" if duration_ms <= 600 else ("med" if duration_ms <= 1200 else "slow")
    xml = f"""
    <mc:AlternateContent xmlns:mc="{MC_NS}" xmlns:p="{P_NS}" xmlns:p159="{P159_NS}">
      <mc:Choice Requires="p159">
        <p:transition spd="{spd}" p14:dur="{duration_ms}" xmlns:p14="{P14_NS}">
          <p159:morph option="{option}"/>
        </p:transition>
      </mc:Choice>
      <mc:Fallback>
        <p:transition spd="{spd}">
          <p:fade/>
        </p:transition>
      </mc:Fallback>
    </mc:AlternateContent>
    """.strip()
    ac_el = etree.fromstring(xml)
    clr = sld.find(f"{{{P_NS}}}clrMapOvr")
    if clr is not None:
        idx = list(sld).index(clr) + 1
    else:
        csld = sld.find(f"{{{P_NS}}}cSld")
        idx = list(sld).index(csld) + 1 if csld is not None else len(sld)
    sld.insert(idx, ac_el)


def set_shape_fill_alpha(shape, alpha_pct: int) -> None:
    spPr = shape._element.spPr
    solid = spPr.find(f"{{{A_NS}}}solidFill")
    if solid is None or len(solid) == 0:
        return
    clr_el = solid[0]
    for old in clr_el.findall(f"{{{A_NS}}}alpha"):
        clr_el.remove(old)
    alpha = etree.SubElement(clr_el, f"{{{A_NS}}}alpha")
    alpha.set("val", str(int(alpha_pct * 1000)))


def set_line_alpha(shape, alpha_pct: int) -> None:
    spPr = shape._element.spPr
    ln = spPr.find(f"{{{A_NS}}}ln")
    if ln is None:
        return
    solid = ln.find(f"{{{A_NS}}}solidFill")
    if solid is None or len(solid) == 0:
        return
    clr_el = solid[0]
    for old in clr_el.findall(f"{{{A_NS}}}alpha"):
        clr_el.remove(old)
    alpha = etree.SubElement(clr_el, f"{{{A_NS}}}alpha")
    alpha.set("val", str(int(alpha_pct * 1000)))


def add_shadow(shape, blur_pt: float = 16, dist_pt: float = 6, alpha_pct: int = 45,
               hex_color: str = "000000", dir_deg: int = 90) -> None:
    spPr = shape._element.spPr
    eff = spPr.find(f"{{{A_NS}}}effectLst")
    if eff is None:
        eff = etree.SubElement(spPr, f"{{{A_NS}}}effectLst")
    shdw = etree.SubElement(eff, f"{{{A_NS}}}outerShdw")
    shdw.set("blurRad", str(int(blur_pt * 12700)))
    shdw.set("dist", str(int(dist_pt * 12700)))
    shdw.set("dir", str(int((dir_deg % 360) * 60000)))
    shdw.set("algn", "ctr")
    shdw.set("rotWithShape", "0")
    srgb = etree.SubElement(shdw, f"{{{A_NS}}}srgbClr")
    srgb.set("val", hex_color.lstrip("#").upper())
    alpha = etree.SubElement(srgb, f"{{{A_NS}}}alpha")
    alpha.set("val", str(int(alpha_pct * 1000)))


def add_glow(shape, rad_pt: float = 12, alpha_pct: int = 45, hex_color: str = "38BDF8") -> None:
    spPr = shape._element.spPr
    eff = spPr.find(f"{{{A_NS}}}effectLst")
    if eff is None:
        eff = etree.SubElement(spPr, f"{{{A_NS}}}effectLst")
    glow = etree.SubElement(eff, f"{{{A_NS}}}glow")
    glow.set("rad", str(int(rad_pt * 12700)))
    srgb = etree.SubElement(glow, f"{{{A_NS}}}srgbClr")
    srgb.set("val", hex_color.lstrip("#").upper())
    alpha = etree.SubElement(srgb, f"{{{A_NS}}}alpha")
    alpha.set("val", str(int(alpha_pct * 1000)))


def add_3d_tilt(shape, rot_x_deg: float = 12, rot_y_deg: float = -18, rot_z_deg: float = 0,
                depth_pt: float = 10, depth_hex: str = "0B1220") -> None:
    spPr = shape._element.spPr
    for tag in ("scene3d", "sp3d"):
        old = spPr.find(f"{{{A_NS}}}{tag}")
        if old is not None:
            spPr.remove(old)

    def _pos_angle(deg: float) -> str:
        return str(int(round((deg % 360.0) * 60000)))

    scene3d = etree.SubElement(spPr, f"{{{A_NS}}}scene3d")
    cam = etree.SubElement(scene3d, f"{{{A_NS}}}camera")
    cam.set("prst", "perspectiveRelaxedModerately")
    rot = etree.SubElement(cam, f"{{{A_NS}}}rot")
    rot.set("lat", _pos_angle(rot_x_deg))
    rot.set("lon", _pos_angle(rot_y_deg))
    rot.set("rev", _pos_angle(rot_z_deg))
    lgt = etree.SubElement(scene3d, f"{{{A_NS}}}lightRig")
    lgt.set("rig", "threePt")
    lgt.set("dir", "t")

    sp3d = etree.SubElement(spPr, f"{{{A_NS}}}sp3d")
    sp3d.set("extrusionH", str(int(depth_pt * 12700)))
    bevel_t = etree.SubElement(sp3d, f"{{{A_NS}}}bevelT")
    bevel_t.set("w", str(int(3.5 * 12700)))
    bevel_t.set("h", str(int(2.0 * 12700)))
    bevel_t.set("prst", "circle")
    ext_clr = etree.SubElement(sp3d, f"{{{A_NS}}}extrusionClr")
    srgb = etree.SubElement(ext_clr, f"{{{A_NS}}}srgbClr")
    srgb.set("val", depth_hex.lstrip("#").upper())


def style_paragraph(p, text: str, font_size: float = 12, color: RGBColor = TEXT_WHITE,
                    bold: bool = False, rtl: bool = False, align: PP_ALIGN = PP_ALIGN.LEFT,
                    font_name: str = FONT_AR, lang: str | None = None,
                    line_spacing: float = 1.15, space_after: float = 0, space_before: float = 0) -> None:
    p.alignment = align
    p.line_spacing = line_spacing
    p.space_after = Pt(space_after)
    p.space_before = Pt(space_before)

    pPr = p._p.get_or_add_pPr()
    pPr.set("rtl", "1" if rtl else "0")
    algn_map = {
        PP_ALIGN.LEFT: "l",
        PP_ALIGN.RIGHT: "r",
        PP_ALIGN.CENTER: "ctr",
        PP_ALIGN.JUSTIFY: "just",
    }
    if align in algn_map:
        pPr.set("algn", algn_map[align])

    run = p.add_run()
    run.text = text
    run.font.size = Pt(font_size)
    run.font.bold = bold
    run.font.color.rgb = color
    run.font.name = font_name

    rPr = run._r.get_or_add_rPr()
    rPr.set("lang", lang if lang else ("ar-SA" if rtl else "en-US"))
    for tag in ("latin", "ea", "cs"):
        el = rPr.find(f"{{{A_NS}}}{tag}")
        if el is None:
            el = etree.SubElement(rPr, f"{{{A_NS}}}{tag}")
        el.set("typeface", font_name)


def add_bg(slide, color: RGBColor = BG_DARK) -> None:
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_rect(slide, x, y, w, h, fill: RGBColor | None = CARD_BG, line: RGBColor | None = BORDER,
             line_pt: float = 0.75, radius: float = 0.06, shape_type=MSO_SHAPE.ROUNDED_RECTANGLE,
             name: str | None = None, alpha_pct: int = 100, line_alpha_pct: int = 100):
    shp = slide.shapes.add_shape(shape_type, Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        shp.name = name
    if shape_type == MSO_SHAPE.ROUNDED_RECTANGLE and shp.adjustments:
        shp.adjustments[0] = radius
    if fill is not None:
        shp.fill.solid()
        shp.fill.fore_color.rgb = fill
        if alpha_pct < 100:
            set_shape_fill_alpha(shp, alpha_pct)
    else:
        shp.fill.background()
    if line is not None and line_pt > 0:
        shp.line.color.rgb = line
        shp.line.width = Pt(line_pt)
        if line_alpha_pct < 100:
            set_line_alpha(shp, line_alpha_pct)
    else:
        shp.line.fill.background()
    shp.shadow.inherit = False
    return shp


def add_text_box(slide, x, y, w, h, text: str, font_size: float = 12, color: RGBColor = TEXT_WHITE,
                 bold: bool = False, rtl: bool = False, align: PP_ALIGN = PP_ALIGN.LEFT,
                 anchor: MSO_ANCHOR = MSO_ANCHOR.TOP, font_name: str = FONT_AR,
                 line_spacing: float = 1.15, name: str | None = None,
                 margin_lr: float = 0.04, margin_tb: float = 0.02):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        tb.name = name
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = Inches(margin_lr)
    tf.margin_right = Inches(margin_lr)
    tf.margin_top = Inches(margin_tb)
    tf.margin_bottom = Inches(margin_tb)
    style_paragraph(tf.paragraphs[0], text, font_size=font_size, color=color, bold=bold,
                    rtl=rtl, align=align, font_name=font_name, line_spacing=line_spacing)
    return tb


def add_badge(slide, x, y, w, h, text: str, bg: RGBColor = CYAN_DARK, border: RGBColor = CYAN,
              fg: RGBColor = CYAN_SOFT, font_size: float = 9.5, rtl: bool = False, bold: bool = True):
    shp = add_rect(slide, x, y, w, h, fill=bg, line=border, line_pt=0.8, radius=0.45, alpha_pct=85)
    tf = shp.text_frame
    tf.word_wrap = False
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.06)
    tf.margin_right = Inches(0.06)
    tf.margin_top = Inches(0.01)
    tf.margin_bottom = Inches(0.01)
    style_paragraph(tf.paragraphs[0], text, font_size=font_size, color=fg, bold=bold,
                    rtl=rtl, align=PP_ALIGN.CENTER, line_spacing=1.0)
    return shp


def add_split_header_bar(slide, x: float, y: float, w: float, en_left: str, ar_right: str,
                         en_color: RGBColor = TEXT_MUTED, ar_color: RGBColor = GOLD_SOFT,
                         en_size: float = 9.5, ar_size: float = 12.2) -> None:
    """Clean BiDi-safe card header: pure English LTR on left, pure Arabic RTL on right."""
    add_text_box(slide, x, y, w * 0.48, 0.32, en_left, font_size=en_size, color=en_color,
                 bold=True, rtl=False, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.MIDDLE)
    add_text_box(slide, x + w * 0.48, y, w * 0.52, 0.32, ar_right, font_size=ar_size, color=ar_color,
                 bold=True, rtl=True, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)


def add_ambient_orbs(slide, slide_num: int) -> None:
    x1 = 10.6 - (slide_num % 4) * 0.45
    y1 = -0.9 + (slide_num % 3) * 0.35
    orb1 = add_rect(slide, x1, y1, 3.8, 3.8, fill=CYAN, line=None,
                    shape_type=MSO_SHAPE.OVAL, name="!!orb_cyan", alpha_pct=7)
    add_glow(orb1, rad_pt=36, alpha_pct=18, hex_color="38BDF8")

    x2 = -1.2 + (slide_num % 3) * 0.55
    y2 = 4.9 - (slide_num % 4) * 0.25
    orb2 = add_rect(slide, x2, y2, 3.4, 3.4, fill=GOLD, line=None,
                    shape_type=MSO_SHAPE.OVAL, name="!!orb_gold", alpha_pct=6)
    add_glow(orb2, rad_pt=32, alpha_pct=16, hex_color="F59E0B")


def add_header(slide, slide_num: int, section_en: str, title_ar: str, subtitle_en: str,
               accent: RGBColor = GOLD) -> None:
    add_bg(slide, BG_DARK)
    add_ambient_orbs(slide, slide_num)

    add_rect(slide, 0, 0, 13.333, 0.055, fill=accent, line=None,
             shape_type=MSO_SHAPE.RECTANGLE, name="!!top_rule")

    add_badge(slide, 0.55, 0.28, 2.75, 0.30, section_en,
              bg=CARD_BG_ALT, border=accent, fg=GOLD_SOFT if accent == GOLD else CYAN_SOFT,
              font_size=8.8, rtl=False)

    add_text_box(slide, 3.40, 0.22, 9.38, 0.56, title_ar,
                 font_size=24, color=TEXT_WHITE, bold=True, rtl=True,
                 align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.05)

    add_text_box(slide, 3.40, 0.80, 9.38, 0.34, subtitle_en,
                 font_size=11.3, color=TEXT_MUTED, bold=False, rtl=False,
                 align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.05)

    add_rect(slide, 0.55, 1.24, 12.23, 0.018, fill=BORDER, line=None,
             shape_type=MSO_SHAPE.RECTANGLE, name="!!header_line")


def add_footer(slide, slide_num: int, hint_en: str = "power-skills-hub  •  24 Bilingual AI Agent Skills (AR + EN)") -> None:
    add_rect(slide, 0.55, 6.95, 12.23, 0.014, fill=BORDER_SOFT, line=None,
             shape_type=MSO_SHAPE.RECTANGLE)
    prog_w = 12.23 * (slide_num / TOTAL_SLIDES)
    add_rect(slide, 0.55, 6.94, prog_w, 0.036, fill=GOLD, line=None,
             shape_type=MSO_SHAPE.RECTANGLE, name="!!progress_bar")

    add_text_box(slide, 0.55, 7.03, 8.2, 0.32, hint_en,
                 font_size=9.5, color=TEXT_DIM, rtl=False, align=PP_ALIGN.LEFT,
                 anchor=MSO_ANCHOR.MIDDLE)

    add_text_box(slide, 11.2, 7.03, 1.58, 0.32, f"{slide_num:02d}  /  {TOTAL_SLIDES:02d}",
                 font_size=10, color=GOLD_SOFT, bold=True, rtl=False, align=PP_ALIGN.RIGHT,
                 anchor=MSO_ANCHOR.MIDDLE)


def add_donut_arc(slide, cx: float, cy: float, outer_d: float, pct: int, color: RGBColor,
                  track_color: RGBColor = SLATE_MID, thickness_ratio: float = 0.16,
                  label_text: str | None = None, sublabel_ar: str | None = None) -> None:
    x = cx - outer_d / 2
    y = cy - outer_d / 2

    track = add_rect(slide, x, y, outer_d, outer_d, fill=track_color, line=None,
                     shape_type=MSO_SHAPE.DONUT, alpha_pct=65)
    if track.adjustments:
        track.adjustments[0] = thickness_ratio

    start_deg = 270.0
    end_deg = (start_deg + max(5.0, min(359.0, 360.0 * (pct / 100.0)))) % 360.0
    arc = slide.shapes.add_shape(MSO_SHAPE.BLOCK_ARC, Inches(x), Inches(y), Inches(outer_d), Inches(outer_d))
    arc.fill.solid()
    arc.fill.fore_color.rgb = color
    arc.line.fill.background()
    prst_geom = arc._element.spPr.find(f"{{{A_NS}}}prstGeom")
    av_lst = prst_geom.find(f"{{{A_NS}}}avLst")
    if av_lst is None:
        av_lst = etree.SubElement(prst_geom, f"{{{A_NS}}}avLst")
    for old_gd in list(av_lst):
        av_lst.remove(old_gd)
    for gname, gval in [
        ("adj1", int(round(start_deg * 60000))),
        ("adj2", int(round(end_deg * 60000))),
        ("adj3", int(round(thickness_ratio * 100000))),
    ]:
        gd = etree.SubElement(av_lst, f"{{{A_NS}}}gd")
        gd.set("name", gname)
        gd.set("fmla", f"val {gval}")
    add_glow(arc, rad_pt=8, alpha_pct=38, hex_color=f"{color[0]:02X}{color[1]:02X}{color[2]:02X}")

    if label_text:
        add_text_box(slide, x + 0.12, cy - 0.30, outer_d - 0.24, 0.44, label_text,
                     font_size=22, color=TEXT_WHITE, bold=True, rtl=False,
                     align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    if sublabel_ar:
        add_text_box(slide, x + 0.08, cy + 0.12, outer_d - 0.16, 0.34, sublabel_ar,
                     font_size=9.5, color=TEXT_MUTED, bold=False, rtl=True,
                     align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)


def add_connector_arrow(slide, x: float, y: float, w: float, h: float, fill: RGBColor = GOLD) -> None:
    arr = add_rect(slide, x, y, w, h, fill=fill, line=None, shape_type=MSO_SHAPE.RIGHT_ARROW)
    add_glow(arr, rad_pt=6, alpha_pct=35, hex_color=f"{fill[0]:02X}{fill[1]:02X}{fill[2]:02X}")


# ---------------------------------------------------------------------------
# Slide Builders (14 Distinct Showcase Slides)
# ---------------------------------------------------------------------------
def build_slide_01_hero(slide) -> None:
    add_bg(slide, BG_DEEPER)
    add_ambient_orbs(slide, 1)

    for gx in [0.9, 2.2, 3.5]:
        add_rect(slide, gx, 0, 0.01, 7.5, fill=BORDER_SOFT, line=None, shape_type=MSO_SHAPE.RECTANGLE, alpha_pct=35)

    back_card = add_rect(slide, 0.72, 1.80, 3.85, 3.85, fill=CYAN_DARK, line=CYAN, line_pt=1.0,
                         radius=0.07, name="!!orbit_back", alpha_pct=28)
    add_3d_tilt(back_card, rot_x_deg=14, rot_y_deg=20, depth_pt=14, depth_hex="082F49")

    mid_card = add_rect(slide, 1.05, 1.50, 3.85, 3.85, fill=CARD_BG_ALT, line=GOLD, line_pt=1.2,
                        radius=0.07, name="!!orbit_mid", alpha_pct=88)
    add_3d_tilt(mid_card, rot_x_deg=10, rot_y_deg=12, depth_pt=10, depth_hex="0B1220")
    add_shadow(mid_card, blur_pt=24, dist_pt=14, alpha_pct=55)

    add_donut_arc(slide, 2.98, 2.92, 1.65, 75, GOLD, track_color=BORDER, thickness_ratio=0.17,
                  label_text="270°", sublabel_ar="دوران كامل")
    for i, (bh, bc) in enumerate(zip([0.42, 0.72, 0.56, 0.96, 0.78], [CYAN_DARK, CYAN, VIOLET, GOLD, EMERALD])):
        b = add_rect(slide, 1.62 + i * 0.56, 4.92 - bh, 0.36, bh, fill=bc, line=None, radius=0.15)
        add_glow(b, rad_pt=8, alpha_pct=40, hex_color=f"{bc[0]:02X}{bc[1]:02X}{bc[2]:02X}")

    add_badge(slide, 0.55, 5.75, 2.05, 0.34, "Morph  <p159:morph/>", bg=CARD_BG, border=CYAN, fg=CYAN_SOFT, font_size=9.5)
    add_badge(slide, 2.80, 5.75, 2.15, 0.34, "14 Slides  •  16:9 HD", bg=CARD_BG, border=GOLD, fg=GOLD_SOFT, font_size=9.5)

    add_badge(slide, 9.05, 1.25, 3.73, 0.36, "POWER SKILLS HUB  •  24 AGENT SKILLS",
              bg=CARD_BG_ALT, border=GOLD, fg=GOLD_SOFT, font_size=9.2)

    add_text_box(slide, 5.25, 1.82, 7.53, 1.65,
                 "مركز مهارات العرض\nوالموشن ثلاثي الأبعاد",
                 font_size=40, color=TEXT_WHITE, bold=True, rtl=True,
                 align=PP_ALIGN.RIGHT, line_spacing=1.12)

    add_text_box(slide, 5.25, 3.55, 7.53, 0.52,
                 "PowerPoint 3D Motion  •  Morph  •  Power BI  •  AI Automation  •  Excel",
                 font_size=14.5, color=CYAN_SOFT, bold=True, rtl=False,
                 align=PP_ALIGN.RIGHT, line_spacing=1.1)

    add_rect(slide, 7.45, 4.20, 5.33, 0.045, fill=GOLD, line=None, shape_type=MSO_SHAPE.RECTANGLE)

    add_text_box(slide, 5.25, 4.40, 7.53, 0.85,
                 "منظومة عملية ثنائية اللغة تضم أربعاً وعشرين مهارة مستقلة لوكلاء الذكاء الاصطناعي عبر ستة مجالات متكاملة: تصميم الشرائح، الحركة ثلاثية الأبعاد، التفاعل، الأتمتة، ذكاء الأعمال والتقارير.",
                 font_size=13.2, color=TEXT_LIGHT, rtl=True, align=PP_ALIGN.RIGHT, line_spacing=1.30)

    stats = [
        ("24", "مهارة متخصصة", GOLD),
        ("6", "مجالات رئيسية", CYAN),
        ("5", "حركات مجسمة", VIOLET),
        ("14", "شريحة تفاعلية", EMERALD),
    ]
    for idx, (num, lbl, col) in enumerate(stats):
        sx = 5.45 + idx * 1.88
        add_rect(slide, sx, 5.55, 1.68, 1.00, fill=CARD_BG, line=BORDER, line_pt=0.9, radius=0.08)
        add_rect(slide, sx + 0.20, 5.55, 1.28, 0.045, fill=col, line=None, shape_type=MSO_SHAPE.RECTANGLE)
        add_text_box(slide, sx + 0.08, 5.66, 1.52, 0.44, num, font_size=22, color=col, bold=True,
                     rtl=False, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        add_text_box(slide, sx + 0.08, 6.12, 1.52, 0.34, lbl, font_size=10.5, color=TEXT_MUTED,
                     rtl=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

    add_footer(slide, 1, "Executive Showcase  •  Morph transitions enabled across all 14 slides")


def build_slide_02_overview(slide) -> None:
    add_header(slide, 2, "02  •  24-SKILL ARCHITECTURE",
               "منظومة الـ 24 مهارة احترافية عبر 6 مجالات",
               "24-Skill Modular Architecture across 6 Specialized Domains — Standalone & Ready for AI Agents", GOLD)

    # Top Architectural Summary Strip
    bar_items = [
        ("6 Domains", "ستة مجالات متخصصة", CYAN, 2.85),
        ("24 Skills", "مهارات مستقلة قابلة للتثبيت", GOLD, 2.85),
        ("AR + EN", "مسارات واجهة ثنائية اللغة", EMERALD, 2.85),
        ("MS Specs", "توثيق رسمي ومخططات جاهزة", VIOLET, 2.85),
    ]
    fx = 0.55
    for i, (en_lbl, ar_lbl, col, sw) in enumerate(bar_items):
        box = add_rect(slide, fx, 1.48, sw, 0.80, fill=CARD_BG_ALT, line=col, line_pt=1.1, radius=0.08)
        add_shadow(box, blur_pt=10, dist_pt=3, alpha_pct=34)
        add_text_box(slide, fx + 0.08, 1.54, sw - 0.16, 0.36, en_lbl, font_size=16, color=col,
                     bold=True, rtl=False, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        add_text_box(slide, fx + 0.08, 1.90, sw - 0.16, 0.30, ar_lbl, font_size=10, color=TEXT_LIGHT,
                     rtl=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        fx += sw + 0.275

    # 6 Domain Cards (3×2) listing exact 24 skill names!
    domains = [
        ("DOMAIN 01  •  6 SKILLS", "تصميم الشرائح والواجهة", CYAN, [
            "ppt-ribbon-buttons-and-shortcuts",
            "ppt-slide-master-and-brand-themes",
            "ppt-consulting-slides-and-scqa",
            "ppt-merge-shapes-and-image-masking",
            "ppt-glassmorphism-neumorphism-and-lighting",
            "ppt-data-charts-and-infographics",
        ]),
        ("DOMAIN 02  •  5 SKILLS", "الموشن والتحولات السلسة", GOLD, [
            "ppt-simple-3d-motion-graphics",
            "ppt-morph-transition-mastery",
            "ppt-parallax-and-infinite-zoom",
            "ppt-motion-paths-and-looping-animations",
            "ppt-3d-showcase-deck-generator",
        ]),
        ("DOMAIN 03  •  3 SKILLS", "العروض التفاعلية والألعاب", EMERALD, [
            "ppt-slide-zoom-and-website-navigation",
            "ppt-interactive-quizzes-and-assessment",
            "ppt-spinning-wheel-and-3d-games",
        ]),
        ("DOMAIN 04  •  2 SKILLS", "الذكاء الاصطناعي والأتمتة", VIOLET, [
            "ppt-ai-presentation-pipelines",
            "ppt-python-ooxml-and-vba-automation",
        ]),
        ("DOMAIN 05  •  4 SKILLS", "ذكاء الأعمال ولوحات البيانات", CYAN, [
            "pbi-power-query-etl-and-data-prep",
            "pbi-star-schema-and-data-modeling",
            "pbi-dax-measures-and-time-intelligence",
            "pbi-modern-ux-bookmarks-and-ai-visuals",
        ]),
        ("DOMAIN 06  •  4 SKILLS", "التقارير وورش العمل وإكسل", ROSE, [
            "executive-and-academic-report-writing",
            "data-storytelling-and-workshop-facilitation",
            "excel-dashboards-pivots-and-slicers",
            "excel-shortcuts-printing-macros-and-megastat",
        ]),
    ]

    cw, ch, gx, gy = 3.88, 2.04, 0.295, 0.24
    for i, (tag, title_ar, col, slugs) in enumerate(domains):
        cx = 0.55 + (i % 3) * (cw + gx)
        cy = 2.48 + (i // 3) * (ch + gy)
        card = add_rect(slide, cx, cy, cw, ch, fill=CARD_BG, line=BORDER, line_pt=0.9, radius=0.06)
        add_shadow(card, blur_pt=12, dist_pt=4, alpha_pct=38)
        add_rect(slide, cx + 0.16, cy, cw - 0.32, 0.055, fill=col, line=None, shape_type=MSO_SHAPE.RECTANGLE)
        add_badge(slide, cx + 0.16, cy + 0.14, 1.72, 0.26, tag, bg=CARD_BG_ALT, border=col, fg=col, font_size=7.6)
        add_text_box(slide, cx + 1.92, cy + 0.12, cw - 2.06, 0.32, title_ar,
                     font_size=11.0, color=TEXT_WHITE, bold=True, rtl=True, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)

        tb = slide.shapes.add_textbox(Inches(cx + 0.16), Inches(cy + 0.52), Inches(cw - 0.32), Inches(ch - 0.62))
        tf = tb.text_frame
        tf.word_wrap = False
        for si, slug in enumerate(slugs):
            p = tf.paragraphs[0] if si == 0 else tf.add_paragraph()
            style_paragraph(p, f"•  {slug}", font_size=8.3, color=TEXT_LIGHT, bold=False,
                            rtl=False, align=PP_ALIGN.LEFT, font_name=FONT_MONO,
                            line_spacing=1.18, space_after=2.0)

    add_footer(slide, 2, "6 + 5 + 3 + 2 + 4 + 4  =  24 Standalone Skills  •  SKILL.md (<250 lines) + references/")


def build_slide_03_ribbon(slide) -> None:
    add_header(slide, 3, "03  •  UI & RIBBON MASTERY",
               "خريطة أزرار شريط باوربوينت السرية (عربي / إنجليزي)",
               "Essential PowerPoint Ribbon Tabs, Hidden Panes & Power-User Shortcuts (EN + AR Paths)", CYAN)

    ribbon = add_rect(slide, 0.55, 1.48, 12.23, 0.62, fill=CARD_BG_ALT, line=BORDER, line_pt=1.0, radius=0.05)
    add_shadow(ribbon, blur_pt=10, dist_pt=3, alpha_pct=30)
    tabs = [
        ("Home | الرئيسي", False),
        ("Insert | إدراج", False),
        ("Transitions | انتقالات", True),
        ("Animations | حركات", True),
        ("3D Model | مجسمات", True),
        ("Shape Format | تنسيق", False),
        ("View | عرض", False),
    ]
    tx = 0.72
    for label, active in tabs:
        tw = 1.62
        if active:
            add_rect(slide, tx, 1.56, tw, 0.45, fill=GOLD, line=None, radius=0.14)
            add_text_box(slide, tx + 0.04, 1.56, tw - 0.08, 0.45, label, font_size=9.2, color=BG_DARK,
                         bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        else:
            add_text_box(slide, tx + 0.04, 1.56, tw - 0.08, 0.45, label, font_size=9.2, color=TEXT_MUTED,
                         bold=False, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        tx += tw + 0.10

    buttons = [
        ("Selection Pane", "جزء التحديد", "Home > Select > Selection Pane",
         "الشريط الرئيسي > تحديد > جزء التحديد", "أعد تسمية العناصر بعلامتي تعجب لربط الأشكال المختلفة وتنظيم الطبقات.", GOLD),
        ("Merge Shapes", "دمج الأشكال", "Shape Format > Merge Shapes",
         "تنسيق الشكل > دمج الأشكال", "اتحاد، ضم، تجزئة، تقاطع، طرح — لبناء أقنعة وصور مخصصة.", CYAN),
        ("Animation Pane", "جزء الحركة", "Animations > Animation Pane",
         "حركات > جزء الحركة", "تحكم بالخط الزمني الدقيق، التأخير، المشغلات وخيارات الارتداد.", EMERALD),
        ("3D Model Views", "طرق عرض المجسمات", "3D Model Format > 3D Model Views",
         "تنسيق النموذج > طرق العرض", "زوايا كاميرا جاهزة دقيقة تمنع اهتزاز المجسم أثناء الانتقال.", VIOLET),
        ("Slide Master", "الشكل الرئيسي", "View > Slide Master (Shift+Normal)",
         "عرض > الشكل الرئيسي للشرائح", "تحكم مركزي بالشعار، الخطوط، الألوان ومواضع الصور.", ROSE),
        ("Crop & Remove Bg", "اقتصاص وإزالة الخلفية", "Picture Format > Crop / Remove Bg",
         "تنسيق الصورة > اقتصاص / إزالة الخلفية", "مقابض بيضاء للتكبير الداخلي، سوداء لتوسيع الإطار والبارالاكس.", CYAN),
    ]
    cw, ch = 3.88, 1.72
    for i, (en_n, ar_n, path_en, path_ar, res_ar, col) in enumerate(buttons):
        cx = 0.55 + (i % 3) * (cw + 0.295)
        cy = 2.34 + (i // 3) * (ch + 0.22)
        add_rect(slide, cx, cy, cw, ch, fill=CARD_BG, line=BORDER, radius=0.06)
        add_rect(slide, cx, cy + 0.16, 0.065, ch - 0.32, fill=col, line=None, shape_type=MSO_SHAPE.RECTANGLE)
        add_text_box(slide, cx + 0.18, cy + 0.12, cw - 0.30, 0.34, ar_n,
                     font_size=13.5, color=TEXT_WHITE, bold=True, rtl=True, align=PP_ALIGN.RIGHT)
        add_text_box(slide, cx + 0.18, cy + 0.44, cw - 0.30, 0.24, en_n,
                     font_size=10, color=col, bold=True, rtl=False, align=PP_ALIGN.RIGHT)
        add_text_box(slide, cx + 0.18, cy + 0.72, cw - 0.30, 0.26, path_en,
                     font_size=8.6, color=TEXT_MUTED, rtl=False, align=PP_ALIGN.LEFT, font_name=FONT_MONO)
        add_text_box(slide, cx + 0.18, cy + 0.98, cw - 0.30, 0.26, path_ar,
                     font_size=9.2, color=GOLD_SOFT, rtl=True, align=PP_ALIGN.RIGHT)
        add_text_box(slide, cx + 0.18, cy + 1.24, cw - 0.30, 0.40, res_ar,
                     font_size=9.2, color=TEXT_LIGHT, rtl=True, align=PP_ALIGN.RIGHT, line_spacing=1.12)

    add_rect(slide, 0.55, 6.18, 12.23, 0.62, fill=CARD_BG_ALT, line=GOLD, line_pt=0.9, radius=0.08)
    shortcuts = [
        ("Ctrl + D", "تكرار شريحة/عنصر"),
        ("Ctrl + G", "تجميع العناصر"),
        ("Ctrl+Shift+C/V", "نسخ ولصق التنسيق"),
        ("Alt+Shift+C", "ناسخ الحركة"),
        ("Shift + F5", "العرض من الحالية"),
    ]
    sx = 0.72
    for key, desc in shortcuts:
        add_badge(slide, sx, 6.32, 1.26, 0.32, key, bg=BG_DARK, border=GOLD, fg=GOLD_SOFT, font_size=8.6)
        add_text_box(slide, sx + 1.30, 6.32, 1.04, 0.32, desc, font_size=8.8, color=TEXT_LIGHT,
                     rtl=True, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.MIDDLE)
        sx += 2.40

    add_footer(slide, 3, "Full encyclopedia in docs/guides/COMPLETE_RIBBON_BUTTONS_AR_EN.md")


def build_slide_04_simple_3d(slide) -> None:
    add_header(slide, 4, "04  •  SIMPLE 3D MOTION GRAPHICS",
               "موشن جرافيكس ثلاثي الأبعاد: 5 حركات أصلية بدون بلندر",
               "All 5 Native 3D Model Animations (.glb/.fbx) + 2D-to-3D Bevel, Depth & Perspective Recipes", GOLD)

    anims_3d = [
        ("01", "Arrive", "وصول", "دخول", "دخول المجسم بانسيابية مع استدارة خفيفة.", "1.0–1.5 s | With Prev", EMERALD),
        ("02", "Turntable", "قرص دوار", "توكيد", "دوران مستمر مثل عرض استوديو احترافي.", "Continuous | Repeat", GOLD),
        ("03", "Swing", "أرجحة", "توكيد", "تمايل هادئ يجذب العين دون إزعاج.", "Subtle | 2.0–3.0 s", CYAN),
        ("04", "Jump & Turn", "قفز والتفاف", "توكيد", "قفزة حيوية مع لفة كاملة للمرح والتعلم.", "1.25–1.75 s | Click", VIOLET),
        ("05", "Leave", "مغادرة", "خروج", "خروج دوراني نظيف قبل الفكرة التالية.", "0.75–1.0 s | After", ROSE),
    ]
    cw = 2.28
    for i, (num, en_n, ar_n, cat, desc, timing, col) in enumerate(anims_3d):
        cx = 0.55 + i * (cw + 0.205)
        c = add_rect(slide, cx, 1.50, cw, 2.38, fill=CARD_BG, line=col, line_pt=1.0, radius=0.07)
        add_shadow(c, blur_pt=12, dist_pt=5, alpha_pct=42)
        cube = add_rect(slide, cx + 0.86, 1.72, 0.56, 0.52, fill=col, line=TEXT_WHITE, line_pt=0.6,
                        shape_type=MSO_SHAPE.CUBE, alpha_pct=88)
        add_3d_tilt(cube, rot_x_deg=15 + i * 5, rot_y_deg=-25 + i * 12, depth_pt=4, depth_hex="0B1220")
        add_badge(slide, cx + 0.14, 1.62, 0.52, 0.26, num, bg=BG_DARK, border=col, fg=col, font_size=8.5)
        add_text_box(slide, cx + 0.12, 2.34, cw - 0.24, 0.32, ar_n, font_size=14, color=TEXT_WHITE,
                     bold=True, rtl=True, align=PP_ALIGN.CENTER)
        add_text_box(slide, cx + 0.12, 2.64, cw - 0.24, 0.24, f"{en_n}  ({cat})", font_size=9.5, color=col,
                     bold=True, rtl=False, align=PP_ALIGN.CENTER)
        add_text_box(slide, cx + 0.14, 2.94, cw - 0.28, 0.52, desc, font_size=9.8, color=TEXT_LIGHT,
                     rtl=True, align=PP_ALIGN.CENTER, line_spacing=1.18)
        add_badge(slide, cx + 0.16, 3.50, cw - 0.32, 0.28, timing, bg=BG_DARK, border=BORDER, fg=TEXT_MUTED, font_size=8.2)

    add_rect(slide, 0.55, 4.18, 5.55, 2.55, fill=CARD_BG_ALT, line=BORDER, radius=0.07)
    add_text_box(slide, 0.80, 4.30, 5.05, 0.32, "2D → 3D Isometric Stack (Zero Blender)",
                 font_size=12, color=CYAN_SOFT, bold=True, rtl=False, align=PP_ALIGN.LEFT)

    layer_specs = [
        (4.65, 5.75, CYAN_DARK),
        (4.65, 5.32, CARD_GLASS),
        (4.65, 4.88, GOLD),
    ]
    for lx, ly, lcol in layer_specs:
        ly_shp = add_rect(slide, lx - 3.68, ly - 0.05, 2.85, 0.66, fill=lcol, line=TEXT_WHITE,
                          line_pt=0.7, radius=0.14, alpha_pct=90)
        add_3d_tilt(ly_shp, rot_x_deg=22, rot_y_deg=-18, depth_pt=8, depth_hex="070D18")
        add_shadow(ly_shp, blur_pt=14, dist_pt=8, alpha_pct=45)

    add_text_box(slide, 4.10, 4.86, 1.90, 0.35, "Top Bevel: Circle 6 pt", font_size=9.2, color=GOLD_SOFT, bold=True)
    add_text_box(slide, 4.10, 5.32, 1.90, 0.35, "Depth: 12–36 pt", font_size=9.2, color=CYAN_SOFT, bold=True)
    add_text_box(slide, 4.10, 5.78, 1.90, 0.35, "Shadow: 65% • 24 pt", font_size=9.2, color=TEXT_MUTED, bold=True)

    recipe = add_rect(slide, 6.38, 4.18, 6.40, 2.55, fill=CARD_BG, line=GOLD, line_pt=1.0, radius=0.07)
    add_shadow(recipe, blur_pt=14, dist_pt=5, alpha_pct=38)
    add_split_header_bar(slide, 6.62, 4.30, 5.92, "Zero-Blender 3D Recipe", "وصفة العمق وتدوير المجسمات",
                         en_color=TEXT_MUTED, ar_color=GOLD_SOFT, en_size=9.5, ar_size=13.0)
    steps = [
        ("1.  Format Shape > Effects > 3-D Format  •  Bevel Circle (6×4 pt), Depth 12–36 pt", False, TEXT_LIGHT),
        ("2.  Material: Plastic / Matte  •  Lighting: Three Point (30°–45°)", False, TEXT_LIGHT),
        ("3.  3-D Rotation: Isometric Top Up  (X=35°, Y=325°)", False, TEXT_LIGHT),
        ("4.  Turntable (Continuous)  +  Add Animation > Motion Path (Lines)", False, CYAN_SOFT),
        ("قاعدة ذهبية: لا تضغط من المعرض مباشرة — استخدم زر إضافة حركة دائماً.", True, GOLD_SOFT),
    ]
    tb = slide.shapes.add_textbox(Inches(6.62), Inches(4.78), Inches(5.92), Inches(1.80))
    tf = tb.text_frame
    tf.word_wrap = True
    for idx, (st, is_rtl, scol) in enumerate(steps):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        style_paragraph(p, st, font_size=10.2 if not is_rtl else 10.6, color=scol,
                        bold=(idx == 4), rtl=is_rtl,
                        align=PP_ALIGN.RIGHT if is_rtl else PP_ALIGN.LEFT,
                        font_name=FONT_AR if is_rtl else FONT_EN,
                        line_spacing=1.26, space_after=6)

    add_footer(slide, 4, "3D Asset Target: .glb (<5–15 MB)  •  Spacebar plays embedded Scenes")


def build_slide_05_camera_orbit(slide) -> None:
    add_header(slide, 5, "05  •  VISUAL RESULTS: 3D MORPH ORBIT",
               "شرح كيف النتائج: مدار الكاميرا ثلاثي الأبعاد",
               "Slide A (Establishing) → Morph 1.50 s (byObject) → Slide B (Detail Orbit + Spec Callout)", CYAN)

    add_rect(slide, 0.55, 1.56, 4.95, 3.25, fill=BG_DEEPER, line=CYAN, line_pt=1.3, radius=0.06)
    add_badge(slide, 0.72, 1.72, 2.25, 0.30, "SLIDE A  •  ESTABLISHING", bg=CYAN_DARK, border=CYAN, fg=CYAN_SOFT, font_size=8.8)
    model_a = add_rect(slide, 2.02, 2.38, 1.95, 1.65, fill=CYAN, line=TEXT_WHITE, line_pt=0.9,
                       shape_type=MSO_SHAPE.CUBE, name="!!orbit_cube_a")
    add_3d_tilt(model_a, rot_x_deg=12, rot_y_deg=0, depth_pt=10, depth_hex="0C4A6E")
    add_glow(model_a, rad_pt=14, alpha_pct=35, hex_color="38BDF8")
    add_text_box(slide, 0.75, 4.24, 4.55, 0.42, "Scale: 100%  |  Front-Iso (Y = 0°)  |  BG Zoom: 100%",
                 font_size=9.4, color=TEXT_MUTED, align=PP_ALIGN.CENTER, font_name=FONT_MONO)

    add_connector_arrow(slide, 5.72, 2.86, 1.88, 0.62, fill=GOLD)
    add_text_box(slide, 5.56, 2.38, 2.20, 0.42, "Morph  1.50 s", font_size=13.5, color=GOLD_SOFT,
                 bold=True, align=PP_ALIGN.CENTER)
    add_text_box(slide, 5.56, 3.58, 2.20, 0.46, "option=\"byObject\"\nName: !!model",
                 font_size=9.2, color=CYAN_SOFT, align=PP_ALIGN.CENTER, font_name=FONT_MONO)

    add_rect(slide, 7.83, 1.56, 4.95, 3.25, fill=BG_DEEPER, line=GOLD, line_pt=1.3, radius=0.06)
    add_badge(slide, 8.00, 1.72, 2.25, 0.30, "SLIDE B  •  DETAIL ORBIT", bg=GOLD_DARK, border=GOLD, fg=GOLD_SOFT, font_size=8.8)
    model_b = add_rect(slide, 8.38, 2.38, 1.72, 1.50, fill=GOLD, line=TEXT_WHITE, line_pt=0.9,
                       shape_type=MSO_SHAPE.CUBE, name="!!orbit_cube_b")
    add_3d_tilt(model_b, rot_x_deg=16, rot_y_deg=38, depth_pt=10, depth_hex="78350F")
    add_glow(model_b, rad_pt=16, alpha_pct=40, hex_color="F59E0B")
    add_rect(slide, 10.68, 2.42, 1.85, 1.48, fill=CARD_BG_ALT, line=GOLD, line_pt=0.9, radius=0.08)
    add_text_box(slide, 10.78, 2.54, 1.65, 0.34, "مواصفات", font_size=11.5, color=GOLD_SOFT, bold=True, rtl=True, align=PP_ALIGN.RIGHT)
    add_text_box(slide, 10.78, 2.94, 1.65, 0.80, "Y: +45°..75°\nScale: 140%\nBG: 112%",
                 font_size=9.2, color=CYAN_SOFT, rtl=False, align=PP_ALIGN.CENTER, font_name=FONT_MONO, line_spacing=1.24)
    add_text_box(slide, 8.03, 4.24, 4.55, 0.42, "Scale: 140%  |  Rotate Y: +75°  |  Bring to Front",
                 font_size=9.4, color=TEXT_MUTED, align=PP_ALIGN.CENTER, font_name=FONT_MONO)

    add_rect(slide, 0.55, 5.05, 5.95, 1.68, fill=CARD_BG, line=BORDER, radius=0.07)
    add_split_header_bar(slide, 0.80, 5.16, 5.45, "Exact Parameters", "المعلمات الدقيقة",
                         en_color=CYAN_SOFT, ar_color=TEXT_MUTED, en_size=11.2, ar_size=11.0)
    params = [
        "•  Duration: 1.00 s – 1.50 s   (smooth executive arc)",
        "•  Z-Order: Bring to Front on EVERY slide (no clipping)",
        "•  BG Dolly Feel: Scale background 108%–115% on Slide B",
        "•  Rule: Keep ONE active .glb model per Morph sequence",
    ]
    tb = slide.shapes.add_textbox(Inches(0.80), Inches(5.52), Inches(5.45), Inches(1.12))
    tf = tb.text_frame
    tf.word_wrap = True
    for i, line in enumerate(params):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        style_paragraph(p, line, font_size=9.8, color=TEXT_LIGHT, font_name=FONT_MONO, line_spacing=1.2, space_after=2.5)

    add_rect(slide, 6.80, 5.05, 5.98, 1.68, fill=CARD_BG_ALT, line=GOLD, line_pt=1.0, radius=0.07)
    add_split_header_bar(slide, 7.05, 5.16, 5.48, "Audience-Eye Result", "ماذا يرى الجمهور؟",
                         en_color=TEXT_MUTED, ar_color=GOLD_SOFT, en_size=9.8, ar_size=12.5)
    add_text_box(slide, 7.05, 5.56, 5.48, 1.04,
                 "تلتف الكاميرا بسلاسة حول المجسم ثلاثي الأبعاد مع تقريب الخلفية لتكشف تفاصيله الهندسية، بينما تنزلق بطاقة المواصفات من الهامش الأيمن في نفس اللحظة دون أي قطع مفاجئ — كإعلان منتج سينمائي.",
                 font_size=11.2, color=TEXT_WHITE, rtl=True, align=PP_ALIGN.RIGHT, line_spacing=1.30)

    add_footer(slide, 5, "Use a hidden buffer slide with Transition = None to reset 3D angles cleanly")


def build_slide_06_parallax_splitcrop(slide) -> None:
    add_header(slide, 6, "06  •  PARALLAX & SPLIT-CROP MOTION",
               "إظهار بارالاكس ثلاثي الطبقات وكشف العنوان بالقصّ المنقسم",
               "Z-Order Depth Illusion (Remove Background + Clouds) & Broadcast Split-Crop Title Reveal", GOLD)

    add_rect(slide, 0.55, 1.50, 5.95, 5.20, fill=CARD_BG, line=CYAN, line_pt=1.0, radius=0.07)
    add_split_header_bar(slide, 0.80, 1.64, 5.45, "1) Cutout Parallax + Clouds", "بارالاكس ثلاثي الطبقات",
                         en_color=TEXT_MUTED, ar_color=CYAN_SOFT, en_size=9.5, ar_size=13.0)
    add_text_box(slide, 0.80, 2.00, 5.45, 0.28, "Z-Order Stack (Back → Front)  •  1.0× / 1.6× / 2.2× Speed",
                 font_size=9.5, color=TEXT_MUTED, align=PP_ALIGN.LEFT)

    layers = [
        ("Layer 4  —  4 PNG Clouds", "Fastest  •  4 Diagonal Angles (35–75%)", VIOLET, 2.46, 0.90),
        ("Layer 3  —  Cutout Subject", "2.2× Fast  •  Scale 100% → 114%", GOLD, 3.24, 0.94),
        ("Layer 2  —  Hero Title Text", "1.6× Mid  •  Rises Behind Ridge", CYAN, 4.02, 0.92),
        ("Layer 1  —  Full Original Photo", "1.0× Slow  •  Scale 100% → 106%", EMERALD, 4.80, 0.98),
    ]
    for title_l, speed_en, col, ly, width_f in layers:
        bar = add_rect(slide, 0.85, ly, 5.35 * width_f, 0.62, fill=CARD_BG_ALT, line=col, line_pt=1.1, radius=0.08)
        add_shadow(bar, blur_pt=10, dist_pt=4, alpha_pct=38)
        add_rect(slide, 0.85, ly + 0.08, 0.09, 0.46, fill=col, line=None, shape_type=MSO_SHAPE.RECTANGLE)
        add_text_box(slide, 1.12, ly + 0.06, 4.80 * width_f, 0.28, title_l, font_size=10.5, color=TEXT_WHITE, bold=True)
        add_text_box(slide, 1.12, ly + 0.32, 4.80 * width_f, 0.24, speed_en, font_size=9.0, color=col, rtl=False, align=PP_ALIGN.LEFT)

    add_text_box(slide, 0.82, 5.64, 5.42, 0.86,
                 "السر: تحريك كل طبقة بنفس المسافة يقتل العمق! يجب أن تتحرك وتكبر الطبقة الأمامية أسرع من الخلفية.\nالمسار: تنسيق الصورة > إزالة الخلفية > انتقالات > تحويل تدريجي.",
                 font_size=10.0, color=TEXT_LIGHT, rtl=True, align=PP_ALIGN.RIGHT, line_spacing=1.30)

    add_rect(slide, 6.82, 1.50, 5.96, 5.20, fill=CARD_BG, line=GOLD, line_pt=1.0, radius=0.07)
    add_split_header_bar(slide, 7.08, 1.64, 5.44, "2) Split-Crop Reveal", "كشف العنوان بالقصّ المنقسم",
                         en_color=TEXT_MUTED, ar_color=GOLD_SOFT, en_size=9.5, ar_size=13.0)
    add_text_box(slide, 7.08, 2.00, 5.44, 0.28, "Slide 1 (0.00 s)  →  Auto-Advance After 0  →  Morph (1.00 s)",
                 font_size=9.5, color=TEXT_MUTED, align=PP_ALIGN.LEFT)

    add_rect(slide, 7.12, 2.48, 5.36, 1.12, fill=BG_DEEPER, line=BORDER, radius=0.06)
    add_badge(slide, 7.28, 2.60, 1.65, 0.26, "STATE 1  •  0.00 s", bg=CARD_BG_ALT, border=CYAN, fg=CYAN_SOFT, font_size=8.2)
    add_rect(slide, 7.75, 3.06, 4.10, 0.055, fill=GOLD, line=None, shape_type=MSO_SHAPE.RECTANGLE)
    add_text_box(slide, 7.28, 3.22, 5.04, 0.28, "Line Fly In (Bounce End, 1.00 s)  •  Title & Sub cropped hidden",
                 font_size=9.0, color=TEXT_MUTED, align=PP_ALIGN.CENTER)

    add_rect(slide, 9.60, 3.68, 0.40, 0.30, fill=GOLD, line=None, shape_type=MSO_SHAPE.DOWN_ARROW)

    add_rect(slide, 7.12, 4.06, 5.36, 1.48, fill=BG_DEEPER, line=GOLD, line_pt=1.0, radius=0.06)
    add_badge(slide, 7.28, 4.18, 1.85, 0.26, "STATE 2  •  MORPH 1.00 s", bg=GOLD_DARK, border=GOLD, fg=GOLD_SOFT, font_size=8.2)
    add_text_box(slide, 7.30, 4.44, 5.00, 0.38, "▲   TITLE UNFOLDS UP   ▲", font_size=15, color=TEXT_WHITE,
                 bold=True, align=PP_ALIGN.CENTER)
    add_rect(slide, 7.75, 4.86, 4.10, 0.055, fill=GOLD, line=None, shape_type=MSO_SHAPE.RECTANGLE)
    add_text_box(slide, 7.30, 4.98, 5.00, 0.36, "▼   SUBTITLE UNFOLDS DOWN   ▼", font_size=11.5, color=CYAN_SOFT,
                 bold=True, align=PP_ALIGN.CENTER)

    add_text_box(slide, 7.08, 5.68, 5.44, 0.86,
                 "خطوة حاسمة: باوربوينت لا يقتصّ مربع النص الحي! انسخ العنوان والصقه كصورة ثم طبّق الاقتصاص مع إخفاء النص الأصلي في جزء التحديد لتعديله لاحقاً.",
                 font_size=10.0, color=TEXT_LIGHT, rtl=True, align=PP_ALIGN.RIGHT, line_spacing=1.30)

    add_footer(slide, 6, "Tip: Uncheck 'On Mouse Click' and set 'After: 00:00.00' on Split-Crop intro slides")


def build_slide_07_morph_waterfall(slide) -> None:
    add_header(slide, 7, "07  •  TIMING & PHYSICS CHOREOGRAPHY",
               "قاعدة التطابق الذكي وتوقيت الشلال والارتداد",
               "Matching Different Shapes via !! Prefix, Bouncy Motion Paths & Audio Bookmark Seamless Loop Hack", CYAN)

    add_rect(slide, 0.55, 1.48, 12.23, 1.56, fill=CARD_BG, line=GOLD, line_pt=1.0, radius=0.07)
    add_badge(slide, 0.78, 1.66, 2.35, 0.30, "SELECTION PANE  •  !! RULE", bg=GOLD_DARK, border=GOLD, fg=GOLD_SOFT, font_size=8.8)
    c_src = add_rect(slide, 1.15, 2.08, 0.76, 0.76, fill=CYAN, line=TEXT_WHITE, line_pt=1.0, shape_type=MSO_SHAPE.OVAL)
    add_glow(c_src, rad_pt=10, alpha_pct=35, hex_color="38BDF8")
    add_text_box(slide, 2.02, 2.18, 1.80, 0.56, "Slide A\nName: !!badge", font_size=10, color=CYAN_SOFT, font_name=FONT_MONO, bold=True)
    add_connector_arrow(slide, 3.85, 2.28, 0.92, 0.36, fill=GOLD)
    add_text_box(slide, 3.70, 1.98, 1.22, 0.28, "0.80 s", font_size=9.5, color=GOLD_SOFT, bold=True, align=PP_ALIGN.CENTER)
    c_dst = add_rect(slide, 4.95, 2.14, 2.15, 0.64, fill=GOLD, line=TEXT_WHITE, line_pt=1.0, radius=0.45)
    add_glow(c_dst, rad_pt=10, alpha_pct=35, hex_color="F59E0B")
    add_text_box(slide, 5.10, 2.14, 1.85, 0.64, "!!badge", font_size=12, color=BG_DARK, bold=True, font_name=FONT_MONO,
                 align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    add_text_box(slide, 7.38, 1.68, 5.12, 1.18,
                 "قاعدة التطابق الذكي عبر جزء التحديد:\nأضف علامتي تعجب قبل نفس الاسم الفريد في كلتا الشريحتين لإجبار برنامج باوربوينت على تحويل شكلين مختلفين تماماً بسلاسة بدلاً من التلاشي الباهت.\nللعربية استخدم وضع الكائنات أو الكلمات وتجنب وضع الأحرف.",
                 font_size=10.2, color=TEXT_LIGHT, rtl=True, align=PP_ALIGN.RIGHT, line_spacing=1.24)

    add_rect(slide, 0.55, 3.28, 6.45, 3.45, fill=CARD_BG, line=BORDER, radius=0.07)
    add_split_header_bar(slide, 0.80, 3.42, 5.95, "Delay = i × 0.12 s / 0.20 s", "معادلة تأخير الشلال",
                         en_color=CYAN_SOFT, ar_color=TEXT_WHITE, en_size=10.0, ar_size=12.0)
    for ti, lbl in enumerate(["0.0s", "0.4s", "0.8s", "1.2s", "1.6s"]):
        tx = 2.05 + ti * 1.12
        add_text_box(slide, tx - 0.25, 3.82, 0.55, 0.24, lbl, font_size=8.8, color=TEXT_DIM, align=PP_ALIGN.CENTER, font_name=FONT_MONO)
        add_rect(slide, tx, 4.08, 0.012, 1.85, fill=BORDER_SOFT, line=None, shape_type=MSO_SHAPE.RECTANGLE)

    for bi, (lbl, dly, dur, col, meta) in enumerate([
        ("Card 1", 0.0, 0.90, CYAN, "Delay 0.00 s"),
        ("Card 2", 0.20, 0.90, GOLD, "Delay 0.20 s"),
        ("Card 3", 0.40, 0.90, EMERALD, "Delay 0.40 s"),
        ("Card 4", 0.60, 0.90, VIOLET, "Delay 0.60 s"),
    ]):
        by = 4.18 + bi * 0.46
        add_text_box(slide, 0.82, by, 1.10, 0.32, lbl, font_size=10, color=TEXT_LIGHT, bold=True, anchor=MSO_ANCHOR.MIDDLE)
        bx = 2.05 + dly * 2.80
        bw = dur * 2.80
        add_rect(slide, bx, by + 0.02, bw, 0.30, fill=col, line=None, radius=0.25, alpha_pct=90)
        add_text_box(slide, bx + 0.12, by + 0.02, bw - 0.24, 0.30, meta, font_size=8.5, color=BG_DARK,
                     bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

    add_badge(slide, 0.82, 6.12, 5.90, 0.38, "Bouncy Path: Reverse Path  •  Drag ONLY Red Dot  •  Bounce End 0.20–0.40 s",
              bg=CARD_BG_ALT, border=GOLD, fg=GOLD_SOFT, font_size=8.4)

    add_rect(slide, 7.28, 3.28, 5.50, 3.45, fill=CARD_BG_ALT, line=EMERALD, line_pt=1.0, radius=0.07)
    add_text_box(slide, 7.54, 3.42, 4.98, 0.34, "خدعة الإشارة الصوتية للتكرار المتزامن",
                 font_size=12.8, color=EMERALD, bold=True, rtl=True, align=PP_ALIGN.RIGHT)
    add_text_box(slide, 7.54, 3.74, 4.98, 0.24, "Audio Bookmark Seamless Looping Hack",
                 font_size=9.5, color=TEXT_MUTED, align=PP_ALIGN.RIGHT)

    loop_steps = [
        ("5.0 s Animation  +  2.0 s Pause  =  7.0 s Silent Audio", FONT_MONO, CYAN_SOFT),
        ("1.  Insert silent audio file (.wav / .mp3).", FONT_AR, TEXT_LIGHT),
        ("2.  Playback: Loop until Stopped + Hide During Show.", FONT_AR, TEXT_LIGHT),
        ("3.  Add Bookmark at 00:00.00 (Bookmark 1).", FONT_AR, TEXT_LIGHT),
        ("4.  Select all steps -> Trigger > On Bookmark 1.", FONT_AR, TEXT_LIGHT),
    ]
    tb = slide.shapes.add_textbox(Inches(7.54), Inches(4.12), Inches(4.98), Inches(2.15))
    tf = tb.text_frame
    tf.word_wrap = True
    for idx, (txt, fn, col) in enumerate(loop_steps):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        style_paragraph(p, txt, font_size=9.8 if idx == 0 else 10.6, color=col, bold=(idx == 0),
                        font_name=fn, align=PP_ALIGN.LEFT, line_spacing=1.28, space_after=8)

    add_badge(slide, 7.54, 6.12, 4.98, 0.38, "Fixes Repeat desync on multi-step sequences!",
              bg=BG_DARK, border=EMERALD, fg=EMERALD, font_size=9.0)

    add_footer(slide, 7, "Constraint: Smooth Start + Smooth End must not exceed total Duration")


def build_slide_08_glass_donut(slide) -> None:
    add_header(slide, 8, "08  •  MODERN UI & KPI DONUTS",
               "الزجاج الضبابي، النيومورفيك وعدادات الدونات الدوارة",
               "Glassmorphism Frosty Edge, Floating Neumorphic Cards & Formula-Driven 270° Spinning KPI Rings", GOLD)

    add_rect(slide, 0.55, 1.50, 12.23, 2.72, fill=CARD_BG, line=BORDER, radius=0.07)
    add_text_box(slide, 0.85, 1.62, 11.63, 0.32,
                 "Spin Angle = 360° × %   |   Emphasis > Spin  •  Duration 1.00 s  •  Smooth End 0.75 s",
                 font_size=11, color=GOLD_SOFT, bold=True, rtl=False, align=PP_ALIGN.CENTER)

    for dx, dy, pct, col, lbl, formula in [
        (2.75, 3.00, 75, GOLD, "75%", "270° = 360 × 0.75"),
        (6.66, 3.00, 85, CYAN, "85%", "306° = 360 × 0.85"),
        (10.58, 3.00, 50, EMERALD, "50%", "180° = 360 × 0.50"),
    ]:
        add_donut_arc(slide, dx, dy, 1.72, pct, col, track_color=SLATE_MID, thickness_ratio=0.17,
                      label_text=lbl, sublabel_ar="إنجاز")
        add_badge(slide, dx - 1.05, 3.92, 2.10, 0.28, formula, bg=BG_DARK, border=col, fg=col, font_size=8.6)

    add_rect(slide, 0.55, 4.48, 5.95, 2.26, fill=CARD_BG_ALT, line=BORDER, radius=0.07)
    g_orb1 = add_rect(slide, 0.72, 4.68, 1.55, 1.55, fill=CYAN, line=None, shape_type=MSO_SHAPE.OVAL, alpha_pct=70)
    add_glow(g_orb1, rad_pt=20, alpha_pct=45, hex_color="38BDF8")
    g_orb2 = add_rect(slide, 4.74, 5.02, 1.48, 1.48, fill=GOLD, line=None, shape_type=MSO_SHAPE.OVAL, alpha_pct=62)
    add_glow(g_orb2, rad_pt=18, alpha_pct=42, hex_color="F59E0B")
    glass = add_rect(slide, 1.25, 4.80, 4.55, 1.62, fill=BG_DARK, line=TEXT_WHITE, line_pt=1.25,
                     radius=0.10, alpha_pct=68, line_alpha_pct=48)
    add_shadow(glass, blur_pt=18, dist_pt=6, alpha_pct=42)
    add_split_header_bar(slide, 1.48, 4.94, 4.08, "Glassmorphism", "بطاقة زجاج ضبابي",
                         en_color=CYAN_SOFT, ar_color=TEXT_WHITE, en_size=9.5, ar_size=12.6)
    add_text_box(slide, 1.48, 5.32, 4.08, 0.56,
                 "Artistic Effects > Blur (100%) + Merge Shapes > Intersect\nInner White Shadow  •  1 pt White Border (20% transp.)",
                 font_size=9.1, color=TEXT_WHITE, rtl=False, align=PP_ALIGN.LEFT, line_spacing=1.22)
    add_text_box(slide, 1.48, 5.92, 4.08, 0.34,
                 "مثالية لعناوين البداية وفواصل الأقسام الحديثة.",
                 font_size=9.8, color=TEXT_LIGHT, rtl=True, align=PP_ALIGN.RIGHT, line_spacing=1.18)

    add_rect(slide, 6.82, 4.48, 5.96, 2.26, fill=CARD_BG, line=BORDER, radius=0.07)
    neu = add_rect(slide, 7.22, 4.82, 5.16, 1.58, fill=CARD_BG_ALT, line=CYAN, line_pt=0.9, radius=0.11)
    add_shadow(neu, blur_pt=20, dist_pt=8, alpha_pct=52, hex_color="020617", dir_deg=45)
    add_badge(slide, 7.46, 5.00, 1.92, 0.28, "AUTO-REVERSE: ON", bg=BG_DARK, border=EMERALD, fg=EMERALD, font_size=8.4)
    add_text_box(slide, 9.48, 4.96, 2.66, 0.34, "بطاقة نيومورفيك عائمة",
                 font_size=13, color=TEXT_WHITE, bold=True, rtl=True, align=PP_ALIGN.RIGHT)
    add_text_box(slide, 7.46, 5.34, 4.68, 0.54,
                 "Motion Path > Lines (Down)  •  2.00 s  •  Smooth Start/End 1.00 s\nRepeat: Until End of Slide  •  Delays: 0.2 / 0.4 / 0.8 s",
                 font_size=9.1, color=CYAN_SOFT, rtl=False, align=PP_ALIGN.LEFT, line_spacing=1.22)
    add_text_box(slide, 7.46, 5.92, 4.68, 0.34,
                 "نتيجة الجمهور: طفو ناعم متدرج يمنح الشريحة حياة مستمرة.",
                 font_size=9.8, color=TEXT_LIGHT, rtl=True, align=PP_ALIGN.RIGHT, line_spacing=1.18)

    add_footer(slide, 8, "Always leave Auto-reverse checked on floating loops to prevent abrupt snap-back")


def build_slide_09_interactive(slide) -> None:
    add_header(slide, 9, "09  •  INTERACTIVE & GAMIFICATION",
               "العروض التفاعلية: التنقل بالتكبير والقائمة الجانبية",
               "Collapsible Website-Style Sidebar Mockup, Prezi-Style Zoom Hubs & Quiz Feedback Architecture", EMERALD)

    add_rect(slide, 0.55, 1.50, 6.65, 5.22, fill=BG_DEEPER, line=EMERALD, line_pt=1.1, radius=0.07)
    add_rect(slide, 0.55, 1.50, 6.65, 0.42, fill=CARD_BG_ALT, line=None, shape_type=MSO_SHAPE.RECTANGLE)
    for di, dc in enumerate([ROSE, GOLD, EMERALD]):
        add_rect(slide, 0.78 + di * 0.24, 1.64, 0.13, 0.13, fill=dc, line=None, shape_type=MSO_SHAPE.OVAL)
    add_text_box(slide, 1.65, 1.54, 4.80, 0.34, "Interactive Deck  •  Sidebar Navigation Mockup",
                 font_size=9.5, color=TEXT_MUTED, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

    add_rect(slide, 0.72, 2.08, 1.92, 4.44, fill=CARD_BG, line=BORDER, radius=0.05)
    for ni, (ntxt, ncol, is_active) in enumerate([
        ("القائمة الرئيسية", GOLD, True),
        ("النظرة العامة", CYAN_SOFT, False),
        ("موشن مجسم", TEXT_LIGHT, False),
        ("التحول السلس", TEXT_LIGHT, False),
        ("ذكاء الأعمال", TEXT_LIGHT, False),
        ("الاختبار التفاعلي", EMERALD, False),
    ]):
        ny = 2.24 + ni * 0.66
        add_rect(slide, 0.84, ny, 1.68, 0.48,
                 fill=CARD_BG_ALT if is_active else BG_DARK,
                 line=GOLD if is_active else BORDER_SOFT, line_pt=0.8, radius=0.14)
        add_text_box(slide, 0.90, ny, 1.54, 0.48, ntxt, font_size=10, color=ncol,
                     bold=is_active, rtl=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

    for zi, (zen, zar, zcol) in enumerate([
        ("Section 1", "التصميم", CYAN),
        ("Section 2", "مجسمات", GOLD),
        ("Section 3", "التفاعل", EMERALD),
        ("Section 4", "التحليلات", VIOLET),
    ]):
        zx = 2.86 + (zi % 2) * 2.12
        zy = 2.24 + (zi // 2) * 1.48
        zt = add_rect(slide, zx, zy, 1.96, 1.30, fill=CARD_BG, line=zcol, line_pt=1.0, radius=0.07)
        add_shadow(zt, blur_pt=10, dist_pt=3, alpha_pct=38)
        add_badge(slide, zx + 0.14, zy + 0.14, 1.05, 0.25, zen, bg=BG_DARK, border=zcol, fg=zcol, font_size=8.2)
        add_text_box(slide, zx + 0.14, zy + 0.56, 1.68, 0.48, zar, font_size=15, color=TEXT_WHITE,
                     bold=True, rtl=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

    add_rect(slide, 2.86, 5.26, 4.08, 1.24, fill=CARD_BG_ALT, line=EMERALD, line_pt=0.9, radius=0.06)
    add_text_box(slide, 3.04, 5.38, 3.72, 0.30, "Trigger > On Click of [Menu Icon]",
                 font_size=9.5, color=EMERALD, bold=True, rtl=False, align=PP_ALIGN.LEFT)
    add_text_box(slide, 3.04, 5.72, 3.72, 0.68,
                 "تحريك القائمة يميناً ويساراً بالضغط على الأيقونة مع انتقال تدريجي لإغلاقها تلقائياً عند الانتقال لأي قسم.",
                 font_size=9.6, color=TEXT_LIGHT, rtl=True, align=PP_ALIGN.RIGHT, line_spacing=1.24)

    for ri, (en_t, ar_t, spec_en, body_ar, col) in enumerate([
        ("Infinite & Slide Zoom", "الزووم اللانهائي وزووم الشرائح",
         "Insert > Zoom > Summary Zoom  •  After: 00:01.00",
         "أوقف خيار النقر بالماوس في شريحة العبور لتحقيق الزووم التلقائي.", CYAN),
        ("Quiz Triggers & Safety Lock", "الاختبارات التفاعلية وقفل الأمان",
         "Emphasis > Fill Color  •  Hyperlink Background",
         "اربط الخلفية الكاملة بشريحة الاختيار لمنع الانتقال الخاطئ أثناء اللعب.", GOLD),
        ("Spinning Wheel & 3D Dice", "عجلة الحظ والنرد ثلاثي الأبعاد",
         "Pie Chart + Spin Trigger  •  6 Stacked Dice Models",
         "مخطط دائري متساوي القيم مع مشغّل دوران، أو ستة مجسمات نرد متطابقة.", VIOLET),
    ]):
        ry = 1.50 + ri * 1.80
        add_rect(slide, 7.50, ry, 5.28, 1.62, fill=CARD_BG, line=BORDER, radius=0.07)
        add_rect(slide, 7.50, ry + 0.16, 0.065, 1.30, fill=col, line=None, shape_type=MSO_SHAPE.RECTANGLE)
        add_split_header_bar(slide, 7.72, ry + 0.14, 4.86, en_t, ar_t, en_color=col, ar_color=TEXT_WHITE,
                             en_size=9.2, ar_size=12.6)
        add_text_box(slide, 7.72, ry + 0.56, 4.86, 0.30, spec_en, font_size=9.0, color=col,
                     rtl=False, align=PP_ALIGN.LEFT, font_name=FONT_MONO)
        add_text_box(slide, 7.72, ry + 0.92, 4.86, 0.58, body_ar, font_size=10.0, color=TEXT_LIGHT,
                     rtl=True, align=PP_ALIGN.RIGHT, line_spacing=1.22)

    add_footer(slide, 9, "Hyperlink backgrounds on branching slides to guarantee zero accidental skips")


def build_slide_10_ai_automation(slide) -> None:
    add_header(slide, 10, "10  •  AI & OOXML AUTOMATION",
               "خط أتمتة العروض بالذكاء الاصطناعي والبرمجة",
               "End-to-End Pipeline: Deep Research & SCQA → Gamma & Napkin AI → python-pptx OOXML → PNG QA", VIOLET)

    pipe = [
        ("01", "Research", "Deep Analysis\nClaude SCQA", CYAN),
        ("02", "Draft", "Gamma AI\nCopilot", VIOLET),
        ("03", "Visuals", "Napkin AI\nNano Banana", GOLD),
        ("04", "Code", "python-pptx\n+ OOXML Morph", EMERALD),
        ("05", "Verify", "COM PNG\nVisual QA", ROSE),
    ]
    pw = 2.18
    for i, (num, en_t, sub, col) in enumerate(pipe):
        px = 0.55 + i * (pw + 0.332)
        c = add_rect(slide, px, 1.54, pw, 1.44, fill=CARD_BG, line=col, line_pt=1.1, radius=0.07)
        add_shadow(c, blur_pt=10, dist_pt=4, alpha_pct=36)
        add_badge(slide, px + 0.14, 1.66, 0.52, 0.26, num, bg=BG_DARK, border=col, fg=col, font_size=8.5)
        add_text_box(slide, px + 0.70, 1.62, pw - 0.84, 0.34, en_t, font_size=13.5, color=TEXT_WHITE, bold=True, align=PP_ALIGN.RIGHT)
        add_text_box(slide, px + 0.14, 2.08, pw - 0.28, 0.72, sub, font_size=11, color=col, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.22, anchor=MSO_ANCHOR.MIDDLE)
        if i < len(pipe) - 1:
            add_connector_arrow(slide, px + pw + 0.05, 2.14, 0.24, 0.24, fill=col)

    add_rect(slide, 0.55, 3.26, 7.10, 3.46, fill=BG_DEEPER, line=CYAN, line_pt=1.0, radius=0.07)
    add_rect(slide, 0.55, 3.26, 7.10, 0.40, fill=CARD_BG_ALT, line=None, shape_type=MSO_SHAPE.RECTANGLE)
    for di, dc in enumerate([ROSE, GOLD, EMERALD]):
        add_rect(slide, 0.78 + di * 0.22, 3.40, 0.12, 0.12, fill=dc, line=None, shape_type=MSO_SHAPE.OVAL)
    add_text_box(slide, 1.55, 3.29, 5.80, 0.34, "inject_morph_ooxml.py  •  python-pptx 1.0.2",
                 font_size=9.5, color=CYAN_SOFT, font_name=FONT_MONO, anchor=MSO_ANCHOR.MIDDLE)

    code_txt = (
        '<mc:AlternateContent xmlns:mc=".../markup-compatibility/2006"\n'
        '    xmlns:p=".../presentationml/2006/main"\n'
        '    xmlns:p159=".../office/powerpoint/2015/09/main">\n'
        '  <mc:Choice Requires="p159">\n'
        '    <p:transition spd="med" p14:dur="900">\n'
        '      <p159:morph option="byObject"/>\n'
        '    </p:transition>\n'
        '  </mc:Choice>\n'
        '  <mc:Fallback><p:transition><p:fade/></p:transition></mc:Fallback>\n'
        '</mc:AlternateContent>'
    )
    add_text_box(slide, 0.80, 3.82, 6.60, 2.70, code_txt, font_size=10.5, color=GOLD_SOFT,
                 font_name=FONT_MONO, line_spacing=1.34)

    add_rect(slide, 7.92, 3.26, 4.86, 3.46, fill=CARD_BG, line=BORDER, line_pt=0.9, radius=0.07)
    add_rect(slide, 8.10, 3.26, 4.50, 0.055, fill=VIOLET, line=None, shape_type=MSO_SHAPE.RECTANGLE)
    add_badge(slide, 8.12, 3.44, 1.45, 0.28, "AUTOMATION", bg=CARD_BG_ALT, border=VIOLET, fg=VIOLET, font_size=8.4)
    add_text_box(slide, 8.12, 3.82, 4.46, 0.36, "لماذا هذا المسار هو الأسرع والأدق؟",
                 font_size=13.5, color=TEXT_WHITE, bold=True, rtl=True, align=PP_ALIGN.RIGHT)
    add_text_box(slide, 8.12, 4.24, 4.46, 2.28,
                 "•  بناء هيكل منطقي تنفيذي متماسك بدون حشو.\n"
                 "•  تحويل النصوص إلى مخططات قابلة للتعديل داخل الشرائح.\n"
                 "•  توليد رسوم أيزومترية عالية الدقة للمفاهيم المعقدة.\n"
                 "•  أتمتة كاملة مع انتقالات تدريجية حقيقية وخطوط عربية سليمة.\n"
                 "•  فحص بصري تلقائي عبر التصدير الفعلي لضمان خلو الشرائح من القص أو التداخل.",
                 font_size=10.4, color=TEXT_LIGHT, rtl=True, align=PP_ALIGN.RIGHT, line_spacing=1.32)

    add_footer(slide, 10, "Place <mc:AlternateContent> after <p:clrMapOvr> and before <p:timing> for zero repair errors")


def build_slide_11_powerbi_dax(slide) -> None:
    add_header(slide, 11, "11  •  POWER BI STAR SCHEMA & DAX",
               "معمارية مخطط النجمة وأنماط الحساب الأساسية",
               "Clean 1-to-Many Star Schema Modeling, Dedicated _Measures Table & Core DAX Time Intelligence", CYAN)

    add_rect(slide, 0.55, 1.50, 6.35, 5.20, fill=CARD_BG, line=CYAN, line_pt=1.0, radius=0.07)
    add_text_box(slide, 0.80, 1.64, 5.85, 0.34, "Star Schema  •  1 → *  (Single Direction)",
                 font_size=12, color=CYAN_SOFT, bold=True, align=PP_ALIGN.LEFT)

    # Clean exact orthogonal 1 -> * connectors ONLY for Dim_Date, Dim_Product, Dim_Customer
    # Dim_Date (right edge x=2.82, mid y=2.71) -> Fact_Sales (top-left x=3.15, top y=3.42)
    add_rect(slide, 2.82, 2.70, 0.35, 0.032, fill=CYAN, line=None, shape_type=MSO_SHAPE.RECTANGLE)
    add_rect(slide, 3.14, 2.70, 0.032, 0.72, fill=CYAN, line=None, shape_type=MSO_SHAPE.RECTANGLE)
    # Dim_Product (left edge x=4.62, mid y=2.71) -> Fact_Sales (top-right x=4.31, top y=3.42)
    add_rect(slide, 4.31, 2.70, 0.31, 0.032, fill=EMERALD, line=None, shape_type=MSO_SHAPE.RECTANGLE)
    add_rect(slide, 4.31, 2.70, 0.032, 0.72, fill=EMERALD, line=None, shape_type=MSO_SHAPE.RECTANGLE)
    # Dim_Customer (right edge x=2.82, mid y=5.41) -> Fact_Sales (bottom-left x=3.15, bottom y=4.57)
    add_rect(slide, 2.82, 5.40, 0.35, 0.032, fill=VIOLET, line=None, shape_type=MSO_SHAPE.RECTANGLE)
    add_rect(slide, 3.14, 4.57, 0.032, 0.86, fill=VIOLET, line=None, shape_type=MSO_SHAPE.RECTANGLE)

    # Cardinality labels (1 -> *)
    for lx, ly, ltxt, lcol in [
        (2.86, 2.42, "1", CYAN), (3.22, 3.12, "*", CYAN),
        (4.36, 2.42, "1", EMERALD), (4.06, 3.12, "*", EMERALD),
        (2.86, 5.46, "1", VIOLET), (3.22, 4.62, "*", VIOLET),
    ]:
        add_text_box(slide, lx, ly, 0.24, 0.24, ltxt, font_size=9.5, color=lcol, bold=True, align=PP_ALIGN.CENTER)

    fact = add_rect(slide, 2.68, 3.42, 2.10, 1.15, fill=GOLD_DARK, line=GOLD, line_pt=1.5, radius=0.08)
    add_shadow(fact, blur_pt=14, dist_pt=4, alpha_pct=45)
    add_text_box(slide, 2.76, 3.52, 1.94, 0.34, "Fact_Sales", font_size=13, color=GOLD_SOFT, bold=True, align=PP_ALIGN.CENTER)
    add_text_box(slide, 2.76, 3.88, 1.94, 0.60, "OrderID • DateKey\nProductKey • SalesAmt",
                 font_size=9.2, color=TEXT_WHITE, align=PP_ALIGN.CENTER, font_name=FONT_MONO)

    for dx, dy, dn, df, dcol, dashed in [
        (0.80, 2.25, "Dim_Date", "Date • Year • Month", CYAN, False),
        (4.62, 2.25, "Dim_Product", "SKU • Category", EMERALD, False),
        (0.80, 4.95, "Dim_Customer", "Segment • Region", VIOLET, False),
        (4.62, 4.95, "_Measures  (No Join)", "Standalone DAX Folder", ROSE, True),
    ]:
        dshp = add_rect(slide, dx, dy, 2.02, 0.92, fill=CARD_BG_ALT, line=dcol, line_pt=1.1, radius=0.08)
        if dashed:
            ln = dshp._element.spPr.find(f"{{{A_NS}}}ln")
            if ln is not None:
                pd = etree.SubElement(ln, f"{{{A_NS}}}prstDash")
                pd.set("val", "dash")
        add_text_box(slide, dx + 0.08, dy + 0.12, 1.86, 0.32, dn, font_size=10.8 if dashed else 11.5,
                     color=dcol, bold=True, align=PP_ALIGN.CENTER)
        add_text_box(slide, dx + 0.08, dy + 0.46, 1.86, 0.34, df, font_size=8.6 if dashed else 8.9,
                     color=TEXT_LIGHT, align=PP_ALIGN.CENTER, font_name=FONT_MONO)

    add_badge(slide, 0.80, 6.12, 5.85, 0.36, "Avoid: Flat Wide Tables  •  Fact-to-Fact Joins  •  Bi-Directional Filters",
              bg=BG_DARK, border=ROSE, fg=ROSE, font_size=8.8)

    add_rect(slide, 7.18, 1.50, 5.60, 5.20, fill=BG_DEEPER, line=GOLD, line_pt=1.0, radius=0.07)
    add_split_header_bar(slide, 7.45, 1.66, 5.06, "Production DAX Patterns", "أنماط الحساب الأساسية",
                         en_color=CYAN_SOFT, ar_color=GOLD_SOFT, en_size=10.0, ar_size=12.6)
    for di, (lbl, code, col) in enumerate([
        ("Total Revenue (SUMX Iterator)", "Total Sales = SUMX( Fact_Sales, [Qty] * [Price] )", CYAN),
        ("Context Filter (CALCULATE)", "High Margin = CALCULATE( [Total Sales], Dim_Product[Margin] > 0.3 )", GOLD),
        ("YoY Time Intelligence", "Sales YoY % = VAR py = CALCULATE([Total Sales],\n    SAMEPERIODLASTYEAR(Dim_Date[Date]))\n  RETURN DIVIDE([Total Sales] - py, py)", EMERALD),
        ("KPI Tiering (SWITCH TRUE)", "Status = SWITCH( TRUE(),\n    [Sales YoY %] >= 0.15, \"Grow\",\n    [Sales YoY %] >= 0, \"Hold\", \"Risk\" )", VIOLET),
    ]):
        by = 2.12 + di * 1.12
        add_rect(slide, 7.42, by, 5.12, 0.98, fill=CARD_BG, line=BORDER, radius=0.06)
        add_rect(slide, 7.42, by + 0.14, 0.06, 0.70, fill=col, line=None, shape_type=MSO_SHAPE.RECTANGLE)
        add_text_box(slide, 7.62, by + 0.06, 4.76, 0.24, lbl, font_size=9.2, color=col, bold=True)
        add_text_box(slide, 7.62, by + 0.30, 4.76, 0.62, code, font_size=8.8, color=TEXT_WHITE,
                     font_name=FONT_MONO, line_spacing=1.18)

    add_footer(slide, 11, "Disable Auto Date/Time in large models and set numeric IDs to 'Don't summarize'")


def build_slide_12_powerbi_ux(slide) -> None:
    add_header(slide, 12, "12  •  POWER BI MODERN UX & AI VISUALS",
               "واجهة ذكاء الأعمال الحديثة: الإشارات والذكاء البصري",
               "App-Like Slicer Drawers, Field Parameters, Liquid Glass Backgrounds & Key Influencers / Decomposition Tree", GOLD)

    add_rect(slide, 0.55, 1.50, 12.23, 5.22, fill=BG_DEEPER, line=BORDER, line_pt=1.2, radius=0.07)
    add_rect(slide, 0.75, 1.70, 11.83, 0.54, fill=CARD_BG_ALT, line=BORDER, radius=0.08)
    add_badge(slide, 0.92, 1.82, 1.68, 0.30, "Filters  [Bookmark]", bg=GOLD_DARK, border=GOLD, fg=GOLD_SOFT, font_size=8.4)
    add_badge(slide, 2.74, 1.82, 1.55, 0.30, "Revenue  |  Profit", bg=CYAN_DARK, border=CYAN, fg=CYAN_SOFT, font_size=8.4)
    add_text_box(slide, 7.50, 1.74, 4.86, 0.44, "لوحة الأداء التنفيذية — نموذج تصميم حديث", font_size=13, color=TEXT_WHITE,
                 bold=True, rtl=True, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)

    for ki, (kl, kv, kd, kc) in enumerate([
        ("الإيرادات", "$4.82M", "+18.4%", EMERALD),
        ("هامش الربح", "34.2%", "+2.1 pt", CYAN),
        ("العملاء الجدد", "1,290", "+12.8%", GOLD),
        ("معدل الاحتفاظ", "91.5%", "Target ✓", VIOLET),
    ]):
        kx = 0.75 + ki * 2.99
        add_rect(slide, kx, 2.40, 2.82, 1.06, fill=CARD_BG, line=kc, line_pt=0.9, radius=0.08)
        add_text_box(slide, kx + 0.16, 2.48, 2.50, 0.28, kl, font_size=10, color=TEXT_MUTED, rtl=True, align=PP_ALIGN.RIGHT)
        add_text_box(slide, kx + 0.16, 2.76, 1.65, 0.46, kv, font_size=21, color=TEXT_WHITE, bold=True)
        add_badge(slide, kx + 1.82, 2.84, 0.86, 0.30, kd, bg=BG_DARK, border=kc, fg=kc, font_size=8.2)

    add_rect(slide, 0.75, 3.64, 3.25, 2.86, fill=CARD_BG, line=GOLD, line_pt=0.9, radius=0.07)
    add_split_header_bar(slide, 0.95, 3.74, 2.85, "Bookmarks", "لوحة الفلاتر", en_color=TEXT_MUTED, ar_color=GOLD_SOFT, en_size=8.8, ar_size=11.5)
    for fi, ftxt in enumerate(["Year:  2024 – 2026", "Region:  MENA / EU", "Channel:  Direct + Partner", "Field Param:  Metric Switch"]):
        add_rect(slide, 0.95, 4.18 + fi * 0.48, 2.85, 0.36, fill=CARD_BG_ALT, line=BORDER, radius=0.14)
        add_text_box(slide, 1.08, 4.18 + fi * 0.48, 2.60, 0.36, ftxt, font_size=9.2, color=TEXT_LIGHT, anchor=MSO_ANCHOR.MIDDLE)
    add_text_box(slide, 0.95, 6.12, 2.85, 0.28, "Selection Pane + Eye Toggle", font_size=8.6, color=TEXT_MUTED, align=PP_ALIGN.CENTER)

    add_rect(slide, 4.22, 3.64, 4.30, 2.86, fill=CARD_BG, line=CYAN, line_pt=0.9, radius=0.07)
    add_split_header_bar(slide, 4.42, 3.74, 3.90, "Decomposition Tree", "شجرة التفكيك", en_color=TEXT_MUTED, ar_color=CYAN_SOFT, en_size=8.8, ar_size=11.5)
    add_rect(slide, 4.48, 4.86, 1.15, 0.46, fill=CYAN, line=None, radius=0.12)
    add_text_box(slide, 4.48, 4.86, 1.15, 0.46, "Sales\n100%", font_size=8.5, color=BG_DARK, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    for bl, bw, by, bc in [("Enterprise", 1.85, 4.24, EMERALD), ("SMB", 1.32, 4.86, GOLD), ("Retail", 0.88, 5.48, VIOLET)]:
        add_rect(slide, 5.65, by + 0.21, 0.34, 0.03, fill=BORDER, line=None, shape_type=MSO_SHAPE.RECTANGLE)
        add_rect(slide, 6.00, by, bw, 0.44, fill=bc, line=None, radius=0.14)
        add_text_box(slide, 6.10, by, bw - 0.16, 0.44, bl, font_size=9.2, color=BG_DARK, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    add_text_box(slide, 4.42, 6.12, 3.90, 0.28, "AI Split: High Value  •  Low Value", font_size=8.6, color=TEXT_MUTED, align=PP_ALIGN.CENTER)

    add_rect(slide, 8.74, 3.64, 3.84, 2.86, fill=CARD_BG, line=VIOLET, line_pt=0.9, radius=0.07)
    add_split_header_bar(slide, 8.94, 3.74, 3.44, "Key Influencers", "المؤثرات الرئيسية", en_color=TEXT_MUTED, ar_color=VIOLET, en_size=8.8, ar_size=11.5)
    for ii, (mult, txt, col) in enumerate([
        ("2.8×", "Discount < 10% lifts margin", EMERALD),
        ("2.1×", "Direct rep closes faster", CYAN),
        ("1.7×", "Q4 promo drives volume", GOLD),
    ]):
        iy = 4.22 + ii * 0.62
        add_rect(slide, 8.94, iy, 3.44, 0.50, fill=CARD_BG_ALT, line=col, line_pt=0.8, radius=0.14)
        add_badge(slide, 9.06, iy + 0.11, 0.66, 0.28, mult, bg=BG_DARK, border=col, fg=col, font_size=8.8)
        add_text_box(slide, 9.80, iy + 0.06, 2.48, 0.38, txt, font_size=9.2, color=TEXT_LIGHT, anchor=MSO_ANCHOR.MIDDLE)
    add_text_box(slide, 8.94, 6.12, 3.44, 0.28, "Build backgrounds in PPT / Figma + TMDL", font_size=8.6, color=TEXT_MUTED, align=PP_ALIGN.CENTER)

    add_footer(slide, 12, "Declutter visuals: 1 KPI focus per card, soft gridlines, consistent 2-color accent rule")


def build_slide_13_reports_workshops(slide) -> None:
    add_header(slide, 13, "13  •  EXECUTIVE REPORTS & WORKSHOPS",
               "كتابة التقارير التنفيذية وإدارة ورش العمل السريعة",
               "Structured 7-Step & 5C Audit Frameworks, 3-Step Data Storytelling & 15-Minute Micro-Workshop Split", ROSE)

    add_rect(slide, 0.55, 1.48, 12.23, 1.56, fill=CARD_BG, line=BORDER, radius=0.07)
    add_split_header_bar(slide, 0.80, 1.60, 11.73, "7-Step Report Framework", "منهجية التقرير التنفيذي الاحترافي",
                         en_color=CYAN_SOFT, ar_color=GOLD_SOFT, en_size=10.2, ar_size=12.4)
    for si, (sn, sar, sen) in enumerate([
        ("1", "الهدف", "Objective"),
        ("2", "الجمهور", "Audience"),
        ("3", "البيانات", "Data"),
        ("4", "الهيكل", "Structure"),
        ("5", "الصياغة", "Draft"),
        ("6", "البصريات", "Visuals"),
        ("7", "المراجعة", "Polish"),
    ]):
        sx = 0.82 + si * 1.72
        sc = GOLD if si in (0, 3, 6) else CYAN
        add_rect(slide, sx, 2.02, 1.46, 0.82, fill=CARD_BG_ALT, line=sc, line_pt=1.0, radius=0.10)
        add_text_box(slide, sx + 0.06, 2.07, 1.34, 0.24, sn, font_size=9.5, color=sc, bold=True, align=PP_ALIGN.CENTER)
        add_text_box(slide, sx + 0.06, 2.28, 1.34, 0.28, sar, font_size=11.5, color=TEXT_WHITE, bold=True, rtl=True, align=PP_ALIGN.CENTER)
        add_text_box(slide, sx + 0.06, 2.54, 1.34, 0.22, sen, font_size=8.4, color=TEXT_MUTED, align=PP_ALIGN.CENTER)
        if si < 6:
            add_connector_arrow(slide, sx + 1.49, 2.34, 0.20, 0.18, fill=sc)

    add_rect(slide, 0.55, 3.26, 6.45, 1.92, fill=CARD_BG, line=CYAN, line_pt=1.0, radius=0.07)
    add_split_header_bar(slide, 0.80, 3.38, 5.95, "5C Audit Framework", "إطار تقارير التدقيق والمراجعة",
                         en_color=TEXT_MUTED, ar_color=CYAN_SOFT, en_size=9.6, ar_size=12.0)
    for ci, (cen, car, cc) in enumerate([
        ("Criteria", "المعيار", CYAN),
        ("Condition", "الحالة", GOLD),
        ("Cause", "السبب", ROSE),
        ("Consequence", "الأثر", VIOLET),
        ("Corrective", "التصحيح", EMERALD),
    ]):
        cx = 0.78 + ci * 1.22
        add_rect(slide, cx, 3.84, 1.12, 1.12, fill=CARD_BG_ALT, line=cc, line_pt=1.0, radius=0.10)
        add_text_box(slide, cx + 0.04, 3.96, 1.04, 0.34, car, font_size=12, color=TEXT_WHITE, bold=True, rtl=True, align=PP_ALIGN.CENTER)
        add_text_box(slide, cx + 0.04, 4.34, 1.04, 0.26, cen, font_size=8.5, color=cc, bold=True, align=PP_ALIGN.CENTER)
        add_badge(slide, cx + 0.36, 4.64, 0.40, 0.22, "C", bg=BG_DARK, border=cc, fg=cc, font_size=7.8)

    add_rect(slide, 7.28, 3.26, 5.50, 1.92, fill=CARD_BG, line=GOLD, line_pt=1.0, radius=0.07)
    add_split_header_bar(slide, 7.52, 3.38, 5.00, "3-Step Storytelling", "سرد البيانات التنفيذي",
                         en_color=TEXT_MUTED, ar_color=GOLD_SOFT, en_size=9.6, ar_size=12.0)
    for si, (en_lbl, ar_lbl, ar_txt) in enumerate([
        ("1. Context", "السياق:", "ما الذي يحدث الآن؟ ولماذا يهم القرار؟"),
        ("2. Insight", "الرؤية:", "السبب الجذري مدعوماً بمخطط واحد نظيف."),
        ("3. Action", "القرار:", "توصية واضحة بمسؤول وتاريخ ومؤشر نجاح."),
    ]):
        sy = 3.84 + si * 0.42
        add_text_box(slide, 7.52, sy, 1.00, 0.32, en_lbl, font_size=9.5, color=CYAN_SOFT, bold=True, rtl=False, align=PP_ALIGN.LEFT)
        add_text_box(slide, 8.54, sy, 0.78, 0.32, ar_lbl, font_size=10, color=GOLD_SOFT, bold=True, rtl=True, align=PP_ALIGN.RIGHT)
        add_text_box(slide, 9.38, sy, 3.14, 0.32, ar_txt, font_size=9.6, color=TEXT_LIGHT, rtl=True, align=PP_ALIGN.RIGHT)

    add_rect(slide, 0.55, 5.40, 12.23, 1.32, fill=CARD_BG_ALT, line=EMERALD, line_pt=1.0, radius=0.07)
    add_text_box(slide, 0.80, 5.52, 11.73, 0.30,
                 "15-Minute Micro-Workshop  •  OKR Alignment  •  Excel Pivot & 1-Page Print",
                 font_size=11.5, color=EMERALD, bold=True, rtl=False, align=PP_ALIGN.CENTER)

    mx = 0.80
    for slbl, sw, scol in [
        ("3 min  •  Hook", 2.34, ROSE),
        ("6 min  •  Live Build / Exercise", 4.68, CYAN),
        ("4 min  •  Share & Feedback", 3.12, GOLD),
        ("2 min  •  Action", 1.59, EMERALD),
    ]:
        add_rect(slide, mx, 5.96, sw - 0.06, 0.52, fill=scol, line=None, radius=0.14)
        add_text_box(slide, mx + 0.06, 5.96, sw - 0.18, 0.52, slbl, font_size=10, color=BG_DARK,
                     bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        mx += sw

    add_footer(slide, 13, "Includes Excel Pivot Dashboards, Slicers, MegaStat & 100% Stacked Activity Trackers")


def build_slide_14_quickstart(slide) -> None:
    add_header(slide, 14, "14  •  QUICK-START & 24-SKILL MAP",
               "ابدأ خلال ثوانٍ — تثبيت جميع المهارات الأربع والعشرين",
               "Install All 24 Bilingual AI Agent Skills into Antigravity, Claude Code or Codex in One Command", GOLD)

    add_rect(slide, 0.55, 1.48, 12.23, 2.08, fill=BG_DEEPER, line=GOLD, line_pt=1.2, radius=0.07)
    add_rect(slide, 0.55, 1.48, 12.23, 0.36, fill=CARD_BG_ALT, line=None, shape_type=MSO_SHAPE.RECTANGLE)
    for di, dc in enumerate([ROSE, GOLD, EMERALD]):
        add_rect(slide, 0.78 + di * 0.22, 1.60, 0.12, 0.12, fill=dc, line=None, shape_type=MSO_SHAPE.OVAL)
    add_text_box(slide, 1.55, 1.49, 10.95, 0.34, "Quick Install  •  PowerShell & Bash  (Installs All 24 Skills Dynamically)",
                 font_size=9.5, color=GOLD_SOFT, font_name=FONT_MONO, anchor=MSO_ANCHOR.MIDDLE)

    cmds = (
        "# Clone the open-source bilingual 24-skill hub\n"
        "git clone https://github.com/hossam2003gad-lgtm/power-skills-hub.git\n\n"
        "# Windows (PowerShell) — installs all 24 skills into ~/.gemini/config/skills/\n"
        ".\\scripts\\install-skills.ps1   # add -DryRun to preview, -Force to overwrite\n\n"
        "# macOS / Linux (Bash)\n"
        "./scripts/install-skills.sh --target ~/.gemini/config/skills"
    )
    add_text_box(slide, 0.82, 1.94, 11.70, 1.52, cmds, font_size=9.5, color=CYAN_SOFT,
                 font_name=FONT_MONO, line_spacing=1.10)

    quick = [
        ("Domain 1  —  Design & UI (6 Skills)", "Ribbon • Master • SCQA • Glass • Charts", CYAN),
        ("Domain 2  —  3D & Morph (5 Skills)", "5× 3D • !! Morph • Parallax • Showcase", GOLD),
        ("Domain 3  —  Interactive & Games (3 Skills)", "Zoom • Sidebar • Quizzes • Wheel", EMERALD),
        ("Domain 4  —  AI & Automation (2 Skills)", "Gamma • python-pptx • OOXML • VBA", VIOLET),
        ("Domain 5  —  Power BI & DAX (4 Skills)", "ETL • Star Schema • DAX • AI Visuals", CYAN),
        ("Domain 6  —  Reports & Excel (4 Skills)", "7-Step • 5C • Workshops • Pivot", ROSE),
    ]
    for qi, (dom, tag, col) in enumerate(quick):
        qx = 0.55 + (qi % 2) * 6.24
        qy = 3.74 + (qi // 2) * 0.64
        add_rect(slide, qx, qy, 5.98, 0.54, fill=CARD_BG, line=BORDER, radius=0.10)
        add_rect(slide, qx, qy + 0.08, 0.07, 0.38, fill=col, line=None, shape_type=MSO_SHAPE.RECTANGLE)
        add_text_box(slide, qx + 0.20, qy, 3.20, 0.54, dom, font_size=9.6, color=TEXT_WHITE,
                     bold=True, anchor=MSO_ANCHOR.MIDDLE)
        add_badge(slide, qx + 3.44, qy + 0.12, 2.40, 0.30, tag, bg=BG_DARK, border=col, fg=col, font_size=7.9)

    cta = add_rect(slide, 0.55, 5.82, 12.23, 0.90, fill=CARD_BG_ALT, line=GOLD, line_pt=1.2, radius=0.08)
    add_shadow(cta, blur_pt=16, dist_pt=4, alpha_pct=42)
    add_text_box(slide, 0.85, 5.90, 7.60, 0.74,
                 "جاهز لتحويل كل عرض وتقرير إلى تجربة تنفيذية احترافية!",
                 font_size=19, color=TEXT_WHITE, bold=True, rtl=True, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)
    add_badge(slide, 8.70, 6.03, 3.80, 0.46, "MIT License  •  docs/guides/  •  templates/",
              bg=GOLD, border=GOLD_SOFT, fg=BG_DARK, font_size=9.8, bold=True)

    add_footer(slide, 14, "Thank you  •  github.com/hossam2003gad-lgtm/power-skills-hub")


# ---------------------------------------------------------------------------
# Main Builder
# ---------------------------------------------------------------------------
def build_deck(output_path: Path) -> Path:
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H
    blank_layout = prs.slide_layouts[6]

    builders = [
        (build_slide_01_hero, 800),
        (build_slide_02_overview, 900),
        (build_slide_03_ribbon, 850),
        (build_slide_04_simple_3d, 1100),
        (build_slide_05_camera_orbit, 1400),
        (build_slide_06_parallax_splitcrop, 1200),
        (build_slide_07_morph_waterfall, 950),
        (build_slide_08_glass_donut, 1000),
        (build_slide_09_interactive, 900),
        (build_slide_10_ai_automation, 950),
        (build_slide_11_powerbi_dax, 900),
        (build_slide_12_powerbi_ux, 950),
        (build_slide_13_reports_workshops, 900),
        (build_slide_14_quickstart, 1000),
    ]

    for idx, (fn, dur_ms) in enumerate(builders, start=1):
        slide = prs.slides.add_slide(blank_layout)
        fn(slide)
        if idx >= 2:
            inject_morph_transition(slide, option="byObject", duration_ms=dur_ms)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(output_path))
    return output_path


def main() -> None:
    default_out = Path(__file__).resolve().parents[3] / "templates" / "Power_Skills_3D_Motion_Showcase.pptx"
    parser = argparse.ArgumentParser(description="Build the 14-slide 3D Motion Showcase PPTX deck.")
    parser.add_argument("--output", type=Path, default=default_out, help="Target output PPTX path.")
    args = parser.parse_args()
    out = build_deck(args.output.resolve())
    print(f"Generated {TOTAL_SLIDES}-slide showcase deck: {out} ({out.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
