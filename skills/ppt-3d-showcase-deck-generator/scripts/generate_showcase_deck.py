#!/usr/bin/env python3
"""
Generate the 22-slide 16:9 human-crafted animated PowerPoint showcase deck:
    templates/PowerPoint_3D_Motion_Showcase.pptx

8 Live Multi-Slide Morph & 3D Motion Demos (100% pure English, LTR Segoe UI):
  1. Slides  1- 3: Liquid-Wave Vertical Navigation Sidebar (Magenta -> Gold -> Teal)
  2. Slides  4- 6: Accordion Sliding Folder Tabs (5 full-height colored panels)
  3. Slides  7- 9: Interlocking Expandable Sliding Drawer Cards (Z-order masking)
  4. Slides 10-12: 3D Perspective Orbiting Circular Agenda (5-node ellipse track)
  5. Slides 13-14: Neumorphic Soft-UI Elevated <-> Inset Motion (dual shadows)
  6. Slides 15-17: Hanging Pendulum Cards with Reflections (top rail & strings)
  7. Slides 18-19: Segmented Speedometer Ratio Gauges (counterweight needles)
  8. Slides 20-22: 3D Glass Liquid Tubes & 3D Editorial Flipping Cards

Features:
- Schema-valid OOXML <mc:AlternateContent><p159:morph option="byObject"/>
  transitions (duration 850ms-1000ms, advTm=1400ms for smooth auto-playback).
- Exact matching `!!`-prefixed shape names across consecutive slides so PowerPoint
  physically glides, slides, orbits, fills, rotates, and returns every object.
- True custom Bezier <a:custGeom> liquid wave bulge, exact <a:prstGeom prst="blockArc">
  gauge wedges normalized to [0, 21600000), dual opposite Neumorphic shadows,
  translucent glass cylinders, and OOXML <a:scene3d> 3D card perspective tilt.
- Zero Arabic characters, zero personal filesystem paths, zero generic dark-navy boxes.

Usage:
    python generate_showcase_deck.py
    python generate_showcase_deck.py --output path/to/output.pptx
"""

from __future__ import annotations

import argparse
import math
from pathlib import Path
from lxml import etree

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Emu, Inches, Pt

# ---------------------------------------------------------------------------
# OOXML Namespaces & Canvas Constants
# ---------------------------------------------------------------------------
A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
P_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"
MC_NS = "http://schemas.openxmlformats.org/markup-compatibility/2006"
P14_NS = "http://schemas.microsoft.com/office/powerpoint/2010/main"
P159_NS = "http://schemas.microsoft.com/office/powerpoint/2015/09/main"

FONT_UI = "Segoe UI"
FONT_SEMI = "Segoe UI Semibold"
FONT_MONO = "Consolas"

SLIDE_W_IN = 13.333
SLIDE_H_IN = 7.5
SLIDE_W = Inches(SLIDE_W_IN)
SLIDE_H = Inches(SLIDE_H_IN)
EMU_PER_IN = 914400
EMU_PER_PT = 12700

WHITE = RGBColor(0xFF, 0xFF, 0xFF)
BLACK = RGBColor(0x11, 0x11, 0x11)
SLATE_900 = RGBColor(0x0F, 0x17, 0x2A)
SLATE_800 = RGBColor(0x1E, 0x29, 0x3B)
SLATE_600 = RGBColor(0x47, 0x55, 0x69)
SLATE_500 = RGBColor(0x64, 0x74, 0x8B)
SLATE_400 = RGBColor(0x94, 0xA3, 0xB8)
SLATE_300 = RGBColor(0xCB, 0xD5, 0xE1)
SLATE_200 = RGBColor(0xE2, 0xE8, 0xF0)

# Global shape id counter for custom XML shapes
_CUSTOM_ID = 5000


def _next_id() -> str:
    global _CUSTOM_ID
    _CUSTOM_ID += 1
    return str(_CUSTOM_ID)


def _pos_angle(deg: float) -> str:
    """Normalize any degree value to OOXML ST_PositiveFixedAngle [0, 21600000)."""
    return str(int(round((deg % 360.0) * 60000.0)) % 21600000)


# ---------------------------------------------------------------------------
# Transition Helpers (Morph + Cut/Fade Boundaries)
# ---------------------------------------------------------------------------
def _clear_transitions(slide) -> None:
    sld = slide._element
    for child in list(sld):
        if child.tag == f"{{{P_NS}}}transition":
            sld.remove(child)
        elif child.tag == f"{{{MC_NS}}}AlternateContent" and (
            child.find(f".//{{{P159_NS}}}morph") is not None
            or child.find(f".//{{{P_NS}}}transition") is not None
        ):
            sld.remove(child)


def _insert_after_clrmap(slide, el) -> None:
    sld = slide._element
    clr = sld.find(f"{{{P_NS}}}clrMapOvr")
    if clr is not None:
        idx = list(sld).index(clr) + 1
    else:
        csld = sld.find(f"{{{P_NS}}}cSld")
        idx = list(sld).index(csld) + 1 if csld is not None else len(sld)
    sld.insert(idx, el)


def inject_morph(slide, duration_ms: int = 900, adv_ms: int = 1400, option: str = "byObject") -> None:
    """Inject schema-valid <mc:AlternateContent><p159:morph/> transition."""
    _clear_transitions(slide)
    spd = "fast" if duration_ms <= 650 else ("med" if duration_ms <= 1200 else "slow")
    xml = f"""
    <mc:AlternateContent xmlns:mc="{MC_NS}" xmlns:p="{P_NS}" xmlns:p159="{P159_NS}">
      <mc:Choice Requires="p159">
        <p:transition spd="{spd}" advClick="1" advTm="{adv_ms}" p14:dur="{duration_ms}" xmlns:p14="{P14_NS}">
          <p159:morph option="{option}"/>
        </p:transition>
      </mc:Choice>
      <mc:Fallback>
        <p:transition spd="{spd}" advClick="1" advTm="{adv_ms}">
          <p:fade/>
        </p:transition>
      </mc:Fallback>
    </mc:AlternateContent>
    """.strip()
    _insert_after_clrmap(slide, etree.fromstring(xml))


def inject_cut(slide, adv_ms: int = 1400, fade_ms: int = 0) -> None:
    """Set a clean demo-entry transition (instant cut or quick fade) with auto-advance."""
    _clear_transitions(slide)
    if fade_ms > 0:
        xml = f"""
        <p:transition xmlns:p="{P_NS}" xmlns:p14="{P14_NS}" spd="fast" advClick="1" advTm="{adv_ms}" p14:dur="{fade_ms}">
          <p:fade/>
        </p:transition>
        """.strip()
    else:
        xml = f"""
        <p:transition xmlns:p="{P_NS}" spd="fast" advClick="1" advTm="{adv_ms}">
          <p:cut/>
        </p:transition>
        """.strip()
    _insert_after_clrmap(slide, etree.fromstring(xml))


# ---------------------------------------------------------------------------
# Color, Alpha, Shadow, Gradient & 3D OOXML Helpers
# ---------------------------------------------------------------------------
def rgb_hex(c: RGBColor) -> str:
    return f"{c[0]:02X}{c[1]:02X}{c[2]:02X}"


def set_fill_alpha(shape, alpha_pct: int) -> None:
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


def set_linear_gradient(shape, color1: RGBColor, color2: RGBColor, angle_deg: float = 90.0,
                        alpha1: int = 100, alpha2: int = 100, mid_color: RGBColor | None = None,
                        mid_pos: int = 50000, mid_alpha: int = 100) -> None:
    spPr = shape._element.spPr
    for tag in ("solidFill", "noFill", "gradFill"):
        old = spPr.find(f"{{{A_NS}}}{tag}")
        if old is not None:
            spPr.remove(old)
    grad = etree.Element(f"{{{A_NS}}}gradFill")
    grad.set("rotWithShape", "1")
    gsLst = etree.SubElement(grad, f"{{{A_NS}}}gsLst")

    stops = [(0, color1, alpha1)]
    if mid_color is not None:
        stops.append((mid_pos, mid_color, mid_alpha))
    stops.append((100000, color2, alpha2))

    for pos, clr, alp in stops:
        gs = etree.SubElement(gsLst, f"{{{A_NS}}}gs")
        gs.set("pos", str(pos))
        srgb = etree.SubElement(gs, f"{{{A_NS}}}srgbClr")
        srgb.set("val", rgb_hex(clr))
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


def set_bg_solid(slide, color: RGBColor) -> None:
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def set_bg_gradient(slide, top_color: RGBColor, bot_color: RGBColor, angle_deg: float = 90.0) -> None:
    cSld = slide._element.find(f"{{{P_NS}}}cSld")
    old_bg = cSld.find(f"{{{P_NS}}}bg")
    if old_bg is not None:
        cSld.remove(old_bg)
    bg = etree.Element(f"{{{P_NS}}}bg")
    bgPr = etree.SubElement(bg, f"{{{P_NS}}}bgPr")
    grad = etree.SubElement(bgPr, f"{{{A_NS}}}gradFill")
    gsLst = etree.SubElement(grad, f"{{{A_NS}}}gsLst")
    for pos, clr in ((0, top_color), (100000, bot_color)):
        gs = etree.SubElement(gsLst, f"{{{A_NS}}}gs")
        gs.set("pos", str(pos))
        srgb = etree.SubElement(gs, f"{{{A_NS}}}srgbClr")
        srgb.set("val", rgb_hex(clr))
    lin = etree.SubElement(grad, f"{{{A_NS}}}lin")
    lin.set("ang", _pos_angle(angle_deg))
    lin.set("scaled", "1")
    etree.SubElement(bgPr, f"{{{A_NS}}}effectLst")
    cSld.insert(0, bg)


def _get_effect_lst(shape):
    spPr = shape._element.spPr
    eff = spPr.find(f"{{{A_NS}}}effectLst")
    if eff is None:
        eff = etree.SubElement(spPr, f"{{{A_NS}}}effectLst")
    return eff


def add_outer_shadow(shape, blur_pt: float = 14, dist_pt: float = 5, alpha_pct: int = 24,
                     hex_color: str = "000000", dir_deg: float = 90) -> None:
    eff = _get_effect_lst(shape)
    shdw = etree.SubElement(eff, f"{{{A_NS}}}outerShdw")
    shdw.set("blurRad", str(int(blur_pt * EMU_PER_PT)))
    shdw.set("dist", str(int(dist_pt * EMU_PER_PT)))
    shdw.set("dir", _pos_angle(dir_deg))
    shdw.set("algn", "ctr")
    shdw.set("rotWithShape", "0")
    srgb = etree.SubElement(shdw, f"{{{A_NS}}}srgbClr")
    srgb.set("val", hex_color.lstrip("#").upper())
    alpha = etree.SubElement(srgb, f"{{{A_NS}}}alpha")
    alpha.set("val", str(int(alpha_pct * 1000)))


def add_inner_shadow(shape, blur_pt: float = 12, dist_pt: float = 5, alpha_pct: int = 45,
                     hex_color: str = "90A4AE", dir_deg: float = 45) -> None:
    eff = _get_effect_lst(shape)
    shdw = etree.SubElement(eff, f"{{{A_NS}}}innerShdw")
    shdw.set("blurRad", str(int(blur_pt * EMU_PER_PT)))
    shdw.set("dist", str(int(dist_pt * EMU_PER_PT)))
    shdw.set("dir", _pos_angle(dir_deg))
    srgb = etree.SubElement(shdw, f"{{{A_NS}}}srgbClr")
    srgb.set("val", hex_color.lstrip("#").upper())
    alpha = etree.SubElement(srgb, f"{{{A_NS}}}alpha")
    alpha.set("val", str(int(alpha_pct * 1000)))


def add_glow(shape, rad_pt: float = 10, alpha_pct: int = 40, hex_color: str = "38BDF8") -> None:
    eff = _get_effect_lst(shape)
    glow = etree.SubElement(eff, f"{{{A_NS}}}glow")
    glow.set("rad", str(int(rad_pt * EMU_PER_PT)))
    srgb = etree.SubElement(glow, f"{{{A_NS}}}srgbClr")
    srgb.set("val", hex_color.lstrip("#").upper())
    alpha = etree.SubElement(srgb, f"{{{A_NS}}}alpha")
    alpha.set("val", str(int(alpha_pct * 1000)))


def add_soft_edge(shape, rad_pt: float = 6) -> None:
    eff = _get_effect_lst(shape)
    se = etree.SubElement(eff, f"{{{A_NS}}}softEdge")
    se.set("rad", str(int(rad_pt * EMU_PER_PT)))


def add_3d_perspective(shape, rot_x_deg: float = 8, rot_y_deg: float = -18, rot_z_deg: float = 1.5,
                       depth_pt: float = 12, depth_hex: str = "C2410C", bevel_prst: str = "circle") -> None:
    """Apply OOXML 3D camera perspective and solid extrusion edge."""
    spPr = shape._element.spPr
    for tag in ("scene3d", "sp3d"):
        old = spPr.find(f"{{{A_NS}}}{tag}")
        if old is not None:
            spPr.remove(old)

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
    sp3d.set("extrusionH", str(int(depth_pt * EMU_PER_PT)))
    bevel_t = etree.SubElement(sp3d, f"{{{A_NS}}}bevelT")
    bevel_t.set("w", str(int(3.0 * EMU_PER_PT)))
    bevel_t.set("h", str(int(1.8 * EMU_PER_PT)))
    bevel_t.set("prst", bevel_prst)
    ext_clr = etree.SubElement(sp3d, f"{{{A_NS}}}extrusionClr")
    srgb = etree.SubElement(ext_clr, f"{{{A_NS}}}srgbClr")
    srgb.set("val", depth_hex.lstrip("#").upper())


def remove_shape_shadow_inherit(shape) -> None:
    """Suppress theme effectRef shadow inheritance cleanly."""
    style = shape._element.find(f"{{{P_NS}}}style")
    if style is not None:
        eff_ref = style.find(f"{{{A_NS}}}effectRef")
        if eff_ref is not None:
            eff_ref.set("idx", "0")


# ---------------------------------------------------------------------------
# Typography & Basic Shape Builders
# ---------------------------------------------------------------------------
def style_paragraph(p, text: str, size: float = 12, color: RGBColor = SLATE_900,
                    bold: bool = False, italic: bool = False, align: PP_ALIGN = PP_ALIGN.LEFT,
                    font_name: str = FONT_UI, line_spacing: float = 1.15,
                    space_after: float = 0, space_before: float = 0,
                    char_spacing: int = 0) -> None:
    p.alignment = align
    p.line_spacing = line_spacing
    p.space_after = Pt(space_after)
    p.space_before = Pt(space_before)

    pPr = p._p.get_or_add_pPr()
    pPr.set("rtl", "0")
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
    run.font.color.rgb = color
    run.font.name = font_name

    rPr = run._r.get_or_add_rPr()
    rPr.set("lang", "en-US")
    if char_spacing != 0:
        rPr.set("spc", str(int(char_spacing * 100)))
    for tag in ("latin", "ea", "cs"):
        el = rPr.find(f"{{{A_NS}}}{tag}")
        if el is None:
            el = etree.SubElement(rPr, f"{{{A_NS}}}{tag}")
        el.set("typeface", font_name)


def add_shape(slide, x: float, y: float, w: float, h: float,
              shape_type=MSO_SHAPE.RECTANGLE,
              fill: RGBColor | None = WHITE,
              line: RGBColor | None = None,
              line_pt: float = 0.75,
              radius: float | None = None,
              name: str | None = None,
              alpha_pct: int = 100,
              line_alpha_pct: int = 100,
              rot_deg: float = 0.0):
    sh = slide.shapes.add_shape(shape_type, Inches(x), Inches(y), Inches(w), Inches(h))
    remove_shape_shadow_inherit(sh)
    if fill is None:
        sh.fill.background()
    else:
        sh.fill.solid()
        sh.fill.fore_color.rgb = fill
        if alpha_pct < 100:
            set_fill_alpha(sh, alpha_pct)

    if line is None:
        sh.line.fill.background()
    else:
        sh.line.color.rgb = line
        sh.line.width = Pt(line_pt)
        if line_alpha_pct < 100:
            set_line_alpha(sh, line_alpha_pct)

    if radius is not None and len(sh.adjustments) > 0:
        sh.adjustments[0] = radius

    if rot_deg != 0.0:
        sh.rotation = rot_deg % 360.0

    if name:
        sh.name = name
    return sh


def add_text(slide, x: float, y: float, w: float, h: float, text: str,
             size: float = 14, color: RGBColor = SLATE_900,
             bold: bool = False, italic: bool = False,
             align: PP_ALIGN = PP_ALIGN.LEFT, anchor: MSO_ANCHOR = MSO_ANCHOR.TOP,
             font_name: str = FONT_UI, line_spacing: float = 1.15,
             char_spacing: int = 0, name: str | None = None,
             rot_deg: float = 0.0, pad_lr: float = 0.02, pad_tb: float = 0.0):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = Inches(pad_lr)
    tf.margin_right = Inches(pad_lr)
    tf.margin_top = Inches(pad_tb)
    tf.margin_bottom = Inches(pad_tb)
    style_paragraph(tf.paragraphs[0], text, size=size, color=color, bold=bold,
                    italic=italic, align=align, font_name=font_name,
                    line_spacing=line_spacing, char_spacing=char_spacing)
    if rot_deg != 0.0:
        tb.rotation = rot_deg % 360.0
    if name:
        tb.name = name
    return tb


def add_pill_label(slide, x: float, y: float, w: float, h: float, text: str,
                   fill: RGBColor, text_color: RGBColor = WHITE, size: float = 10,
                   bold: bool = True, char_spacing: int = 1, name: str | None = None,
                   line: RGBColor | None = None, line_pt: float = 0.75,
                   alpha_pct: int = 100):
    sh = add_shape(slide, x, y, w, h, MSO_SHAPE.ROUNDED_RECTANGLE,
                   fill=fill, line=line, line_pt=line_pt, radius=0.5,
                   name=name, alpha_pct=alpha_pct)
    tf = sh.text_frame
    tf.word_wrap = False
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.05)
    tf.margin_right = Inches(0.05)
    tf.margin_top = Inches(0)
    tf.margin_bottom = Inches(0)
    style_paragraph(tf.paragraphs[0], text, size=size, color=text_color, bold=bold,
                    align=PP_ALIGN.CENTER, font_name=FONT_SEMI if bold else FONT_UI,
                    char_spacing=char_spacing)
    return sh


def add_custom_bezier_shape(slide, x: float, y: float, w: float, h: float,
                            path_w: int, path_h: int,
                            commands: list[tuple],
                            fill: RGBColor, line: RGBColor | None = None,
                            line_pt: float = 0, name: str = "custShape",
                            alpha_pct: int = 100):
    """Append a schema-valid <p:sp> with exact <a:custGeom> Bezier commands.

    commands entries:
      ("M", x, y)
      ("L", x, y)
      ("C", x1, y1, x2, y2, x3, y3)
      ("Z",)
    """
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
    off.set("x", str(int(round(x * EMU_PER_IN))))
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
    rect.set("l", "0")
    rect.set("t", "0")
    rect.set("r", "r")
    rect.set("b", "b")

    pathLst = etree.SubElement(custGeom, f"{{{A_NS}}}pathLst")
    path = etree.SubElement(pathLst, f"{{{A_NS}}}path")
    path.set("w", str(path_w))
    path.set("h", str(path_h))

    for cmd in commands:
        op = cmd[0]
        if op == "M":
            el = etree.SubElement(path, f"{{{A_NS}}}moveTo")
            pt = etree.SubElement(el, f"{{{A_NS}}}pt")
            pt.set("x", str(int(cmd[1])))
            pt.set("y", str(int(cmd[2])))
        elif op == "L":
            el = etree.SubElement(path, f"{{{A_NS}}}lnTo")
            pt = etree.SubElement(el, f"{{{A_NS}}}pt")
            pt.set("x", str(int(cmd[1])))
            pt.set("y", str(int(cmd[2])))
        elif op == "C":
            el = etree.SubElement(path, f"{{{A_NS}}}cubicBezTo")
            for idx in (1, 3, 5):
                pt = etree.SubElement(el, f"{{{A_NS}}}pt")
                pt.set("x", str(int(cmd[idx])))
                pt.set("y", str(int(cmd[idx + 1])))
        elif op == "Z":
            etree.SubElement(path, f"{{{A_NS}}}close")

    solidFill = etree.SubElement(spPr, f"{{{A_NS}}}solidFill")
    srgb = etree.SubElement(solidFill, f"{{{A_NS}}}srgbClr")
    srgb.set("val", rgb_hex(fill))
    if alpha_pct < 100:
        alp = etree.SubElement(srgb, f"{{{A_NS}}}alpha")
        alp.set("val", str(int(alpha_pct * 1000)))

    ln = etree.SubElement(spPr, f"{{{A_NS}}}ln")
    if line is None:
        etree.SubElement(ln, f"{{{A_NS}}}noFill")
    else:
        ln.set("w", str(int(line_pt * EMU_PER_PT)))
        lfill = etree.SubElement(ln, f"{{{A_NS}}}solidFill")
        lsrgb = etree.SubElement(lfill, f"{{{A_NS}}}srgbClr")
        lsrgb.set("val", rgb_hex(line))

    etree.SubElement(spPr, f"{{{A_NS}}}effectLst")
    return sp


def add_block_arc_xml(slide, cx: float, cy: float, radius_in: float,
                      start_deg: float, end_deg: float, thickness_ratio: float,
                      fill: RGBColor, name: str, alpha_pct: int = 100):
    """Add an exact schema-valid <a:prstGeom prst='blockArc'> wedge centered at (cx, cy).

    Uses OOXML angles directly in 60000ths of a degree (0 = East/3 o'clock,
    90 = South/6 o'clock, 180 = West/9 o'clock, 270 = North/12 o'clock).
    thickness_ratio in (0, 0.5] specifies ring width as fraction of diameter (50000 max).
    """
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
    off.set("x", str(int(round((cx - radius_in) * EMU_PER_IN))))
    off.set("y", str(int(round((cy - radius_in) * EMU_PER_IN))))
    ext = etree.SubElement(xfrm, f"{{{A_NS}}}ext")
    diam_emu = int(round(2.0 * radius_in * EMU_PER_IN))
    ext.set("cx", str(diam_emu))
    ext.set("cy", str(diam_emu))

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
    srgb.set("val", rgb_hex(fill))
    if alpha_pct < 100:
        alp = etree.SubElement(srgb, f"{{{A_NS}}}alpha")
        alp.set("val", str(int(alpha_pct * 1000)))

    ln = etree.SubElement(spPr, f"{{{A_NS}}}ln")
    etree.SubElement(ln, f"{{{A_NS}}}noFill")
    etree.SubElement(spPr, f"{{{A_NS}}}effectLst")
    return sp


def add_scene_tag(slide, label: str, x: float = 0.45, y: float = 7.05,
                  color: RGBColor = SLATE_500, alpha_pct: int = 85) -> None:
    """Subtle editorial micro-caption at bottom corner (non-intrusive)."""
    add_text(slide, x, y, 10.5, 0.28, label, size=8.5, color=color,
             bold=False, font_name=FONT_MONO, char_spacing=1, name=f"cap_{label[:8]}")


def add_oval_icon_glyph(slide, cx: float, cy: float, kind: str, color: RGBColor,
                        size: float = 0.34, prefix: str = "ico") -> None:
    """Draw minimalist crisp vector icons inside navigation circles & medallions."""
    r = size / 2.0
    if kind == "bulb":
        add_shape(slide, cx - r * 0.65, cy - r * 0.85, r * 1.3, r * 1.25,
                  MSO_SHAPE.OVAL, fill=None, line=color, line_pt=2.1, name=f"{prefix}_a")
        add_shape(slide, cx - r * 0.34, cy + r * 0.36, r * 0.68, r * 0.22,
                  MSO_SHAPE.ROUNDED_RECTANGLE, fill=color, radius=0.35, name=f"{prefix}_b")
        add_shape(slide, cx - r * 0.24, cy + r * 0.66, r * 0.48, r * 0.16,
                  MSO_SHAPE.ROUNDED_RECTANGLE, fill=color, radius=0.4, name=f"{prefix}_c")
    elif kind == "chart":
        bw = size * 0.21
        gap = size * 0.10
        x0 = cx - (3 * bw + 2 * gap) / 2.0
        for i, hf in enumerate((0.45, 0.90, 0.65)):
            bh = size * hf * 0.85
            add_shape(slide, x0 + i * (bw + gap), cy + r * 0.72 - bh, bw, bh,
                      MSO_SHAPE.ROUNDED_RECTANGLE, fill=color, radius=0.18, name=f"{prefix}_bar{i}")
    elif kind == "target":
        add_shape(slide, cx - r * 0.85, cy - r * 0.85, size * 0.85, size * 0.85,
                  MSO_SHAPE.OVAL, fill=None, line=color, line_pt=2.0, name=f"{prefix}_o1")
        add_shape(slide, cx - r * 0.48, cy - r * 0.48, size * 0.48, size * 0.48,
                  MSO_SHAPE.OVAL, fill=None, line=color, line_pt=1.8, name=f"{prefix}_o2")
        add_shape(slide, cx - r * 0.18, cy - r * 0.18, size * 0.18, size * 0.18,
                  MSO_SHAPE.OVAL, fill=color, name=f"{prefix}_o3")
    elif kind == "layers":
        for i, dy in enumerate((-0.24, 0.0, 0.24)):
            add_shape(slide, cx - r * 0.82, cy + size * dy - r * 0.28, size * 0.82, size * 0.36,
                      MSO_SHAPE.DIAMOND, fill=color if i == 0 else None,
                      line=color, line_pt=1.7, name=f"{prefix}_l{i}")
    elif kind == "grid":
        sq = size * 0.34
        gap = size * 0.14
        sx = cx - (2 * sq + gap) / 2.0
        sy = cy - (2 * sq + gap) / 2.0
        for rr in range(2):
            for cc in range(2):
                add_shape(slide, sx + cc * (sq + gap), sy + rr * (sq + gap), sq, sq,
                          MSO_SHAPE.ROUNDED_RECTANGLE, fill=color, radius=0.18,
                          name=f"{prefix}_g{rr}{cc}")
    elif kind == "rocket":
        add_shape(slide, cx - r * 0.36, cy - r * 0.88, r * 0.72, size * 0.72,
                  MSO_SHAPE.CHEVRON if False else MSO_SHAPE.PENTAGON,
                  fill=color, rot_deg=270, name=f"{prefix}_rk")
        add_shape(slide, cx - r * 0.18, cy + r * 0.48, r * 0.36, r * 0.32,
                  MSO_SHAPE.OVAL, fill=color, alpha_pct=70, name=f"{prefix}_fl")
    elif kind == "compass":
        add_shape(slide, cx - r * 0.85, cy - r * 0.85, size * 0.85, size * 0.85,
                  MSO_SHAPE.OVAL, fill=None, line=color, line_pt=2.0, name=f"{prefix}_cp")
        add_shape(slide, cx - r * 0.26, cy - r * 0.56, r * 0.52, r * 1.12,
                  MSO_SHAPE.DIAMOND, fill=color, rot_deg=35, name=f"{prefix}_cn")
    elif kind == "shield":
        add_shape(slide, cx - r * 0.68, cy - r * 0.78, r * 1.36, r * 1.56,
                  MSO_SHAPE.PENTAGON, fill=None, line=color, line_pt=2.1, rot_deg=90, name=f"{prefix}_sh")
        add_shape(slide, cx - r * 0.22, cy - r * 0.22, r * 0.44, r * 0.44,
                  MSO_SHAPE.OVAL, fill=color, name=f"{prefix}_sc")
    elif kind == "bolt":
        add_shape(slide, cx - r * 0.50, cy - r * 0.80, size * 0.50, size * 0.80,
                  MSO_SHAPE.LIGHTNING_BOLT, fill=color, name=f"{prefix}_blt")
    elif kind == "star":
        add_shape(slide, cx - r * 0.82, cy - r * 0.82, size * 0.82, size * 0.82,
                  MSO_SHAPE.STAR_5_POINT, fill=color, name=f"{prefix}_st")


# ===========================================================================
# DEMO 1 (Slides 1-3): Liquid-Wave Vertical Navigation Sidebar
# ===========================================================================
def build_demo1_liquid_sidebar(prs: Presentation) -> None:
    """Magenta -> Golden Yellow -> Deep Teal with smooth custom Bezier wave bulge."""
    blank = prs.slide_layouts[6]
    magenta = RGBColor(0xD8, 0x25, 0x6A)
    gold = RGBColor(0xFA, 0xD0, 0x5A)
    teal = RGBColor(0x0F, 0x76, 0x6E)
    gold_ink = RGBColor(0x2D, 0x22, 0x05)

    # Sidebar layout constants
    rail_w = 1.48
    icon_x = 0.76
    icon_ys = [2.15, 3.75, 5.35]
    bulge_h = 2.60
    bulge_w = 1.18

    # Smooth Bezier bulge protruding rightward from vertical rail edge
    bulge_cmds = [
        ("M", 0, 0),
        ("C", 0, 260, 1000, 260, 1000, 500),
        ("C", 1000, 740, 0, 740, 0, 1000),
        ("Z",),
    ]

    states = [
        dict(
            active=0, bg=magenta, accent=magenta, ink=WHITE,
            kicker="DEMO 01 / LIQUID NAVIGATION",
            headline="IDEA",
            sub="Pure Bezier wave glide morphing across vibrant color-wash canvases.",
            is_first=True,
        ),
        dict(
            active=1, bg=gold, accent=RGBColor(0xD9, 0x77, 0x06), ink=gold_ink,
            kicker="DEMO 01 / MORPH 0.9S",
            headline="GROWTH",
            sub="Six rounded bars and a rising trend arrow glide onto stage while the bulb exits.",
            is_first=False,
        ),
        dict(
            active=2, bg=teal, accent=teal, ink=WHITE,
            kicker="DEMO 01 / MORPH 0.9S",
            headline="SCALE",
            sub="The liquid wave settles onto Milestone 3 as concentric rings lock into focus.",
            is_first=False,
        ),
    ]

    icon_kinds = ["bulb", "chart", "target"]
    icon_labels = ["01", "02", "03"]

    for s_idx, st in enumerate(states):
        sl = prs.slides.add_slide(blank)
        set_bg_solid(sl, st["bg"])

        # Matched full-bleed color canvas so Morph interpolates background hue smoothly!
        add_shape(sl, 0, 0, SLIDE_W_IN, SLIDE_H_IN, MSO_SHAPE.RECTANGLE,
                  fill=st["bg"], name="!!d1_canvas_bg")

        # Soft decorative translucent circle accent on right (morphs smoothly across scenes)
        deco_positions = [(8.4, 1.15, 5.4), (7.6, 0.75, 5.8), (8.2, 1.40, 5.2)]
        dx, dy, dd = deco_positions[s_idx]
        add_shape(sl, dx, dy, dd, dd, MSO_SHAPE.OVAL,
                  fill=WHITE, alpha_pct=11 if st["ink"] == WHITE else 28,
                  name="!!d1_ambient_orb")

        # Second smaller accent ring
        orb2_pos = [(11.2, 5.3, 1.6), (6.05, 0.72, 1.25), (10.8, 0.65, 1.9)]
        o2x, o2y, o2d = orb2_pos[s_idx]
        add_shape(sl, o2x, o2y, o2d, o2d, MSO_SHAPE.OVAL,
                  fill=None, line=WHITE, line_pt=2.5, line_alpha_pct=30 if st["ink"] == WHITE else 55,
                  name="!!d1_ring_orb")

        # Moving liquid wave bulge drawn FIRST behind white rail so white-on-white seam is invisible!
        ay = icon_ys[st["active"]]
        bulge_sp = add_custom_bezier_shape(
            sl, rail_w - 0.08, ay - bulge_h / 2.0, bulge_w + 0.04, bulge_h,
            1000, 1000, bulge_cmds, fill=WHITE, name="!!d1_wave"
        )
        # Subtle soft drop shadow on the right edge of bulge
        spPr = bulge_sp.find(f"{{{P_NS}}}spPr")
        eff = spPr.find(f"{{{A_NS}}}effectLst")
        shdw = etree.SubElement(eff, f"{{{A_NS}}}outerShdw")
        shdw.set("blurRad", str(int(18 * EMU_PER_PT)))
        shdw.set("dist", str(int(5 * EMU_PER_PT)))
        shdw.set("dir", _pos_angle(0))
        shdw.set("algn", "ctr")
        shdw.set("rotWithShape", "0")
        sc = etree.SubElement(shdw, f"{{{A_NS}}}srgbClr")
        sc.set("val", "000000")
        sa = etree.SubElement(sc, f"{{{A_NS}}}alpha")
        sa.set("val", "14000")

        # Left vertical white sidebar rail (static anchor sitting cleanly over bulge's left edge)
        add_shape(sl, 0, 0, rail_w, SLIDE_H_IN, MSO_SHAPE.RECTANGLE,
                  fill=WHITE, name="!!d1_rail")
        # Brand dot mark at top of sidebar
        add_shape(sl, 0.56, 0.52, 0.36, 0.36, MSO_SHAPE.OVAL,
                  fill=st["accent"], name="!!d1_brand_dot")
        add_shape(sl, 0.67, 0.63, 0.14, 0.14, MSO_SHAPE.OVAL,
                  fill=WHITE, name="!!d1_brand_core")

        # Active colored circle badge hugging the peak of the wave
        badge_x = rail_w + 0.36
        badge = add_shape(sl, badge_x - 0.44, ay - 0.44, 0.88, 0.88, MSO_SHAPE.OVAL,
                          fill=st["accent"], name="!!d1_active_puck")
        add_outer_shadow(badge, blur_pt=12, dist_pt=3, alpha_pct=26, hex_color="000000", dir_deg=90)

        # Render the 3 sidebar icons — active one slides into the puck on the wave!
        for i, iy in enumerate(icon_ys):
            is_act = (i == st["active"])
            cx = badge_x if is_act else icon_x
            clr = WHITE if is_act else SLATE_400
            add_oval_icon_glyph(sl, cx, iy, icon_kinds[i], clr,
                                size=0.40 if is_act else 0.32,
                                prefix=f"!!d1_ico{i}")
            if not is_act:
                add_text(sl, icon_x - 0.25, iy + 0.24, 0.50, 0.22, icon_labels[i],
                         size=8, color=SLATE_400, bold=True, align=PP_ALIGN.CENTER,
                         name=f"!!d1_ilbl{i}")
            else:
                # Park label cleanly just left of rail center at tiny opacity/size off puck
                add_text(sl, icon_x - 0.40, iy - 0.12, 0.44, 0.24, icon_labels[i],
                         size=9.5, color=st["accent"], bold=True, align=PP_ALIGN.CENTER,
                         name=f"!!d1_ilbl{i}")

        # Bottom minimal slide pill indicator on sidebar
        add_text(sl, 0.24, 6.72, 1.0, 0.28, f"{s_idx + 1} / 3",
                 size=9.5, color=SLATE_500, bold=True, align=PP_ALIGN.CENTER,
                 font_name=FONT_MONO, name="!!d1_pager")

        # Left text stage
        add_pill_label(sl, 3.25, 1.92, 2.75, 0.34, st["kicker"],
                       fill=WHITE if st["ink"] == WHITE else gold_ink,
                       text_color=st["accent"] if st["ink"] == WHITE else gold,
                       size=8.5, char_spacing=1, name="!!d1_kicker",
                       alpha_pct=92 if st["ink"] == WHITE else 95)
        add_text(sl, 3.20, 2.40, 5.2, 1.45, st["headline"],
                 size=78, color=st["ink"], bold=True, font_name=FONT_UI,
                 char_spacing=2, name="!!d1_title")
        add_text(sl, 3.25, 3.92, 4.35, 1.10, st["sub"],
                 size=15.5, color=st["ink"], line_spacing=1.35,
                 name="!!d1_sub")

        # Progress dashes under headline
        for i in range(3):
            is_act = (i == s_idx)
            w_dash = 0.72 if is_act else 0.26
            x_dash = 3.25 + i * 0.40 + (0.46 if i > s_idx else 0)
            if i == 0:
                x_dash = 3.25
            elif i == 1:
                x_dash = 3.25 + (0.86 if s_idx == 0 else 0.40)
            else:
                x_dash = 3.25 + (1.26 if s_idx in (0, 1) else 0.80)
            add_shape(sl, x_dash, 5.25, w_dash, 0.09, MSO_SHAPE.ROUNDED_RECTANGLE,
                      fill=st["ink"], alpha_pct=95 if is_act else 32,
                      radius=0.5, name=f"!!d1_dash{i}")

        # --- HERO VECTOR ARTWORK (morphs physically on/off right stage!) ---
        # A) Minimalist Vector Lightbulb (ON stage Slide 1, slides UP off-canvas Slides 2-3)
        by_off = 0.0 if s_idx == 0 else -7.8
        bulb_cx = 10.15
        bulb_cy = 3.45 + by_off
        bulb_glow = add_shape(sl, bulb_cx - 1.55, bulb_cy - 1.55, 3.10, 3.10,
                              MSO_SHAPE.OVAL, fill=WHITE, alpha_pct=18,
                              name="!!d1_bulb_halo")
        # Rays around lightbulb
        for r_idx, ang_deg in enumerate((-135, -90, -45, 0, 180)):
            rad = math.radians(ang_deg)
            rx = bulb_cx + math.cos(rad) * 1.48 - 0.19
            ry = bulb_cy - 0.15 + math.sin(rad) * 1.48 - 0.04
            add_shape(sl, rx, ry, 0.38, 0.09, MSO_SHAPE.ROUNDED_RECTANGLE,
                      fill=WHITE, radius=0.5, rot_deg=ang_deg, name=f"!!d1_ray{r_idx}")
        add_shape(sl, bulb_cx - 0.92, bulb_cy - 1.12, 1.84, 1.84,
                  MSO_SHAPE.OVAL, fill=WHITE, name="!!d1_bulb_glass")
        add_shape(sl, bulb_cx - 0.48, bulb_cy + 0.56, 0.96, 0.44,
                  MSO_SHAPE.ROUNDED_RECTANGLE, fill=WHITE, radius=0.2, name="!!d1_bulb_neck")
        # Inner filament accent
        add_shape(sl, bulb_cx - 0.34, bulb_cy - 0.45, 0.68, 0.68,
                  MSO_SHAPE.OVAL, fill=None, line=magenta, line_pt=4.0, name="!!d1_bulb_fil")
        add_shape(sl, bulb_cx - 0.05, bulb_cy + 0.22, 0.10, 0.56,
                  MSO_SHAPE.ROUNDED_RECTANGLE, fill=magenta, radius=0.5, name="!!d1_bulb_stem")
        add_shape(sl, bulb_cx - 0.44, bulb_cy + 1.08, 0.88, 0.16,
                  MSO_SHAPE.ROUNDED_RECTANGLE, fill=RGBColor(0xF8, 0xD7, 0xE5),
                  radius=0.5, name="!!d1_bulb_base1")
        add_shape(sl, bulb_cx - 0.34, bulb_cy + 1.32, 0.68, 0.16,
                  MSO_SHAPE.ROUNDED_RECTANGLE, fill=RGBColor(0xF8, 0xD7, 0xE5),
                  radius=0.5, name="!!d1_bulb_base2")

        # B) 6 Vibrant Rounded Bar Columns + Rising Red Trend Arrow (Slide 2 ON stage, below off-canvas Slides 1 & 3)
        chart_base_y = 5.45 if s_idx == 1 else (10.6 if s_idx == 0 else -3.8)
        bar_heights = [1.05, 1.55, 1.92, 2.38, 2.86, 3.45]
        bar_colors = [
            RGBColor(0xEA, 0x58, 0x0C),
            RGBColor(0xD9, 0x77, 0x06),
            RGBColor(0x0F, 0x76, 0x6E),
            RGBColor(0x25, 0x63, 0xEB),
            RGBColor(0x7C, 0x3A, 0xED),
            RGBColor(0xE1, 0x1D, 0x48),
        ]
        bar_x0 = 8.15
        bar_w = 0.56
        bar_gap = 0.20
        add_shape(sl, bar_x0 - 0.18, chart_base_y + 0.04, 4.78, 0.10,
                  MSO_SHAPE.ROUNDED_RECTANGLE, fill=gold_ink, radius=0.5, name="!!d1_chart_base")
        for bi, (bh, bc) in enumerate(zip(bar_heights, bar_colors)):
            col_h = bh if s_idx == 1 else 0.30
            sh = add_shape(sl, bar_x0 + bi * (bar_w + bar_gap), chart_base_y - col_h,
                           bar_w, col_h, MSO_SHAPE.ROUNDED_RECTANGLE,
                           fill=bc, radius=0.22, name=f"!!d1_bar{bi}")
            add_outer_shadow(sh, blur_pt=10, dist_pt=3, alpha_pct=18, hex_color="000000", dir_deg=90)
        # Rising crimson trend arrow (snug alignment between shaft and head)
        arr_y = chart_base_y - 3.60 if s_idx == 1 else chart_base_y - 1.2
        add_shape(sl, 8.26, arr_y + 0.72, 4.28, 0.17, MSO_SHAPE.ROUNDED_RECTANGLE,
                  fill=RGBColor(0xDC, 0x26, 0x26), radius=0.5, rot_deg=-26, name="!!d1_trend_shaft")
        add_shape(sl, 12.06, arr_y - 0.36, 0.56, 0.56, MSO_SHAPE.ISOSCELES_TRIANGLE,
                  fill=RGBColor(0xDC, 0x26, 0x26), rot_deg=64, name="!!d1_trend_head")

        # C) Milestone Target Ring Graphic (Slide 3 ON stage, slides up/down off-stage Slides 1-2)
        ty_off = 0.0 if s_idx == 2 else 8.2
        tcx, tcy = 10.22, 3.68 + ty_off
        ring_specs = [
            (3.40, WHITE, 18, "!!d1_tr0"),
            (2.58, WHITE, 28, "!!d1_tr1"),
            (1.76, RGBColor(0x5E, 0xEA, 0xD4), 95, "!!d1_tr2"),
            (0.96, WHITE, 100, "!!d1_tr3"),
        ]
        for diam, clr, alp, rnm in ring_specs:
            add_shape(sl, tcx - diam / 2, tcy - diam / 2, diam, diam,
                      MSO_SHAPE.OVAL, fill=clr, alpha_pct=alp, name=rnm)
        add_text(sl, tcx - 0.50, tcy - 0.25, 1.0, 0.50, "100%",
                 size=17, color=teal, bold=True, align=PP_ALIGN.CENTER,
                 anchor=MSO_ANCHOR.MIDDLE, name="!!d1_tpct")
        # 3 orbiting milestone pills around target
        m_nodes = [
            (tcx - 1.90, tcy - 1.35, "Q1  KICKOFF"),
            (tcx + 0.55, tcy - 1.68, "Q2  LAUNCH"),
            (tcx + 0.35, tcy + 1.48, "Q3  SCALE"),
        ]
        for mi, (mx, my, mlbl) in enumerate(m_nodes):
            add_pill_label(sl, mx, my, 1.48, 0.40, mlbl, fill=WHITE, text_color=teal,
                           size=9, name=f"!!d1_mpill{mi}")

        if st["is_first"]:
            inject_cut(sl, adv_ms=1400)
        else:
            inject_morph(sl, duration_ms=900, adv_ms=1400)


# ===========================================================================
# DEMO 2 (Slides 4-6): Accordion Sliding Folder Tabs
# ===========================================================================
def build_demo2_accordion_tabs(prs: Presentation) -> None:
    """5 full-height vertical folder panels where spines glide left/right across the canvas."""
    blank = prs.slide_layouts[6]

    tabs = [
        dict(num="01", label="STRATEGY",   color=RGBColor(0xF5, 0xC4, 0x00), ink=SLATE_900, sub_ink=RGBColor(0x42, 0x32, 0x00)),
        dict(num="02", label="DISCOVERY",  color=RGBColor(0xF9, 0x73, 0x16), ink=WHITE,     sub_ink=RGBColor(0xFF, 0xED, 0xD5)),
        dict(num="03", label="ANALYTICS",  color=RGBColor(0xE1, 0x1D, 0x74), ink=WHITE,     sub_ink=RGBColor(0xFC, 0xE7, 0xF3)),
        dict(num="04", label="FUNNEL",     color=RGBColor(0x7C, 0x3A, 0xED), ink=WHITE,     sub_ink=RGBColor(0xED, 0xE9, 0xFE)),
        dict(num="05", label="DELIVERY",   color=RGBColor(0x25, 0x63, 0xEB), ink=WHITE,     sub_ink=RGBColor(0xDB, 0xEA, 0xFE)),
    ]

    spine_w = 0.92
    open_w = SLIDE_W_IN - 4 * spine_w  # 9.653"

    # Slide 4 -> Open 0 (Gold), Spines 1..4 on right
    # Slide 5 -> Open 3 (Purple), Spines 0..2 on left, Spine 4 on right (Tabs 2 & 3 glide LEFT!)
    # Slide 6 -> Open 2 (Magenta), Spines 0..1 on left, Spines 3..4 on right (Tab 3 glides BACK!)
    open_sequence = [0, 3, 2]

    for s_idx, open_i in enumerate(open_sequence):
        sl = prs.slides.add_slide(blank)
        set_bg_solid(sl, tabs[open_i]["color"])

        # Compute exact x & width for every panel
        xs = []
        ws = []
        cursor = 0.0
        for i in range(5):
            xs.append(cursor)
            w = open_w if i == open_i else spine_w
            ws.append(w)
            cursor += w

        # Draw panels left-to-right so spines sit cleanly side-by-side with crisp shadows
        for i, tab in enumerate(tabs):
            px, pw = xs[i], ws[i]
            is_open = (i == open_i)

            panel = add_shape(sl, px, 0, pw + 0.02, SLIDE_H_IN, MSO_SHAPE.RECTANGLE,
                              fill=tab["color"], name=f"!!d2_panel{i}")
            add_outer_shadow(panel, blur_pt=14, dist_pt=3, alpha_pct=22,
                             hex_color="000000", dir_deg=180)

            # Rounded top pill tab handle attached to each spine
            handle_x = px + (0.48 if is_open else 0.16)
            handle_w = 1.68 if is_open else 0.60
            add_pill_label(sl, handle_x, 0.42, handle_w, 0.44,
                           f"{tab['num']}  {tab['label']}" if is_open else tab["num"],
                           fill=WHITE, text_color=tab["color"] if tab["color"] != RGBColor(0xF5, 0xC4, 0x00) else SLATE_900,
                           size=10 if is_open else 11, name=f"!!d2_handle{i}")

            # Vertical spine label (visible when closed, slid to subtle corner when open)
            if not is_open:
                add_text(sl, px - 1.15, 3.65, 3.22, 0.42,
                         f"{tab['num']}  {tab['label']}",
                         size=12.5, color=tab["ink"], bold=True, align=PP_ALIGN.CENTER,
                         char_spacing=2, rot_deg=270, name=f"!!d2_spine_txt{i}")
                # Bottom mini indicator bar on closed spine
                add_shape(sl, px + 0.28, 6.62, 0.36, 0.09, MSO_SHAPE.ROUNDED_RECTANGLE,
                          fill=tab["ink"], alpha_pct=55, radius=0.5, name=f"!!d2_spine_dot{i}")
            else:
                add_text(sl, px + 0.50, 6.62, 4.0, 0.30,
                         f"ACTIVE FOLDER  /  TAB {tab['num']} OF 05",
                         size=8.5, color=tab["sub_ink"], bold=True, font_name=FONT_MONO,
                         char_spacing=1, name=f"!!d2_spine_txt{i}")
                add_shape(sl, px + pw - 1.25, 6.68, 0.72, 0.08, MSO_SHAPE.ROUNDED_RECTANGLE,
                          fill=tab["ink"], alpha_pct=85, radius=0.5, name=f"!!d2_spine_dot{i}")

        # --- Open Workspace Graphics (matched cleanly by tab index!) ---
        ox = xs[open_i]

        # Tab 01 (Gold) Editorial Strategy graphic
        if open_i == 0:
            add_text(sl, ox + 0.52, 1.25, 5.8, 1.35, "01. Strategy\nArchitecture",
                     size=44, color=SLATE_900, bold=True, line_spacing=1.06, name="d2_g0_h1")
            add_text(sl, ox + 0.52, 2.86, 4.35, 0.90,
                     "Five interlocking folder layers turn flat slide decks into tactile workspaces.",
                     size=14.5, color=RGBColor(0x42, 0x32, 0x00), line_spacing=1.35, name="d2_g0_sub")
            # 3 crisp white editorial roadmap strips
            for ri, (tag, txt, stat) in enumerate([
                ("DEFINE",   "Clear narrative & audience hook",  "WEEK 1"),
                ("DESIGN",   "Modular color-coded section tabs", "WEEK 2"),
                ("ANIMATE",  "Morph panels glide full width",    "WEEK 3"),
            ]):
                ry = 4.08 + ri * 0.78
                row = add_shape(sl, ox + 0.52, ry, 4.75, 0.62, MSO_SHAPE.ROUNDED_RECTANGLE,
                                fill=WHITE, radius=0.20, name=f"d2_g0_row{ri}")
                add_outer_shadow(row, blur_pt=10, dist_pt=2, alpha_pct=12, hex_color="000000", dir_deg=90)
                add_pill_label(sl, ox + 0.68, ry + 0.16, 0.95, 0.30, tag,
                               fill=SLATE_900, text_color=tabs[0]["color"], size=8, name=f"d2_g0_t{ri}")
                add_text(sl, ox + 1.76, ry + 0.16, 2.55, 0.30, txt,
                         size=10.5, color=SLATE_800, bold=True, name=f"d2_g0_x{ri}")
                add_text(sl, ox + 4.32, ry + 0.18, 0.80, 0.26, stat,
                         size=8.5, color=SLATE_500, bold=True, align=PP_ALIGN.RIGHT,
                         font_name=FONT_MONO, name=f"d2_g0_s{ri}")

            # Right editorial compass/notebook vector art
            cx, cy = ox + 7.45, 3.60
            add_shape(sl, cx - 1.55, cy - 1.55, 3.10, 3.10, MSO_SHAPE.OVAL,
                      fill=WHITE, alpha_pct=92, name="d2_g0_circ")
            add_shape(sl, cx - 1.18, cy - 1.18, 2.36, 2.36, MSO_SHAPE.OVAL,
                      fill=None, line=SLATE_900, line_pt=2.0, name="d2_g0_ring")
            add_shape(sl, cx - 0.30, cy - 0.88, 0.60, 1.76, MSO_SHAPE.DIAMOND,
                      fill=RGBColor(0xE1, 0x1D, 0x74), rot_deg=32, name="d2_g0_needle")
            add_shape(sl, cx - 0.14, cy - 0.14, 0.28, 0.28, MSO_SHAPE.OVAL,
                      fill=WHITE, line=SLATE_900, line_pt=2.0, name="d2_g0_hub")
            add_text(sl, cx - 1.2, cy + 1.72, 2.4, 0.34, "DIRECTION LOCKED",
                     size=9.5, color=SLATE_900, bold=True, align=PP_ALIGN.CENTER,
                     font_name=FONT_MONO, char_spacing=2, name="d2_g0_cap")

        # Tab 04 (Purple) 4-Stage Visual Funnel
        elif open_i == 3:
            add_text(sl, ox + 0.52, 1.18, 5.8, 0.85, "04. Conversion Funnel",
                     size=38, color=WHITE, bold=True, name="d2_g3_h1")
            add_text(sl, ox + 0.52, 2.02, 5.5, 0.48,
                     "Tabs 02 & 03 glided smoothly left to open the Purple workspace.",
                     size=13.5, color=tabs[3]["sub_ink"], name="d2_g3_sub")

            funnel_stages = [
                ("01", "AWARENESS",   "10,000 Views",   8.15, RGBColor(0xC4, 0xB5, 0xFD), SLATE_900),
                ("02", "ENGAGEMENT",  "4,200 Clicks",   6.80, RGBColor(0xA7, 0x8B, 0xFA), SLATE_900),
                ("03", "EVALUATION",  "1,480 Trials",   5.50, RGBColor(0xF5, 0xC4, 0x00), SLATE_900),
                ("04", "CONVERSION",  "620 Customers",  4.35, RGBColor(0x10, 0xB9, 0x81), WHITE),
            ]
            for fi, (fnum, ftitle, fmetric, fw, fclr, fink) in enumerate(funnel_stages):
                fy = 2.86 + fi * 0.90
                fx = ox + (open_w - fw) / 2.0
                bar = add_shape(sl, fx, fy, fw, 0.70, MSO_SHAPE.ROUNDED_RECTANGLE,
                                fill=fclr, radius=0.35, name=f"d2_g3_f{fi}")
                add_outer_shadow(bar, blur_pt=10, dist_pt=2, alpha_pct=18, hex_color="000000", dir_deg=90)
                # Circular badge on left inside funnel bar
                add_shape(sl, fx + 0.14, fy + 0.11, 0.48, 0.48, MSO_SHAPE.OVAL,
                          fill=WHITE, name=f"d2_g3_b{fi}")
                add_text(sl, fx + 0.14, fy + 0.11, 0.48, 0.48, fnum,
                         size=11, color=SLATE_900, bold=True, align=PP_ALIGN.CENTER,
                         anchor=MSO_ANCHOR.MIDDLE, name=f"d2_g3_bn{fi}")
                add_text(sl, fx + 0.76, fy + 0.17, 2.20, 0.36, ftitle,
                         size=12, color=fink, bold=True, char_spacing=1, name=f"d2_g3_ft{fi}")
                add_text(sl, fx + fw - 2.05, fy + 0.19, 1.80, 0.32, fmetric,
                         size=11.5, color=fink, bold=True, align=PP_ALIGN.RIGHT,
                         font_name=FONT_MONO, name=f"d2_g3_fm{fi}")

        # Tab 03 (Magenta) Dashboard Monitor + Magnifying Glass
        elif open_i == 2:
            add_text(sl, ox + 0.52, 1.18, 5.8, 0.85, "03. Live Analytics",
                     size=38, color=WHITE, bold=True, name="d2_g2_h1")
            add_text(sl, ox + 0.52, 2.02, 5.2, 0.52,
                     "Tab 03 returned rightward while revealing the monitor inspection card.",
                     size=13.5, color=tabs[2]["sub_ink"], name="d2_g2_sub")

            # Clean vector monitor frame
            mx, my, mw, mh = ox + 1.05, 2.78, 5.95, 3.25
            mon = add_shape(sl, mx, my, mw, mh, MSO_SHAPE.ROUNDED_RECTANGLE,
                            fill=SLATE_900, line=WHITE, line_pt=4.0, radius=0.06, name="d2_g2_mon")
            add_outer_shadow(mon, blur_pt=18, dist_pt=6, alpha_pct=28, hex_color="000000", dir_deg=90)
            # Monitor stand
            add_shape(sl, mx + mw / 2 - 0.38, my + mh, 0.76, 0.42, MSO_SHAPE.RECTANGLE,
                      fill=RGBColor(0xF8, 0xD7, 0xE5), name="d2_g2_neck")
            add_shape(sl, mx + mw / 2 - 1.05, my + mh + 0.38, 2.10, 0.16, MSO_SHAPE.ROUNDED_RECTANGLE,
                      fill=WHITE, radius=0.5, name="d2_g2_stand")
            # Inside screen: 3 dots + 5 bars
            for di, dc in enumerate((RGBColor(0xFB, 0x71, 0x85), RGBColor(0xFA, 0xCC, 0x15), RGBColor(0x34, 0xD3, 0x99))):
                add_shape(sl, mx + 0.28 + di * 0.26, my + 0.26, 0.14, 0.14, MSO_SHAPE.OVAL,
                          fill=dc, name=f"d2_g2_dot{di}")
            add_text(sl, mx + 0.30, my + 0.62, 3.4, 0.36, "Quarterly Growth Signal",
                     size=13, color=WHITE, bold=True, name="d2_g2_mtitle")
            bar_hs = [0.72, 1.15, 0.96, 1.56, 1.92]
            bar_cs = [RGBColor(0x38, 0xBD, 0xF8), RGBColor(0xA7, 0x8B, 0xFA),
                      RGBColor(0xFB, 0xBF, 0x24), RGBColor(0x34, 0xD3, 0x99),
                      RGBColor(0xF4, 0x3F, 0x5E)]
            for bi, (bh, bc) in enumerate(zip(bar_hs, bar_cs)):
                add_shape(sl, mx + 0.52 + bi * 0.88, my + mh - 0.34 - bh, 0.56, bh,
                          MSO_SHAPE.ROUNDED_RECTANGLE, fill=bc, radius=0.14, name=f"d2_g2_b{bi}")

            # Overlapping crisp vector magnifying glass
            gx, gy = mx + 5.15, my + 1.10
            # Handle connected squarely into the gold lens rim (behind rim)
            add_shape(sl, gx + 0.44, gy + 0.78, 1.56, 0.28, MSO_SHAPE.ROUNDED_RECTANGLE,
                      fill=RGBColor(0xFB, 0xBF, 0x24), radius=0.5, rot_deg=44, name="d2_g2_ghandle")
            lens = add_shape(sl, gx - 0.88, gy - 0.88, 1.76, 1.76, MSO_SHAPE.OVAL,
                             fill=WHITE, alpha_pct=92, line=RGBColor(0xFB, 0xBF, 0x24),
                             line_pt=8.0, name="d2_g2_glens")
            add_outer_shadow(lens, blur_pt=14, dist_pt=4, alpha_pct=25, hex_color="000000", dir_deg=90)
            add_text(sl, gx - 0.72, gy - 0.32, 1.44, 0.44, "+42%",
                     size=24, color=tabs[2]["color"], bold=True, align=PP_ALIGN.CENTER,
                     name="d2_g2_gpct")
            add_text(sl, gx - 0.72, gy + 0.14, 1.44, 0.28, "LIFT",
                     size=9, color=SLATE_500, bold=True, align=PP_ALIGN.CENTER,
                     char_spacing=2, name="d2_g2_glbl")

        if s_idx == 0:
            inject_cut(sl, adv_ms=1400, fade_ms=250)
        else:
            inject_morph(sl, duration_ms=900, adv_ms=1400)


# ===========================================================================
# DEMO 3 (Slides 7-9): Interlocking Expandable Sliding Drawer Cards
# ===========================================================================
def build_demo3_sliding_drawers(prs: Presentation) -> None:
    """3 white drawers tucked cleanly behind right-rail colored pills via Z-order masking."""
    blank = prs.slide_layouts[6]
    studio_bg = RGBColor(0xF1, 0xF3, 0xF5)

    drawers = [
        dict(
            num="01", title="Research", color=RGBColor(0x00, 0xB8, 0xF4),
            desc="Field interviews, workflow audits, and telemetry synthesis distilled into sharp themes.",
            kpi="140+ Insights", sub_kpi="48 User Sessions",
            ico="compass",
        ),
        dict(
            num="02", title="Design", color=RGBColor(0xFF, 0x2A, 0xA8),
            desc="System tokens, motion choreography, and tactile component states prototyped live.",
            kpi="98% Reuse", sub_kpi="32 Patterns",
            ico="layers",
        ),
        dict(
            num="03", title="Deliver", color=RGBColor(0xF5, 0x9E, 0x0B),
            desc="Pixel-checked handoff, OOXML verification, and crisp executive deck publication.",
            kpi="0 Defects", sub_kpi="100% Verified",
            ico="rocket",
        ),
    ]

    pill_x = 8.48
    pill_w = 4.22
    pill_h = 1.40
    row_ys = [1.80, 3.55, 5.30]

    # Slide 7: All closed | Slide 8: #1 & #2 OPEN | Slide 9: #1 CLOSED, #2 & #3 OPEN
    open_states = [
        [False, False, False],
        [True,  True,  False],
        [False, True,  True],
    ]

    for s_idx, is_open_list in enumerate(open_states):
        sl = prs.slides.add_slide(blank)
        set_bg_solid(sl, studio_bg)

        # Crisp light studio header
        add_pill_label(sl, 0.72, 0.50, 2.75, 0.32, "DEMO 03 / Z-ORDER DRAWERS",
                       fill=SLATE_900, text_color=WHITE, size=8.2, name="!!d3_badge")
        add_text(sl, 0.70, 0.90, 7.6, 0.55, "Interlocking Sliding Drawer Cards",
                 size=29, color=SLATE_900, bold=True, name="!!d3_title")
        sub_msgs = [
            "State 1 of 3 — All white detail drawers sit masked behind their right-rail pills.",
            "State 2 of 3 — Drawers 01 & 02 glide smoothly out to the left from behind each pill.",
            "State 3 of 3 — Drawer 01 retracts back behind Pill 01 while Drawer 03 slides out.",
        ]
        add_text(sl, 0.72, 1.44, 7.6, 0.30, sub_msgs[s_idx],
                 size=11.5, color=SLATE_500, name="!!d3_sub")

        # Soft guide rail behind open drawer area on left
        add_shape(sl, 0.72, 1.80, 7.45, 4.90, MSO_SHAPE.ROUNDED_RECTANGLE,
                  fill=RGBColor(0xE6, 0xEA, 0xEE), line=RGBColor(0xD8, 0xDE, 0xE5),
                  line_pt=1.0, radius=0.04, name="!!d3_well")
        add_text(sl, 1.05, 3.92, 6.80, 0.60, "SELECT A PILL ON THE RIGHT TO SLIDE ITS DRAWER OPEN",
                 size=10, color=SLATE_400, bold=True, align=PP_ALIGN.CENTER,
                 anchor=MSO_ANCHOR.MIDDLE, font_name=FONT_MONO, char_spacing=1,
                 name="!!d3_hint")

        # Render drawers BEHIND pills (critical Z-order masking!)
        for i, d in enumerate(drawers):
            ry = row_ys[i]
            opened = is_open_list[i]
            dw = 7.72 if opened else 3.60
            dx = 0.78 if opened else (pill_x + 0.30)
            dy = ry + 0.10
            dh = pill_h - 0.20

            drw = add_shape(sl, dx, dy, dw, dh, MSO_SHAPE.ROUNDED_RECTANGLE,
                            fill=WHITE, line=RGBColor(0xE2, 0xE8, 0xF0), line_pt=1.0,
                            radius=0.14, name=f"!!d3_drawer{i}")
            add_outer_shadow(drw, blur_pt=14, dist_pt=4, alpha_pct=12, hex_color="0F172A", dir_deg=90)

            # Left accent strip inside drawer
            add_shape(sl, dx + 0.02, dy + 0.14, 0.11, dh - 0.28, MSO_SHAPE.ROUNDED_RECTANGLE,
                      fill=d["color"], radius=0.5, name=f"!!d3_dstrip{i}")
            add_text(sl, dx + 0.30, dy + 0.16, 4.45, 0.28,
                     f"{d['num']}  /  {d['title'].upper()} DETAILS",
                     size=9.5, color=d["color"], bold=True, char_spacing=1,
                     name=f"!!d3_dhead{i}")
            add_text(sl, dx + 0.30, dy + 0.44, 4.45, 0.62, d["desc"],
                     size=11, color=SLATE_600, line_spacing=1.25, name=f"!!d3_ddesc{i}")
            # KPI column inside drawer right edge (generous air left of pull tab)
            add_text(sl, dx + 5.05, dy + 0.28, 1.85, 0.36, d["kpi"],
                     size=16, color=SLATE_900, bold=True, align=PP_ALIGN.RIGHT,
                     name=f"!!d3_dkpi{i}")
            add_text(sl, dx + 5.05, dy + 0.66, 1.85, 0.28, d["sub_kpi"],
                     size=9, color=SLATE_400, bold=True, align=PP_ALIGN.RIGHT,
                     font_name=FONT_MONO, name=f"!!d3_dskpi{i}")

        # Opaque masking rail directly behind right-side pills (ensures ZERO text bleed when closed!)
        add_shape(sl, pill_x + 0.10, 1.65, 4.75, 5.25, MSO_SHAPE.RECTANGLE,
                  fill=studio_bg, name="!!d3_mask")

        # Draw the 3 bold right-rail pills ON TOP of drawers
        for i, d in enumerate(drawers):
            ry = row_ys[i]
            opened = is_open_list[i]

            # Interlocking numbered tab peeking off left side of pill
            tab = add_shape(sl, pill_x - 0.34, ry + 0.41, 0.62, 0.58,
                            MSO_SHAPE.ROUNDED_RECTANGLE, fill=SLATE_900 if opened else WHITE,
                            line=d["color"], line_pt=2.0, radius=0.35, name=f"!!d3_tab{i}")
            add_text(sl, pill_x - 0.34, ry + 0.41, 0.52, 0.58, "−" if opened else "+",
                     size=17, color=WHITE if opened else d["color"], bold=True,
                     align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, name=f"!!d3_tsym{i}")

            pill = add_shape(sl, pill_x, ry, pill_w, pill_h, MSO_SHAPE.ROUNDED_RECTANGLE,
                             fill=d["color"], radius=0.28, name=f"!!d3_pill{i}")
            add_outer_shadow(pill, blur_pt=14, dist_pt=5, alpha_pct=22, hex_color="0F172A", dir_deg=90)

            # White circular icon badge
            add_shape(sl, pill_x + 0.34, ry + 0.32, 0.76, 0.76, MSO_SHAPE.OVAL,
                      fill=WHITE, name=f"!!d3_pbadge{i}")
            add_oval_icon_glyph(sl, pill_x + 0.72, ry + 0.70, d["ico"], d["color"],
                                size=0.36, prefix=f"!!d3_pico{i}")

            add_text(sl, pill_x + 1.28, ry + 0.24, 2.55, 0.32, f"STAGE {d['num']}",
                     size=9.5, color=WHITE, bold=True, font_name=FONT_MONO,
                     char_spacing=1, name=f"!!d3_pnum{i}")
            add_text(sl, pill_x + 1.28, ry + 0.54, 2.55, 0.52, d["title"],
                     size=24, color=WHITE, bold=True, name=f"!!d3_ptit{i}")
            add_text(sl, pill_x + 3.45, ry + 0.48, 0.58, 0.42, "OPEN" if opened else "PULL",
                     size=7.5, color=WHITE, bold=True, align=PP_ALIGN.RIGHT,
                     font_name=FONT_MONO, name=f"!!d3_pstat{i}")

        add_scene_tag(sl, "Z-ORDER MASKING  |  NO CLIPPING REQUIRED  |  MORPH 0.85S",
                      x=0.72, y=7.02, color=SLATE_500)

        if s_idx == 0:
            inject_cut(sl, adv_ms=1400, fade_ms=250)
        else:
            inject_morph(sl, duration_ms=850, adv_ms=1400)


# ===========================================================================
# DEMO 4 (Slides 10-12): 3D Perspective Orbiting Circular Agenda
# ===========================================================================
def build_demo4_orbit_carousel(prs: Presentation) -> None:
    """5 blue medallions orbiting clockwise along a 3D perspective ellipse."""
    blank = prs.slide_layouts[6]
    bg_gray = RGBColor(0xEA, 0xEC, 0xEF)
    blue_main = RGBColor(0x1D, 0x70, 0xB8)
    blue_deep = RGBColor(0x0F, 0x4C, 0x81)
    blue_rear = RGBColor(0x7C, 0xB2, 0xE2)

    nodes = [
        dict(num="I",   title="TOPIC I — STRATEGY",  sub="Aligning narrative goals with clear executive milestones.", ico="compass"),
        dict(num="II",  title="TOPIC II — MOTION",   sub="Choreographing smooth 3D orbital depth without clutter.",  ico="layers"),
        dict(num="III", title="TOPIC III — DATA",    sub="Turning dense metrics into visual hero moments.",          ico="chart"),
        dict(num="IV",  title="TOPIC IV — IMPACT",   sub="Spotlight focus scales smoothly as items glide forward.",  ico="bolt"),
        dict(num="V",   title="TOPIC V — LAUNCH",    sub="Consistent visual rhythm from opening to final takeaway.", ico="star"),
    ]

    # Perspective ellipse track parameters (centered slightly higher so front medallion clears callout!)
    ecx, ecy = 6.666, 3.22
    rx, ry = 4.65, 1.02

    # 5 orbital slots clockwise from front-bottom spotlight (90 deg = South/front)
    slot_angles = [90.0, 162.0, 234.0, 306.0, 18.0]
    slot_diams  = [2.10, 1.32,  0.84,  0.84,  1.32]
    slot_depth_order = [2, 3, 1, 4, 0]  # draw rear first -> front spotlight last!

    for step in range(3):
        sl = prs.slides.add_slide(blank)
        set_bg_solid(sl, bg_gray)

        # Angled architectural top-left ribbon
        add_shape(sl, -0.55, -0.25, 4.95, 1.48, MSO_SHAPE.PARALLELOGRAM,
                  fill=blue_deep, rot_deg=-4, name="!!d4_ribbon_back")
        add_shape(sl, -0.35, -0.20, 4.35, 1.24, MSO_SHAPE.PARALLELOGRAM,
                  fill=blue_main, rot_deg=-4, name="!!d4_ribbon_front")
        add_text(sl, 0.42, 0.24, 3.60, 0.62, "AGENDA",
                 size=32, color=WHITE, bold=True, char_spacing=3, name="!!d4_agenda_lbl")
        add_text(sl, 4.72, 0.36, 7.80, 0.38,
                 f"DEMO 04 / 3D PERSPECTIVE ORBIT  —  STEP {step + 1} OF 3  (MORPH 1.0S)",
                 size=10, color=SLATE_500, bold=True, font_name=FONT_MONO,
                 align=PP_ALIGN.RIGHT, name="!!d4_meta")

        # Ambient studio ground shadow under ellipse
        sh_oval = add_shape(sl, ecx - 4.7, 4.72, 9.4, 0.44, MSO_SHAPE.OVAL,
                            fill=RGBColor(0xCB, 0xD5, 0xE1), alpha_pct=45, name="!!d4_floor_sh")
        add_soft_edge(sh_oval, rad_pt=18)

        # Tilted ellipse orbit track ring
        track = add_shape(sl, ecx - rx, ecy - ry, 2 * rx, 2 * ry, MSO_SHAPE.OVAL,
                          fill=None, line=RGBColor(0xB8, 0xC4, 0xD0), line_pt=2.5,
                          name="!!d4_track")
        # Subtle inner concentric track hairline
        add_shape(sl, ecx - rx * 0.88, ecy - ry * 0.88, 2 * rx * 0.88, 2 * ry * 0.88,
                  MSO_SHAPE.OVAL, fill=None, line=WHITE, line_pt=1.2,
                  line_alpha_pct=85, name="!!d4_track_in")

        # Compute each node's current slot on the ellipse (clockwise orbit!)
        node_to_slot = {i: (i + step) % 5 for i in range(5)}
        slot_to_node = {v: k for k, v in node_to_slot.items()}

        # Draw medallions strictly back -> front so foreground always overlaps cleanly
        for slot in slot_depth_order:
            ni = slot_to_node[slot]
            nd = nodes[ni]
            ang = slot_angles[slot]
            rad = math.radians(ang)
            mx = ecx + math.cos(rad) * rx
            my = ecy + math.sin(rad) * ry
            diam = slot_diams[slot]
            is_front = (slot == 0)
            is_rear = slot in (2, 3)

            ring_clr = blue_main if is_front else (blue_rear if is_rear else RGBColor(0x3B, 0x82, 0xC4))
            outer = add_shape(sl, mx - diam / 2, my - diam / 2, diam, diam,
                              MSO_SHAPE.OVAL, fill=ring_clr, name=f"!!d4_mring{ni}")
            if is_front:
                add_outer_shadow(outer, blur_pt=22, dist_pt=8, alpha_pct=30,
                                 hex_color="0F172A", dir_deg=90)
            elif not is_rear:
                add_outer_shadow(outer, blur_pt=12, dist_pt=4, alpha_pct=20,
                                 hex_color="0F172A", dir_deg=90)

            in_d = diam * 0.78
            add_shape(sl, mx - in_d / 2, my - in_d / 2, in_d, in_d,
                      MSO_SHAPE.OVAL, fill=WHITE, alpha_pct=90 if is_rear else 100,
                      name=f"!!d4_minn{ni}")
            add_oval_icon_glyph(sl, mx, my - diam * 0.08, nd["ico"],
                                ring_clr, size=diam * 0.34, prefix=f"!!d4_mico{ni}")
            add_text(sl, mx - diam * 0.35, my + diam * 0.14, diam * 0.70, diam * 0.22,
                     nd["num"], size=13 if is_front else (9.5 if not is_rear else 7.5),
                     color=ring_clr, bold=True, align=PP_ALIGN.CENTER,
                     anchor=MSO_ANCHOR.MIDDLE, name=f"!!d4_mnum{ni}")

        # Spotlight callout below front medallion (clean gap under medallion rim)
        front_ni = slot_to_node[0]
        front_nd = nodes[front_ni]
        card = add_shape(sl, ecx - 3.35, 5.66, 6.70, 1.18, MSO_SHAPE.ROUNDED_RECTANGLE,
                         fill=WHITE, line=RGBColor(0xD8, 0xE0, 0xE8), line_pt=1.0,
                         radius=0.18, name="!!d4_callout")
        add_outer_shadow(card, blur_pt=14, dist_pt=4, alpha_pct=10, hex_color="0F172A", dir_deg=90)
        add_pill_label(sl, ecx - 0.85, 5.49, 1.70, 0.30, f"SPOTLIGHT {front_nd['num']}",
                       fill=blue_main, text_color=WHITE, size=8.2, name="!!d4_spot_pill")
        add_text(sl, ecx - 3.05, 5.84, 6.10, 0.42, front_nd["title"],
                 size=22, color=blue_deep, bold=True, align=PP_ALIGN.CENTER,
                 char_spacing=1, name="!!d4_topic_h")
        add_text(sl, ecx - 3.05, 6.26, 6.10, 0.40, front_nd["sub"],
                 size=12.5, color=SLATE_600, align=PP_ALIGN.CENTER,
                 name="!!d4_topic_sub")

        add_scene_tag(sl, "ELLIPSE MATH: X=CX+RX*COS(T)  Y=CY+RY*SIN(T)",
                      x=0.42, y=7.06, color=SLATE_500)

        if step == 0:
            inject_cut(sl, adv_ms=1400, fade_ms=250)
        else:
            inject_morph(sl, duration_ms=1000, adv_ms=1400)


# ===========================================================================
# DEMO 5 (Slides 13-14): Neumorphic Soft-UI Elevated <-> Inset Motion
# ===========================================================================
def build_demo5_neumorphic_motion(prs: Presentation) -> None:
    """Monochrome #ECEFF1 sculpted discs with true dual opposite soft shadows."""
    blank = prs.slide_layouts[6]
    base = RGBColor(0xEC, 0xEF, 0xF1)
    base_inset = RGBColor(0xE2, 0xE7, 0xEA)
    magenta = RGBColor(0xE1, 0x1D, 0x74)

    items = [
        ("1", "PLAN",    "Scope & arc",      "compass"),
        ("2", "BUILD",   "Modular UI",       "grid"),
        ("3", "ANIMATE", "Fluid Morph",      "bolt"),
        ("4", "VERIFY",  "Visual QA",        "shield"),
        ("5", "SHIP",    "Ready deck",       "star"),
    ]

    xs = [1.85, 4.26, 6.666, 9.07, 11.48]
    diam = 1.78

    # Slide 13: [Elevated, Inset, Elevated, Inset, Elevated]
    # Slide 14: [Inset, Elevated, Inset, Elevated, Inset] + gentle vertical glide
    configs = [
        [True, False, True, False, True],
        [False, True, False, True, False],
    ]

    for s_idx, elevated_flags in enumerate(configs):
        sl = prs.slides.add_slide(blank)
        set_bg_solid(sl, base)

        add_pill_label(sl, 0.72, 0.56, 2.95, 0.32, "DEMO 05 / NEUMORPHIC SOFT-UI",
                       fill=magenta, text_color=WHITE, size=8.2, name="!!d5_badge")
        add_text(sl, 0.70, 0.98, 10.5, 0.62, "Elevated  ↔  Inset  Soft-UI Motion",
                 size=32, color=SLATE_800, bold=True, name="!!d5_title")
        add_text(sl, 0.72, 1.62, 10.5, 0.36,
                 "Dual opposite shadows (white top-left highlight + cool gray bottom-right drop) transition smoothly into recessed inner sockets.",
                 size=12.5, color=SLATE_500, name="!!d5_sub")

        # Horizontal connecting recessed groove bar across middle
        groove = add_shape(sl, 1.25, 3.84, 10.83, 0.16, MSO_SHAPE.ROUNDED_RECTANGLE,
                           fill=RGBColor(0xE0, 0xE5, 0xE9), radius=0.5, name="!!d5_groove")
        add_inner_shadow(groove, blur_pt=5, dist_pt=2, alpha_pct=35, hex_color="90A4AE", dir_deg=45)

        for i, (num, title, sub, ico) in enumerate(items):
            elev = elevated_flags[i]
            cx = xs[i]
            cy = 3.60 if elev else 4.24

            # Dual opposite shadow trick for Elevated:
            # Back layer A casts crisp WHITE highlight top-left (dir=225)
            # Back layer B casts cool gray shadow bottom-right (dir=45)
            hi = add_shape(sl, cx - diam / 2, cy - diam / 2, diam, diam,
                           MSO_SHAPE.OVAL, fill=base,
                           alpha_pct=100 if elev else 0, name=f"!!d5_hi{i}")
            if elev:
                add_outer_shadow(hi, blur_pt=18, dist_pt=9, alpha_pct=92,
                                 hex_color="FFFFFF", dir_deg=225)
            else:
                # Subtle rim glow ring underneath inset socket
                add_outer_shadow(hi, blur_pt=6, dist_pt=3, alpha_pct=70,
                                 hex_color="FFFFFF", dir_deg=45)

            sh_disc = add_shape(sl, cx - diam / 2, cy - diam / 2, diam, diam,
                                MSO_SHAPE.OVAL, fill=base if elev else base_inset,
                                line=WHITE if elev else RGBColor(0xD3, 0xDA, 0xE0),
                                line_pt=1.0, line_alpha_pct=75 if elev else 100,
                                name=f"!!d5_disc{i}")
            if elev:
                add_outer_shadow(sh_disc, blur_pt=20, dist_pt=10, alpha_pct=48,
                                 hex_color="90A4AE", dir_deg=45)
            else:
                add_inner_shadow(sh_disc, blur_pt=16, dist_pt=8, alpha_pct=58,
                                 hex_color="78909C", dir_deg=45)

            # Inner tactile ring inside inset state for unmistakable depth contrast
            add_shape(sl, cx - diam * 0.36, cy - diam * 0.36, diam * 0.72, diam * 0.72,
                      MSO_SHAPE.OVAL, fill=None,
                      line=magenta if not elev else RGBColor(0xCF, 0xD8, 0xDC),
                      line_pt=1.6 if not elev else 0.75,
                      line_alpha_pct=55 if not elev else 40,
                      name=f"!!d5_ring{i}")

            add_oval_icon_glyph(sl, cx, cy - 0.04, ico,
                                magenta if elev else SLATE_600,
                                size=0.52, prefix=f"!!d5_ico{i}")

            # Magenta numbered pill perched on top rim
            pill = add_pill_label(sl, cx - 0.28, cy - diam / 2 - 0.14, 0.56, 0.36,
                                  num, fill=magenta if elev else SLATE_800,
                                  text_color=WHITE, size=11, name=f"!!d5_pill{i}")
            add_outer_shadow(pill, blur_pt=8, dist_pt=3, alpha_pct=25,
                             hex_color="0F172A", dir_deg=90)

            # State badge pill + caption neatly aligned along bottom row
            add_pill_label(sl, cx - 0.62, 5.62, 1.24, 0.30,
                           "ELEVATED" if elev else "INSET",
                           fill=magenta if elev else RGBColor(0xD5, 0xDC, 0xE2),
                           text_color=WHITE if elev else SLATE_600,
                           size=8, char_spacing=1, name=f"!!d5_st{i}")
            add_text(sl, cx - 0.90, 6.02, 1.80, 0.34, title,
                     size=13, color=SLATE_800, bold=True, align=PP_ALIGN.CENTER,
                     char_spacing=1, name=f"!!d5_lbl{i}")
            add_text(sl, cx - 0.90, 6.34, 1.80, 0.28, sub,
                     size=10, color=SLATE_500, align=PP_ALIGN.CENTER,
                     name=f"!!d5_dsub{i}")

        add_scene_tag(sl, "SAME-BASE #ECEFF1  |  DUAL SHADOWS + INNERSHDW  |  MORPH 0.95S",
                      x=0.72, y=7.02, color=SLATE_500)

        if s_idx == 0:
            inject_cut(sl, adv_ms=1400, fade_ms=250)
        else:
            inject_morph(sl, duration_ms=950, adv_ms=1400)


# ===========================================================================
# DEMO 6 (Slides 15-17): Hanging Pendulum Cards with Floor Reflections
# ===========================================================================
def build_demo6_hanging_frames(prs: Presentation) -> None:
    """Crisp white gallery wall with metallic top rail, pins 1..5, strings, tags & reflections."""
    blank = prs.slide_layouts[6]

    cards = [
        ("1", "HOOK",    "0.3s", "Stop scroll",  RGBColor(0xE6, 0x39, 0x46), "bolt"),
        ("2", "CLARITY", "1 idea", "Per slide",  RGBColor(0x1D, 0x70, 0xB8), "compass"),
        ("3", "RHYTHM",  "0.95s", "Ease curve",  RGBColor(0x0F, 0x9D, 0x58), "layers"),
        ("4", "DEPTH",   "3D Z", "Layer stack",  RGBColor(0xD8, 0x25, 0x6A), "grid"),
        ("5", "IMPACT",  "100%", "Recall rate",  RGBColor(0xF5, 0x9E, 0x0B), "star"),
    ]

    xs = [1.85, 4.26, 6.666, 9.07, 11.48]
    rail_y = 1.24
    card_w, card_h = 1.88, 2.02
    floor_y = 5.95

    # String drop lengths + subtle pendulum swing tilt angle per slide
    heights_and_tilts = [
        # Slide 15: retracted high near rail
        [(0.34, 0.0), (0.34, 0.0), (0.34, 0.0), (0.34, 0.0), (0.34, 0.0)],
        # Slide 16: staggered pendulum drop!
        [(1.72, -3.0), (0.86, 2.5), (2.28, -2.0), (1.28, 3.0), (1.96, -2.5)],
        # Slide 17: alternating swing/retract return!
        [(0.96, 2.8), (2.06, -2.8), (1.02, 2.2), (2.22, -2.2), (0.88, 2.5)],
    ]

    subtitles = [
        "Stage 1 of 3 — All 5 rounded cards start retracted high along the brushed steel rail.",
        "Stage 2 of 3 — Strings extend to staggered pendulum heights with live floor reflections.",
        "Stage 3 of 3 — Alternating cards swing and retract into an opposing wave rhythm.",
    ]

    for s_idx, state in enumerate(heights_and_tilts):
        sl = prs.slides.add_slide(blank)
        set_bg_solid(sl, WHITE)

        # Ultra-subtle floor reflection plane gradient near bottom
        add_shape(sl, 0, floor_y, SLIDE_W_IN, SLIDE_H_IN - floor_y, MSO_SHAPE.RECTANGLE,
                  fill=RGBColor(0xF4, 0xF6, 0xF8), name="!!d6_floor")
        add_shape(sl, 0, floor_y, SLIDE_W_IN, 0.015, MSO_SHAPE.RECTANGLE,
                  fill=RGBColor(0xE2, 0xE8, 0xF0), name="!!d6_horizon")

        # Editorial header
        add_text(sl, 0.65, 0.30, 5.5, 0.38, "HANGING PENDULUM CARDS",
                 size=17, color=SLATE_900, bold=True, char_spacing=2, name="!!d6_title")
        add_text(sl, 6.20, 0.36, 6.50, 0.30, subtitles[s_idx],
                 size=10.5, color=SLATE_500, align=PP_ALIGN.RIGHT, name="!!d6_sub")

        # Horizontal metallic top rail
        rail = add_shape(sl, 0.72, rail_y, 11.89, 0.14, MSO_SHAPE.ROUNDED_RECTANGLE,
                         fill=SLATE_300, radius=0.5, name="!!d6_rail")
        set_linear_gradient(rail, RGBColor(0xE2, 0xE8, 0xF0), RGBColor(0x94, 0xA3, 0xB8),
                            angle_deg=90.0)
        add_outer_shadow(rail, blur_pt=6, dist_pt=2, alpha_pct=18, hex_color="0F172A", dir_deg=90)
        # End caps
        for ei, ex in enumerate((0.64, 12.56)):
            add_shape(sl, ex, rail_y - 0.06, 0.16, 0.26, MSO_SHAPE.ROUNDED_RECTANGLE,
                      fill=SLATE_600, radius=0.35, name=f"!!d6_cap{ei}")

        # Draw each hanging string, card, floor reflection, and top pin
        for i, (num, title, kpi, cap, clr, ico) in enumerate(cards):
            cx = xs[i]
            str_len, tilt = state[i]
            card_top = rail_y + 0.12 + str_len
            card_cy = card_top + card_h / 2.0

            # Vertical string
            add_shape(sl, cx - 0.014, rail_y + 0.10, 0.028, str_len + 0.18,
                      MSO_SHAPE.RECTANGLE, fill=RGBColor(0x94, 0xA3, 0xB8),
                      name=f"!!d6_str{i}")

            # Floor reflection (brighter & closer when card drops nearer the floor!)
            dist_to_floor = max(0.0, floor_y - (card_top + card_h))
            refl_alpha = int(max(7, min(26, 28 - dist_to_floor * 7.5)))
            refl_h = max(0.32, 0.92 - dist_to_floor * 0.18)
            refl_y = floor_y + 0.08 + dist_to_floor * 0.08
            refl = add_shape(sl, cx - card_w / 2, refl_y, card_w, refl_h,
                             MSO_SHAPE.ROUNDED_RECTANGLE, fill=clr,
                             alpha_pct=refl_alpha, radius=0.14, name=f"!!d6_refl{i}")
            add_soft_edge(refl, rad_pt=5)

            # Vibrant rounded-square hanging card
            hcard = add_shape(sl, cx - card_w / 2, card_cy - card_h / 2, card_w, card_h,
                              MSO_SHAPE.ROUNDED_RECTANGLE, fill=clr, radius=0.16,
                              rot_deg=tilt, name=f"!!d6_card{i}")
            add_outer_shadow(hcard, blur_pt=16, dist_pt=6, alpha_pct=22,
                             hex_color="0F172A", dir_deg=90)
            # Punch hole grommet at top center of card
            add_shape(sl, cx - 0.09, card_top + 0.12, 0.18, 0.18,
                      MSO_SHAPE.OVAL, fill=WHITE, name=f"!!d6_hole{i}")
            add_oval_icon_glyph(sl, cx, card_cy - 0.36, ico, WHITE,
                                size=0.40, prefix=f"!!d6_ico{i}")
            add_text(sl, cx - 0.80, card_cy - 0.04, 1.60, 0.44, kpi,
                     size=22, color=WHITE, bold=True, align=PP_ALIGN.CENTER,
                     name=f"!!d6_kpi{i}")
            add_text(sl, cx - 0.80, card_cy + 0.36, 1.60, 0.28, title,
                     size=10, color=WHITE, bold=True, align=PP_ALIGN.CENTER,
                     char_spacing=2, name=f"!!d6_lbl{i}")
            add_text(sl, cx - 0.80, card_cy + 0.62, 1.60, 0.24, cap,
                     size=8.8, color=WHITE, align=PP_ALIGN.CENTER, name=f"!!d6_captxt{i}")

            # Colored mounting pin perched right on top rail (drawn on top!)
            pin = add_shape(sl, cx - 0.22, rail_y - 0.15, 0.44, 0.44,
                            MSO_SHAPE.OVAL, fill=clr, line=WHITE, line_pt=2.2,
                            name=f"!!d6_pin{i}")
            add_outer_shadow(pin, blur_pt=6, dist_pt=2, alpha_pct=20,
                             hex_color="0F172A", dir_deg=90)
            add_text(sl, cx - 0.22, rail_y - 0.15, 0.44, 0.44, num,
                     size=11, color=WHITE, bold=True, align=PP_ALIGN.CENTER,
                     anchor=MSO_ANCHOR.MIDDLE, name=f"!!d6_pnum{i}")

        add_scene_tag(sl, "STAGGERED STRINGS + FLOOR REFLECTIONS  |  MORPH 0.95S",
                      x=0.65, y=7.06, color=SLATE_500)

        if s_idx == 0:
            inject_cut(sl, adv_ms=1400, fade_ms=250)
        else:
            inject_morph(sl, duration_ms=950, adv_ms=1400)


# ===========================================================================
# DEMO 7 (Slides 18-19): Segmented Speedometer Ratio Gauges
# ===========================================================================
def build_demo7_ratio_gauges(prs: Presentation) -> None:
    """Editorial slate-charcoal #121418 studio with 3 segmented 180° arcs & counterweight needles."""
    blank = prs.slide_layouts[6]
    charcoal = RGBColor(0x12, 0x14, 0x18)
    muted_seg = RGBColor(0x27, 0x2B, 0x33)
    hairline = RGBColor(0x2D, 0x33, 0x3E)

    gauges = [
        dict(label="CONVERSION",  target_pct=85, color=RGBColor(0xE6, 0x39, 0x46), sub="Funnel completion"),
        dict(label="EFFICIENCY",  target_pct=50, color=RGBColor(0x10, 0xB9, 0x81), sub="Cycle time ratio"),
        dict(label="RETENTION",   target_pct=72, color=RGBColor(0xF5, 0x9E, 0x0B), sub="12-month renewal"),
    ]

    g_xs = [2.62, 6.666, 10.71]
    g_cy = 4.58
    outer_r = 1.66
    thick_ratio = 0.165  # ring thickness

    for s_idx, is_final in enumerate([False, True]):
        sl = prs.slides.add_slide(blank)
        set_bg_solid(sl, charcoal)

        # Clean editorial masthead & hairline rule (NOT SaaS boxes!)
        add_text(sl, 0.72, 0.56, 8.8, 0.28, "DEMO 07  /  PRECISION INSTRUMENT GAUGES",
                 size=9, color=SLATE_400, bold=True, font_name=FONT_MONO,
                 char_spacing=2, name="!!d7_eye")
        add_text(sl, 0.70, 0.88, 9.5, 0.60, "Performance Ratio Gauges",
                 size=34, color=WHITE, bold=True, name="!!d7_title")
        add_text(sl, 9.20, 1.04, 3.45, 0.36,
                 "0% CALIBRATION" if not is_final else "LIVE READOUT — MORPH 1.0S",
                 size=9.5, color=RGBColor(0xF5, 0x9E, 0x0B) if is_final else SLATE_400,
                 bold=True, align=PP_ALIGN.RIGHT, font_name=FONT_MONO,
                 char_spacing=1, name="!!d7_status")
        add_shape(sl, 0.72, 1.66, 11.89, 0.014, MSO_SHAPE.RECTANGLE,
                  fill=hairline, name="!!d7_rule")

        # Vertical hairline dividers between gauges
        for dx in (4.64, 8.69):
            add_shape(sl, dx, 2.25, 0.012, 3.95, MSO_SHAPE.RECTANGLE,
                      fill=hairline, name=f"!!d7_div{int(dx)}")

        for gi, g in enumerate(gauges):
            cx = g_xs[gi]
            pct = g["target_pct"] if is_final else 0

            # 6 discrete 180-degree arc segments spanning West (180°) -> North (270°) -> East (360°/0°)
            seg_span = 26.5
            seg_gap = 4.2
            for si in range(6):
                start_deg = 180.0 + si * (seg_span + seg_gap)
                end_deg = start_deg + seg_span
                seg_threshold = (si + 0.5) * (100.0 / 6.0)
                lit = is_final and (pct >= seg_threshold - 2.0)
                clr = g["color"] if lit else muted_seg
                wedge = add_block_arc_xml(sl, cx, g_cy, outer_r,
                                          start_deg=start_deg, end_deg=end_deg,
                                          thickness_ratio=thick_ratio,
                                          fill=clr, name=f"!!d7_g{gi}_s{si}",
                                          alpha_pct=100 if lit else 90)
                if lit:
                    spPr = wedge.find(f"{{{P_NS}}}spPr")
                    eff = spPr.find(f"{{{A_NS}}}effectLst")
                    gl = etree.SubElement(eff, f"{{{A_NS}}}glow")
                    gl.set("rad", str(int(6 * EMU_PER_PT)))
                    sc = etree.SubElement(gl, f"{{{A_NS}}}srgbClr")
                    sc.set("val", rgb_hex(g["color"]))
                    sa = etree.SubElement(sc, f"{{{A_NS}}}alpha")
                    sa.set("val", "28000")

            # Subtle inner dial tick ring
            add_block_arc_xml(sl, cx, g_cy, outer_r - 0.62,
                              start_deg=180.0, end_deg=0.0,
                              thickness_ratio=0.015,
                              fill=hairline, name=f"!!d7_g{gi}_inarc")

            # 0% and 100% micro labels
            add_text(sl, cx - outer_r - 0.14, g_cy + 0.08, 0.52, 0.24, "0%",
                     size=8.5, color=SLATE_500, font_name=FONT_MONO,
                     align=PP_ALIGN.CENTER, name=f"!!d7_g{gi}_z")
            add_text(sl, cx + outer_r - 0.38, g_cy + 0.08, 0.56, 0.24, "100%",
                     size=8.5, color=SLATE_500, font_name=FONT_MONO,
                     align=PP_ALIGN.CENTER, name=f"!!d7_g{gi}_h")

            # COUNTERWEIGHT-PIVOTED NEEDLE TRICK:
            # Built as a symmetric horizontal bar centered strictly on (cx, g_cy).
            # Left half = visible pointed colored needle; Right half = INVISIBLE counterweight!
            # Rotating the shape by `pct/100 * 180°` sweeps around (cx, g_cy) with ZERO wobble!
            needle_len = 2.66  # half = 1.33" pointing left at rot=0°
            rot_deg = (pct / 100.0) * 180.0

            # Outer symmetric transparent bounding bar? Instead, PowerPoint rotates each shape
            # around its own center! So we place a full-diameter horizontal custom triangle+counterweight
            # path inside `<a:custGeom>` whose centroid/bbox center IS strictly (cx, g_cy)!
            # Left tip at x=0, hub at x=500, invisible counterweight ends at x=1000!
            needle_cmds = [
                ("M", 0, 500),
                ("L", 500, 442),
                ("L", 500, 558),
                ("Z",),
            ]
            # Use a single polygon extending from 0 to 1000 with tiny tail so bbox = [0..1000], center = 500!
            # Using zero-height hairline on right keeps right tail practically invisible!
            n_sp = add_custom_bezier_shape(
                sl, cx - needle_len / 2.0, g_cy - 0.095, needle_len, 0.19,
                1000, 1000,
                [
                    ("M", 0, 500),
                    ("L", 500, 180),
                    ("L", 522, 500),
                    ("L", 1000, 500),
                    ("L", 522, 500),
                    ("L", 500, 820),
                    ("Z",),
                ],
                fill=g["color"], name=f"!!d7_needle{gi}"
            )
            xfrm = n_sp.find(f"{{{P_NS}}}spPr/{{{A_NS}}}xfrm")
            xfrm.set("rot", _pos_angle(rot_deg))

            # Center metallic pivot hub (drawn above needle!)
            hub = add_shape(sl, cx - 0.20, g_cy - 0.20, 0.40, 0.40,
                            MSO_SHAPE.OVAL, fill=charcoal, line=g["color"], line_pt=3.2,
                            name=f"!!d7_hub{gi}")
            add_outer_shadow(hub, blur_pt=10, dist_pt=2, alpha_pct=50,
                             hex_color="000000", dir_deg=90)
            add_shape(sl, cx - 0.07, g_cy - 0.07, 0.14, 0.14,
                      MSO_SHAPE.OVAL, fill=WHITE, name=f"!!d7_hdot{gi}")

            # Tabular KPI readout below hub
            add_text(sl, cx - 1.35, g_cy + 0.44, 2.70, 0.72, f"{pct}%",
                     size=44, color=WHITE if is_final else SLATE_500, bold=True,
                     align=PP_ALIGN.CENTER, font_name=FONT_UI,
                     name=f"!!d7_kpi{gi}")
            add_text(sl, cx - 1.35, g_cy + 1.18, 2.70, 0.30, g["label"],
                     size=11.5, color=g["color"], bold=True, align=PP_ALIGN.CENTER,
                     char_spacing=2, name=f"!!d7_lbl{gi}")
            add_text(sl, cx - 1.35, g_cy + 1.48, 2.70, 0.28, g["sub"],
                     size=10, color=SLATE_400, align=PP_ALIGN.CENTER,
                     name=f"!!d7_sub{gi}")

        add_shape(sl, 0.72, 6.72, 11.89, 0.012, MSO_SHAPE.RECTANGLE,
                  fill=hairline, name="!!d7_brule")
        add_scene_tag(sl, "COUNTERWEIGHT PIVOT TRICK  |  ST_PositiveFixedAngle BLOCKARC  |  MORPH 1.0S",
                      x=0.72, y=6.92, color=SLATE_400)

        if s_idx == 0:
            inject_cut(sl, adv_ms=1400, fade_ms=250)
        else:
            inject_morph(sl, duration_ms=1000, adv_ms=1400)


# ===========================================================================
# DEMO 8 (Slides 20-22): 3D Glass Liquid Tubes & 3D Editorial Flipping Cards
# ===========================================================================
def build_demo8_tubes_and_flip(prs: Presentation) -> None:
    blank = prs.slide_layouts[6]

    # --- Slides 20-21: 3D Glass Liquid Tubes ---
    tubes = [
        ("Q1", "GOLD",    85, RGBColor(0xF5, 0x9E, 0x0B), RGBColor(0xFC, 0xD3, 0x4D)),
        ("Q2", "CRIMSON", 70, RGBColor(0xE1, 0x1D, 0x48), RGBColor(0xFB, 0x71, 0x85)),
        ("Q3", "COBALT",  60, RGBColor(0x25, 0x63, 0xEB), RGBColor(0x60, 0xA5, 0xFA)),
        ("Q4", "EMERALD", 45, RGBColor(0x10, 0xB9, 0x81), RGBColor(0x6E, 0xE7, 0xB7)),
        ("Q5", "VIOLET",  90, RGBColor(0x7C, 0x3A, 0xED), RGBColor(0xC4, 0xB5, 0xFD)),
    ]

    xs = [1.98, 4.32, 6.666, 9.01, 11.35]
    tube_w = 1.12
    tube_h = 3.72
    tube_top = 2.02
    tube_bot = tube_top + tube_h
    oval_h = 0.28

    for s_idx, is_filled in enumerate([False, True]):
        sl = prs.slides.add_slide(blank)
        set_bg_gradient(sl, RGBColor(0xEE, 0xF2, 0xF6), RGBColor(0xCB, 0xD5, 0xE1), angle_deg=90.0)

        # Studio horizon plane
        add_shape(sl, 0, 5.82, SLIDE_W_IN, 1.68, MSO_SHAPE.RECTANGLE,
                  fill=RGBColor(0xD8, 0xE0, 0xE8), name="!!d8_floor")

        add_pill_label(sl, 0.72, 0.44, 2.85, 0.32, "DEMO 08 / 3D GLASS TUBES",
                       fill=RGBColor(0x0F, 0x76, 0x6E), text_color=WHITE, size=8.2,
                       name="!!d8_badge")
        add_text(sl, 0.70, 0.84, 8.8, 0.56, "3D Translucent Liquid Cylinders",
                 size=30, color=SLATE_900, bold=True, name="!!d8_title")
        add_text(sl, 9.20, 0.98, 3.45, 0.32,
                 "BASELINE 12%" if not is_filled else "TARGET LEVELS — MORPH 1.0S",
                 size=9.5, color=RGBColor(0x0F, 0x76, 0x6E), bold=True,
                 align=PP_ALIGN.RIGHT, font_name=FONT_MONO, name="!!d8_state")

        for i, (q_lbl, c_name, target_pct, col, col_hi) in enumerate(tubes):
            cx = xs[i]
            pct = target_pct if is_filled else 12
            liq_h = max(0.32, (tube_h - 0.14) * (pct / 100.0))
            liq_top = tube_bot - liq_h

            # Soft studio floor shadow under pedestal
            sh_base = add_shape(sl, cx - 0.86, 5.96, 1.72, 0.34, MSO_SHAPE.OVAL,
                                fill=SLATE_600, alpha_pct=22, name=f"!!d8_fsh{i}")
            add_soft_edge(sh_base, rad_pt=9)

            # Metallic Teal Pedestal base (2 stacked ellipses + cylinder ring)
            ped_low = add_shape(sl, cx - 0.72, 5.66, 1.44, 0.44, MSO_SHAPE.CAN,
                                fill=RGBColor(0x0D, 0x5C, 0x56), name=f"!!d8_ped_low{i}")
            set_linear_gradient(ped_low, RGBColor(0x0B, 0x4F, 0x4A), RGBColor(0x14, 0xB8, 0xA6),
                                angle_deg=0.0, mid_color=RGBColor(0x0F, 0x76, 0x6E), mid_pos=50000)
            add_shape(sl, cx - 0.72, 5.60, 1.44, 0.24, MSO_SHAPE.OVAL,
                      fill=RGBColor(0x2D, 0xD4, 0xBF), alpha_pct=75, name=f"!!d8_ped_top{i}")

            # Back translucent glass tube shell
            back_glass = add_shape(sl, cx - tube_w / 2, tube_top, tube_w, tube_h,
                                   MSO_SHAPE.ROUNDED_RECTANGLE, fill=WHITE,
                                   line=WHITE, line_pt=1.2, alpha_pct=28,
                                   line_alpha_pct=85, radius=0.08, name=f"!!d8_glass{i}")

            # Inner glowing liquid column (morphs smoothly in height!)
            liq = add_shape(sl, cx - (tube_w - 0.14) / 2, liq_top, tube_w - 0.14, liq_h,
                            MSO_SHAPE.RECTANGLE, fill=col, name=f"!!d8_liquid{i}")
            set_linear_gradient(liq, col, col_hi, angle_deg=0.0,
                                mid_color=col, mid_pos=68000, alpha1=92, alpha2=96, mid_alpha=95)
            # Liquid bottom meniscus oval
            add_shape(sl, cx - (tube_w - 0.14) / 2, tube_bot - oval_h / 2 + 0.02,
                      tube_w - 0.14, oval_h - 0.04, MSO_SHAPE.OVAL, fill=col,
                      alpha_pct=96, name=f"!!d8_lbot{i}")
            # Liquid floating TOP meniscus oval (rides liquid top!)
            add_shape(sl, cx - (tube_w - 0.14) / 2, liq_top - oval_h / 2,
                      tube_w - 0.14, oval_h, MSO_SHAPE.OVAL, fill=col_hi,
                      line=WHITE, line_pt=1.0, line_alpha_pct=65, name=f"!!d8_meniscus{i}")

            # Specular vertical white glass reflection streak (in FRONT of liquid!)
            add_shape(sl, cx - tube_w / 2 + 0.11, tube_top + 0.22, 0.15, tube_h - 0.42,
                      MSO_SHAPE.ROUNDED_RECTANGLE, fill=WHITE, alpha_pct=44,
                      radius=0.5, name=f"!!d8_specL{i}")
            add_shape(sl, cx + tube_w / 2 - 0.18, tube_top + 0.36, 0.06, tube_h - 0.68,
                      MSO_SHAPE.ROUNDED_RECTANGLE, fill=WHITE, alpha_pct=30,
                      radius=0.5, name=f"!!d8_specR{i}")

            # Crisp glass rim ellipse at top of cylinder
            add_shape(sl, cx - tube_w / 2, tube_top - oval_h / 2, tube_w, oval_h,
                      MSO_SHAPE.OVAL, fill=WHITE, line=WHITE, line_pt=1.8,
                      alpha_pct=22, line_alpha_pct=95, name=f"!!d8_rim{i}")

            # Floating percentage readout above tube
            add_text(sl, cx - 0.72, 1.46 if is_filled else 1.56, 1.44, 0.44,
                     f"{pct}%", size=24, color=col if is_filled else SLATE_500,
                     bold=True, align=PP_ALIGN.CENTER, name=f"!!d8_pct{i}")

            # Pedestal label below
            add_text(sl, cx - 0.75, 6.26, 1.50, 0.28, f"{q_lbl}  ·  {c_name}",
                     size=9.5, color=SLATE_800, bold=True, align=PP_ALIGN.CENTER,
                     font_name=FONT_MONO, char_spacing=1, name=f"!!d8_lbl{i}")

        add_scene_tag(sl, "BACK GLASS -> LIQUID -> MENISCUS -> SPECULAR HIGHLIGHT  |  MORPH 1.0S",
                      x=0.72, y=7.02, color=SLATE_500)

        if s_idx == 0:
            inject_cut(sl, adv_ms=1400, fade_ms=250)
        else:
            inject_morph(sl, duration_ms=1000, adv_ms=1400)

    # --- Slide 22: Editorial Magazine Grid with 3D-Tilted Flipped Center Card ---
    sl22 = prs.slides.add_slide(blank)
    paper = RGBColor(0xF4, 0xF3, 0xEE)
    terracotta = RGBColor(0xC2, 0x41, 0x0C)
    ink = RGBColor(0x18, 0x18, 0x1B)
    stone = RGBColor(0x57, 0x53, 0x4E)
    set_bg_solid(sl22, paper)

    # Minimalist editorial magazine masthead
    add_text(sl22, 0.72, 0.42, 6.8, 0.26, "ISSUE 08  /  EDITORIAL PERSPECTIVE SHOWCASE",
             size=9, color=terracotta, bold=True, font_name=FONT_MONO, char_spacing=2)
    add_text(sl22, 8.20, 0.42, 4.41, 0.26, "3D CARD FLIP  ·  <a:scene3d>",
             size=9, color=stone, bold=True, align=PP_ALIGN.RIGHT, font_name=FONT_MONO)
    add_shape(sl22, 0.72, 0.76, 11.89, 0.018, MSO_SHAPE.RECTANGLE, fill=ink)
    add_text(sl22, 0.72, 0.88, 10.0, 0.68, "Three-Dimensional Editorial Cards",
             size=36, color=ink, bold=True)
    add_shape(sl22, 0.72, 1.66, 11.89, 0.012, MSO_SHAPE.RECTANGLE, fill=RGBColor(0xD6, 0xD3, 0xD1))

    card_w, card_h = 3.60, 4.55
    card_y = 2.02
    c_xs = [0.72, 4.866, 9.01]

    # Left Front Card (Crisp Paper + Hairline Black Border)
    c1 = add_shape(sl22, c_xs[0], card_y, card_w, card_h, MSO_SHAPE.RECTANGLE,
                   fill=WHITE, line=ink, line_pt=1.25, name="ed_card_left")
    add_text(sl22, c_xs[0] + 0.32, card_y + 0.34, 2.96, 0.26, "01 / STRATEGY",
             size=9, color=terracotta, bold=True, font_name=FONT_MONO, char_spacing=2)
    add_shape(sl22, c_xs[0] + 0.32, card_y + 0.68, 0.56, 0.04, MSO_SHAPE.RECTANGLE, fill=terracotta)
    add_text(sl22, c_xs[0] + 0.32, card_y + 0.90, 2.96, 0.54, "Narrative Arc",
             size=24, color=ink, bold=True)
    # Minimalist geometric architectural mark
    add_shape(sl22, c_xs[0] + 0.32, card_y + 1.66, 1.15, 1.15, MSO_SHAPE.OVAL,
              fill=paper, line=ink, line_pt=1.2)
    add_shape(sl22, c_xs[0] + 0.74, card_y + 1.66, 1.15, 1.15, MSO_SHAPE.OVAL,
              fill=terracotta, alpha_pct=85)
    add_text(sl22, c_xs[0] + 0.32, card_y + 3.04, 2.96, 0.86,
             "Every transition serves a visual point — zero gimmicks, crisp pacing, and clean spatial hierarchy.",
             size=11.5, color=stone, line_spacing=1.35)
    add_shape(sl22, c_xs[0] + 0.32, card_y + 4.00, 2.96, 0.012, MSO_SHAPE.RECTANGLE,
              fill=RGBColor(0xD6, 0xD3, 0xD1))
    add_text(sl22, c_xs[0] + 0.32, card_y + 4.12, 2.96, 0.26, "FRONT FACE  ·  0° FLAT",
             size=8.2, color=stone, bold=True, font_name=FONT_MONO, char_spacing=1)

    # Center Flipped Card (3D-Tilted Dark Charcoal with real OOXML <a:scene3d> perspective!)
    c2_bg = add_shape(sl22, c_xs[1] - 0.06, card_y + 0.14, card_w + 0.12, card_h - 0.12,
                      MSO_SHAPE.RECTANGLE, fill=RGBColor(0xD6, 0xD3, 0xD1), alpha_pct=45,
                      name="ed_card_shadow")
    add_soft_edge(c2_bg, rad_pt=14)

    c2 = add_shape(sl22, c_xs[1], card_y - 0.10, card_w, card_h, MSO_SHAPE.RECTANGLE,
                   fill=ink, line=terracotta, line_pt=1.5, name="ed_card_flip3d")
    add_3d_perspective(c2, rot_x_deg=6.0, rot_y_deg=-15.0, rot_z_deg=1.2,
                       depth_pt=14.0, depth_hex="C2410C", bevel_prst="angle")
    add_outer_shadow(c2, blur_pt=24, dist_pt=12, alpha_pct=28, hex_color="18181B", dir_deg=70)

    # Content angled softly to match the flipped card's editorial face
    fx = c_xs[1] + 0.36
    fy = card_y + 0.24
    add_pill_label(sl22, fx, fy, 1.98, 0.30, "FLIPPED BACK FACE",
                   fill=terracotta, text_color=WHITE, size=8, char_spacing=1)
    add_text(sl22, fx, fy + 0.48, 2.86, 0.56, "Motion Specs",
             size=24, color=WHITE, bold=True)
    spec_rows = [
        ("FRAME RATE",   "60 FPS"),
        ("MORPH EASE",   "0.85 – 1.00s"),
        ("OOXML ENGINE", "p159:morph"),
        ("EXTERNAL GFX", "Zero Required"),
    ]
    for ri, (sk, sv) in enumerate(spec_rows):
        ry = fy + 1.24 + ri * 0.58
        add_shape(sl22, fx, ry + 0.42, 2.84, 0.012, MSO_SHAPE.RECTANGLE,
                  fill=RGBColor(0x3F, 0x3F, 0x46))
        add_text(sl22, fx, ry + 0.08, 1.48, 0.28, sk,
                 size=8.2, color=SLATE_400, bold=True, font_name=FONT_MONO, char_spacing=1)
        add_text(sl22, fx + 1.40, ry + 0.06, 1.44, 0.30, sv,
                 size=11.5, color=WHITE, bold=True, align=PP_ALIGN.RIGHT, font_name=FONT_MONO)

    add_pill_label(sl22, fx, fy + 3.68, 2.84, 0.40, "PERSPECTIVE: X=6°  Y=-15°",
                   fill=RGBColor(0x27, 0x27, 0x2A), text_color=RGBColor(0xFD, 0xBA, 0x74),
                   size=8.5, line=terracotta, line_pt=0.8)

    # Right Front Card (Crisp Paper + Hairline Black Border)
    c3 = add_shape(sl22, c_xs[2], card_y, card_w, card_h, MSO_SHAPE.RECTANGLE,
                   fill=WHITE, line=ink, line_pt=1.25, name="ed_card_right")
    add_text(sl22, c_xs[2] + 0.32, card_y + 0.34, 2.96, 0.26, "03 / DELIVERY",
             size=9, color=terracotta, bold=True, font_name=FONT_MONO, char_spacing=2)
    add_shape(sl22, c_xs[2] + 0.32, card_y + 0.68, 0.56, 0.04, MSO_SHAPE.RECTANGLE, fill=terracotta)
    add_text(sl22, c_xs[2] + 0.32, card_y + 0.90, 2.96, 0.54, "Executive Polish",
             size=24, color=ink, bold=True)
    # Minimalist geometric triple bar mark
    for bi, (bw, bc) in enumerate([(1.48, ink), (1.02, terracotta), (1.76, RGBColor(0xD6, 0xD3, 0xD1))]):
        add_shape(sl22, c_xs[2] + 0.32, card_y + 1.82 + bi * 0.32, bw, 0.20,
                  MSO_SHAPE.RECTANGLE, fill=bc)
    add_text(sl22, c_xs[2] + 0.32, card_y + 3.04, 2.96, 0.86,
             "Rebuilt from native vector shapes and valid OOXML — crisp on any screen, projector, or export.",
             size=11.5, color=stone, line_spacing=1.35)
    add_shape(sl22, c_xs[2] + 0.32, card_y + 4.00, 2.96, 0.012, MSO_SHAPE.RECTANGLE,
              fill=RGBColor(0xD6, 0xD3, 0xD1))
    add_text(sl22, c_xs[2] + 0.32, card_y + 4.12, 2.96, 0.26, "FRONT FACE  ·  0° FLAT",
             size=8.2, color=stone, bold=True, font_name=FONT_MONO, char_spacing=1)

    add_shape(sl22, 0.72, 6.84, 11.89, 0.012, MSO_SHAPE.RECTANGLE, fill=RGBColor(0xD6, 0xD3, 0xD1))
    add_text(sl22, 0.72, 6.96, 11.89, 0.28,
             "POWERPOINT AGENT SKILLS  ·  22-SLIDE LIVE MORPH & 3D MOTION SHOWCASE  ·  PURE ENGLISH LTR",
             size=8.2, color=stone, bold=True, font_name=FONT_MONO,
             align=PP_ALIGN.CENTER, char_spacing=2)

    inject_cut(sl22, adv_ms=1400, fade_ms=400)


# ---------------------------------------------------------------------------
# Entry Point
# ---------------------------------------------------------------------------
def build_deck(output_path: Path) -> Path:
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H

    build_demo1_liquid_sidebar(prs)      # Slides  1 -  3
    build_demo2_accordion_tabs(prs)      # Slides  4 -  6
    build_demo3_sliding_drawers(prs)     # Slides  7 -  9
    build_demo4_orbit_carousel(prs)      # Slides 10 - 12
    build_demo5_neumorphic_motion(prs)   # Slides 13 - 14
    build_demo6_hanging_frames(prs)      # Slides 15 - 17
    build_demo7_ratio_gauges(prs)        # Slides 18 - 19
    build_demo8_tubes_and_flip(prs)      # Slides 20 - 22

    output_path.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(output_path))
    return output_path


def main() -> None:
    default_out = (
        Path(__file__).resolve().parents[3]
        / "templates"
        / "PowerPoint_3D_Motion_Showcase.pptx"
    )
    parser = argparse.ArgumentParser(description="Build the 22-slide human-crafted animated PPTX showcase.")
    parser.add_argument("--output", type=Path, default=default_out, help="Destination .pptx path")
    args = parser.parse_args()
    out = build_deck(args.output.resolve())
    print(f"Generated: {out}")


if __name__ == "__main__":
    main()
