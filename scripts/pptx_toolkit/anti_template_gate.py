#!/usr/bin/env python3
"""Programmatic Anti-Template & Visual-Diversity Enforcement Gate (v9.0).

Enforces 6 structural gates on any PowerPoint package (.pptx/.potx/.pptm/.ppsx):
  Gate 1 — Intra-Deck Spatial Jaccard/IoU Layout Fingerprinting (FAIL >= 0.55 on unrelated slides; exempts !! Morph pairs).
  Gate 2 — Uniform N-Card Grid & Rounded-Rect Slop Detector (FAIL >1 uniform card grid, Bento max/min < 1.8, or card dominance).
  Gate 3 — Stamped Chrome / Header Repetition (add_chrome() syndrome) & Canvas Polarity Stagnation.
  Gate 4 — Cross-Project History Fingerprinting (.ppt_history.jsonl, FAIL >= 30% match; supports --record-history).
  Gate 5 — Zero-Template-Cloning Check (FAIL on cloned third-party template layouts/metadata unless --allow-edit-existing).
  Gate 6 — Visual-Modality Variety Check (>=3 non-card modalities for >=4 slides) + optional Blueprint-to-XML Reality Check.

Usage:
    python scripts/pptx_toolkit/anti_template_gate.py deck.pptx [--blueprint blueprint.json] [--history .ppt_history.jsonl] [--record-history] [--allow-edit-existing] [--strict] [--json]
"""

from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import re
import sys
import zipfile
from collections import Counter
from collections.abc import Mapping
from pathlib import Path
from typing import Any

from lxml import etree

_SCRIPT_DIR = Path(__file__).resolve().parent
_REPO_ROOT = _SCRIPT_DIR.parent.parent
_DEFAULT_HISTORY = _REPO_ROOT / ".ppt_history.jsonl"

EMU_IN = 914400.0
SLIDE_W_IN = 13.333
SLIDE_H_IN = 7.5
GRID_COLS = 12
GRID_ROWS = 8

_SLIDE_PART_RE = re.compile(r"^ppt/slides/slide(\d+)\.xml$")
_LAYOUT_PART_RE = re.compile(r"^ppt/slideLayouts/slideLayout(\d+)\.xml$")

_CARD_PRSTS = {
    "rect",
    "roundrect",
    "snip1rect",
    "snip2samerect",
    "snip2diagrect",
    "sniproundrect",
    "round1rect",
    "round2samerect",
    "round2diagrect",
}

_NON_CARD_VECTOR_PRSTS = {
    "blockarc",
    "donut",
    "arc",
    "pie",
    "chevron",
    "triangle",
    "rttriangle",
    "parallelogram",
    "trapezoid",
    "hexagon",
    "octagon",
    "pentagon",
    "diamond",
    "rightarrow",
    "leftarrow",
    "uparrow",
    "downarrow",
    "bentarrow",
    "curvedrightarrow",
    "star4",
    "star5",
    "star6",
    "star8",
    "cloud",
    "teardrop",
    "plaque",
    "funnel",
}

_ALLOWED_BLANK_TEMPLATES = {
    "",
    "office theme",
    "blank",
    "default",
    "default design",
    "presentation",
}


def _local(tag: str) -> str:
    return tag.rsplit("}", 1)[-1] if isinstance(tag, str) else ""


def _read_package_map(pptx_path: Path) -> dict[str, bytes]:
    with zipfile.ZipFile(pptx_path, "r") as zf:
        return {
            name: zf.read(name)
            for name in zf.namelist()
            if (
                _SLIDE_PART_RE.fullmatch(name)
                or _LAYOUT_PART_RE.fullmatch(name)
                or name.startswith("ppt/slides/_rels/")
                or name in ("docProps/app.xml", "ppt/theme/theme1.xml")
            )
        }


def _extract_slide_features(slide_num: int, xml_bytes: bytes) -> dict[str, Any]:
    root = etree.fromstring(xml_bytes)

    has_morph = any(_local(e.tag) == "morph" for e in root.iter())
    has_timing = any(
        _local(e.tag) in ("animMotion", "animScale", "animEffect", "animRot")
        for e in root.iter()
    )
    has_3d = any(_local(e.tag) in ("scene3d", "sp3d") for e in root.iter())
    has_chart = any(_local(e.tag) == "chart" for e in root.iter()) or any(
        _local(e.tag) == "graphicData" and "chart" in (e.get("uri") or "").lower()
        for e in root.iter()
    )
    has_table = any(_local(e.tag) == "tbl" for e in root.iter())

    # Background polarity / surface state
    bg_state = "default_light"
    bg_hex = "FFFFFF"
    bg_el = next((e for e in root.iter() if _local(e.tag) == "bg"), None)
    if bg_el is not None:
        if any(_local(e.tag) == "gradFill" for e in bg_el.iter()):
            bg_state = "gradient"
            bg_hex = "GRADIENT"
        elif any(_local(e.tag) == "blipFill" for e in bg_el.iter()):
            bg_state = "picture_bg"
            bg_hex = "PICTURE"
        else:
            srgb = next((e for e in bg_el.iter() if _local(e.tag) == "srgbClr"), None)
            if srgb is not None and srgb.get("val"):
                bg_hex = srgb.get("val", "FFFFFF").upper()
                if len(bg_hex) == 6:
                    r, g, b = int(bg_hex[0:2], 16), int(bg_hex[2:4], 16), int(bg_hex[4:6], 16)
                    lum = (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255.0
                    bg_state = f"solid_dark:{bg_hex}" if lum < 0.35 else (f"solid_tint:{bg_hex}" if lum < 0.94 else f"solid_light:{bg_hex}")

    # Morph !! families & monumental typography
    morph_families: set[str] = set()
    has_monumental_type = False
    for e in root.iter():
        lt = _local(e.tag)
        if lt == "cNvPr":
            nm = (e.get("name") or "").strip()
            if nm.startswith("!!"):
                morph_families.add(nm.split("_")[0].lower())
        elif lt == "rPr":
            sz_raw = e.get("sz")
            if sz_raw and sz_raw.isdigit() and int(sz_raw) >= 4400:
                has_monumental_type = True

    sp_tree = next((e for e in root.iter() if _local(e.tag) == "spTree"), None)
    grid_cells: set[tuple[int, int]] = set()
    content_boxes: list[dict[str, Any]] = []
    chrome_items: list[tuple[float, float, float, float, str]] = []
    card_shapes: list[dict[str, Any]] = []
    non_text_visual_count = 0
    card_visual_count = 0
    has_custom_geom = False
    has_meaningful_pic = False

    if sp_tree is not None:
        for child in sp_tree:
            tag = _local(child.tag)
            if tag not in ("sp", "grpSp", "pic", "graphicFrame"):
                continue

            sp_pr = next((c for c in child if _local(c.tag) in ("spPr", "grpSpPr")), None)
            xfrm = None
            if sp_pr is not None:
                xfrm = next((c for c in sp_pr if _local(c.tag) == "xfrm"), None)
            if xfrm is None:
                xfrm = next((c for c in child if _local(c.tag) == "xfrm"), None)
            if xfrm is None:
                continue

            off = next((c for c in xfrm if _local(c.tag) == "off"), None)
            ext = next((c for c in xfrm if _local(c.tag) == "ext"), None)
            if off is None or ext is None:
                continue
            try:
                x = int(off.get("x", "0")) / EMU_IN
                y = int(off.get("y", "0")) / EMU_IN
                w = int(ext.get("cx", "0")) / EMU_IN
                h = int(ext.get("cy", "0")) / EMU_IN
            except ValueError:
                continue

            if w <= 0.05 or h <= 0.05:
                continue

            # Ignore full-bleed background panels
            is_full_bleed = w >= 12.6 and h >= 6.5
            if is_full_bleed:
                if tag == "pic":
                    has_meaningful_pic = True
                    bg_state = "picture_bg"
                continue

            prst = ""
            is_cust = False
            has_visible_fill_or_line = False
            if sp_pr is not None:
                for g in sp_pr:
                    gt = _local(g.tag)
                    if gt == "prstGeom":
                        prst = (g.get("prst") or "").lower()
                    elif gt == "custGeom":
                        is_cust = True
                        has_custom_geom = True
                    elif gt in ("solidFill", "gradFill", "blipFill", "pattFill"):
                        has_visible_fill_or_line = True
                    elif gt == "ln" and any(_local(lc.tag) in ("solidFill", "gradFill") for lc in g):
                        has_visible_fill_or_line = True

            if prst in _NON_CARD_VECTOR_PRSTS:
                has_custom_geom = True

            is_textbox = False
            nv_pr = next((c for c in child if _local(c.tag) == "nvSpPr"), None)
            if nv_pr is not None:
                c_nv_sp = next((c for c in nv_pr if _local(c.tag) == "cNvSpPr"), None)
                if c_nv_sp is not None and c_nv_sp.get("txBox") == "1":
                    is_textbox = True

            if tag == "pic" and w >= 1.5 and h >= 1.5:
                has_meaningful_pic = True

            kind = (
                "pic" if tag == "pic" else
                "chart_or_tbl" if tag == "graphicFrame" else
                "custGeom" if is_cust else
                "textbox" if (is_textbox and not has_visible_fill_or_line) else
                (prst or tag)
            )
            coarse_kind = (
                "card_rect" if prst in _CARD_PRSTS else
                "textbox" if kind == "textbox" else
                "chart_or_tbl" if kind == "chart_or_tbl" else
                "pic" if kind == "pic" else
                "vector_geom"
            )

            # Chrome band detection (top header band y < 1.35 & h < 1.0, or bottom footer band y > 6.65 & h < 0.7)
            if (y < 1.35 and h < 1.0) or (y > 6.65 and h < 0.75):
                chrome_items.append((round(x, 1), round(y, 1), round(w, 1), round(h, 1), kind))

            # Content shape tracking (ignore tiny icons/lines)
            if w >= 0.9 and h >= 0.45:
                content_boxes.append({"x": x, "y": y, "w": w, "h": h, "kind": kind, "area": w * h})
                c0 = max(0, min(GRID_COLS - 1, int((x / SLIDE_W_IN) * GRID_COLS)))
                c1 = max(0, min(GRID_COLS - 1, int(((x + w) / SLIDE_W_IN) * GRID_COLS)))
                r0 = max(0, min(GRID_ROWS - 1, int((y / SLIDE_H_IN) * GRID_ROWS)))
                r1 = max(0, min(GRID_ROWS - 1, int(((y + h) / SLIDE_H_IN) * GRID_ROWS)))
                for rr in range(r0, r1 + 1):
                    for cc in range(c0, c1 + 1):
                        grid_cells.add((rr, cc, coarse_kind))

            if not is_textbox and has_visible_fill_or_line and w >= 0.8 and h >= 0.5:
                non_text_visual_count += 1
                if prst in _CARD_PRSTS:
                    card_visual_count += 1
                    if w >= 1.4 and h >= 0.9 and 1.1 <= y <= 6.5:
                        card_shapes.append({"x": x, "y": y, "w": w, "h": h, "area": w * h, "prst": prst})

    # Compact slide fingerprint for cross-project history
    fp_payload = json.dumps(
        {
            "grid": sorted(grid_cells),
            "kinds": sorted(Counter(b["kind"] for b in content_boxes).items()),
        },
        sort_keys=True,
    )
    fingerprint = hashlib.sha256(fp_payload.encode("utf-8")).hexdigest()[:12]

    return {
        "slide": slide_num,
        "has_morph": has_morph,
        "has_timing": has_timing,
        "has_3d": has_3d,
        "has_chart": has_chart,
        "has_table": has_table,
        "has_custom_geom": has_custom_geom,
        "has_meaningful_pic": has_meaningful_pic,
        "has_monumental_type": has_monumental_type,
        "bg_state": bg_state,
        "bg_hex": bg_hex,
        "morph_families": morph_families,
        "grid_cells": grid_cells,
        "content_boxes": content_boxes,
        "chrome_sig": tuple(sorted(chrome_items)),
        "card_shapes": card_shapes,
        "non_text_visual_count": non_text_visual_count,
        "card_visual_count": card_visual_count,
        "fingerprint": fingerprint,
    }


def _detect_uniform_card_grid(card_shapes: list[dict[str, Any]]) -> tuple[bool, float | None]:
    """Return (is_uniform_n_card_grid, bento_ratio_if_applicable)."""
    if len(card_shapes) < 3:
        return False, None

    # Check if >=3 cards share nearly identical (w, h) within +-10% AND align on same y or x band
    for i, base in enumerate(card_shapes):
        same_row = [
            c for c in card_shapes
            if abs(c["y"] - base["y"]) <= 0.35
            and abs(c["w"] - base["w"]) <= max(0.25, base["w"] * 0.10)
            and abs(c["h"] - base["h"]) <= max(0.25, base["h"] * 0.10)
        ]
        if len(same_row) >= 3:
            return True, None
        same_col = [
            c for c in card_shapes
            if abs(c["x"] - base["x"]) <= 0.35
            and abs(c["w"] - base["w"]) <= max(0.25, base["w"] * 0.10)
            and abs(c["h"] - base["h"]) <= max(0.25, base["h"] * 0.10)
        ]
        if len(same_col) >= 3:
            return True, None

    # Check Bento area hierarchy if >=4 cards exist
    if len(card_shapes) >= 4:
        areas = [c["area"] for c in card_shapes if c["area"] > 0]
        if areas:
            ratio = max(areas) / min(areas)
            return False, ratio
    return False, None


def _check_template_cloning(files: Mapping[str, bytes]) -> list[str]:
    issues: list[str] = []

    # 1. Check docProps/app.xml <Template>
    app_xml = files.get("docProps/app.xml")
    theme_name = ""
    theme_xml = files.get("ppt/theme/theme1.xml")
    if theme_xml:
        try:
            t_root = etree.fromstring(theme_xml)
            theme_name = (t_root.get("name") or "").strip().lower()
        except etree.XMLSyntaxError:
            pass

    if app_xml:
        try:
            a_root = etree.fromstring(app_xml)
            tpl_el = next((e for e in a_root.iter() if _local(e.tag) == "Template"), None)
            if tpl_el is not None and tpl_el.text:
                tpl_val = tpl_el.text.strip().lower()
                if tpl_val not in _ALLOWED_BLANK_TEMPLATES and tpl_val != theme_name:
                    issues.append(
                        f"Gate 5 (Zero-Template-Cloning): docProps/app.xml declares external template "
                        f"{tpl_el.text.strip()!r}. Build new decks from a blank canvas (pass --allow-edit-existing only for user-supplied file surgery)."
                    )
        except etree.XMLSyntaxError:
            pass

    # 2. Check slideLayouts referenced by slides for pre-baked non-placeholder template shapes
    used_layouts: set[str] = set()
    for name, data in files.items():
        if name.startswith("ppt/slides/_rels/") and name.endswith(".rels"):
            try:
                r_root = etree.fromstring(data)
                for rel in r_root:
                    if (rel.get("Type") or "").endswith("/slideLayout"):
                        tgt = (rel.get("Target") or "").split("/")[-1]
                        if tgt:
                            used_layouts.add(f"ppt/slideLayouts/{tgt}")
            except etree.XMLSyntaxError:
                pass

    cloned_layouts = 0
    for layout_part in sorted(used_layouts):
        l_bytes = files.get(layout_part)
        if not l_bytes:
            continue
        try:
            l_root = etree.fromstring(l_bytes)
        except etree.XMLSyntaxError:
            continue
        non_ph_shapes = 0
        content_ph = 0
        for sp in l_root.iter():
            if _local(sp.tag) == "sp":
                ph = next((e for e in sp.iter() if _local(e.tag) == "ph"), None)
                if ph is None:
                    non_ph_shapes += 1
                else:
                    ph_type = (ph.get("type") or "body").lower()
                    if ph_type not in ("dt", "ftr", "sldnum"):
                        content_ph += 1
        if non_ph_shapes >= 2 or content_ph >= 3:
            cloned_layouts += 1

    if cloned_layouts > 1:
        issues.append(
            f"Gate 5 (Zero-Template-Cloning): slides reference {cloned_layouts} pre-baked template slideLayout(s) "
            "containing static shapes or >=3 content placeholders. Use blank slide layout + Brand DNA tokens only."
        )
    return issues


def audit_anti_template(
    files: Mapping[str, bytes],
    blueprint: dict[str, Any] | None = None,
    history_path: Path = _DEFAULT_HISTORY,
    allow_edit_existing: bool = False,
) -> dict[str, Any]:
    """Run all 6 v9.0 Anti-Template & Visual-Diversity Gates on an OOXML package map."""
    slide_parts = sorted(
        (int(_SLIDE_PART_RE.fullmatch(n).group(1)), n)
        for n in files
        if _SLIDE_PART_RE.fullmatch(n)
    )
    if not slide_parts:
        return {"errors": ["No slide XML parts found in package."], "warnings": [], "metrics": {}}

    feats = [_extract_slide_features(num, files[part]) for num, part in slide_parts]
    errors: list[str] = []
    warnings: list[str] = []

    # Map optional morph_group_id from blueprint
    bp_morph_group: dict[int, str] = {}
    if blueprint:
        for s in blueprint.get("slides") or []:
            mg = s.get("morph_group_id")
            if mg:
                bp_morph_group[int(s.get("slide_index", 0))] = str(mg)

    # ------------------------------------------------------------------
    # Gate 1 — Intra-Deck Spatial Jaccard/IoU Layout Fingerprinting
    # ------------------------------------------------------------------
    jaccard_hits: list[str] = []
    for i in range(len(feats)):
        for j in range(i + 1, len(feats)):
            a, b = feats[i], feats[j]
            sa, sb = a["slide"], b["slide"]
            # Exempt intentional Morph continuity
            same_bp_morph = bool(bp_morph_group.get(sa) and bp_morph_group.get(sa) == bp_morph_group.get(sb))
            consec_morph = (sb == sa + 1 and b["has_morph"])
            shared_bang = bool(a["morph_families"] & b["morph_families"])
            if same_bp_morph or consec_morph or shared_bang:
                continue

            ga, gb = a["grid_cells"], b["grid_cells"]
            if not ga or not gb:
                continue
            union = len(ga | gb)
            if union == 0:
                continue
            jacc = len(ga & gb) / union

            # Require >=3 content boxes on both slides for 0.55 threshold; sparse slides require >=0.80
            min_boxes = min(len(a["content_boxes"]), len(b["content_boxes"]))
            thresh = 0.55 if min_boxes >= 3 else 0.80
            if jacc >= thresh:
                jaccard_hits.append(f"slides ({sa}, {sb}) Jaccard={jacc:.2f}")

    if jaccard_hits:
        sample = "; ".join(jaccard_hits[:6])
        more = f" (+{len(jaccard_hits) - 6} more)" if len(jaccard_hits) > 6 else ""
        errors.append(
            f"Gate 1 (Layout Geometry Repetition): unrelated slides share >=0.55 spatial layout overlap: {sample}{more}."
        )

    # ------------------------------------------------------------------
    # Gate 2 — Uniform N-Card Grid & Rounded-Rect Slop Detector
    # ------------------------------------------------------------------
    uniform_grid_slides: list[int] = []
    flat_bento_slides: list[str] = []
    total_non_text = sum(f["non_text_visual_count"] for f in feats)
    total_cards = sum(f["card_visual_count"] for f in feats)

    for f in feats:
        is_uniform, bento_ratio = _detect_uniform_card_grid(f["card_shapes"])
        if is_uniform:
            uniform_grid_slides.append(f["slide"])
        elif bento_ratio is not None and bento_ratio < 1.8:
            flat_bento_slides.append(f"slide {f['slide']} (ratio={bento_ratio:.2f}x < 1.8x)")

    if len(uniform_grid_slides) > 1:
        errors.append(
            f"Gate 2 (Uniform N-Card Grid Slop): {len(uniform_grid_slides)} slides ({uniform_grid_slides}) "
            "use uniform N-card rows/columns (max allowed: 1 per deck)."
        )
    if flat_bento_slides:
        errors.append(
            f"Gate 2 (Flat Bento Grid): {', '.join(flat_bento_slides)} lack true Bento area hierarchy (max_area/min_area >= 1.8)."
        )

    # ------------------------------------------------------------------
    # Gate 3 — Stamped Chrome / Header Repetition & Polarity Stagnation
    # ------------------------------------------------------------------
    chrome_counter: Counter[tuple] = Counter()
    for f in feats:
        if len(f["chrome_sig"]) >= 2:
            chrome_counter[f["chrome_sig"]] += 1
    if chrome_counter:
        top_sig, top_cnt = chrome_counter.most_common(1)[0]
        if top_cnt >= 4 and (top_cnt / len(feats)) >= 0.60:
            errors.append(
                f"Gate 3 (Stamped Chrome Repetition): {top_cnt}/{len(feats)} slides stamp the exact same "
                f"header/footer chrome ({len(top_sig)} identical chrome boxes — add_chrome() syndrome)."
            )

    bg_states = {f["bg_state"] for f in feats}
    if len(feats) >= 5 and len(bg_states) == 1 and next(iter(bg_states)).startswith("solid_"):
        warnings.append(
            f"Gate 3 (Canvas Polarity Stagnation): all {len(feats)} slides share one flat solid background "
            f"({next(iter(bg_states))}) with zero polarity, tint, gradient, or full-bleed shift."
        )

    # ------------------------------------------------------------------
    # Gate 4 — Cross-Project History Fingerprinting (.ppt_history.jsonl)
    # ------------------------------------------------------------------
    deck_fps = [f["fingerprint"] for f in feats]
    hist_overlap_ratio = 0.0
    if history_path.is_file():
        recent_fps: set[str] = set()
        for ln in history_path.read_text(encoding="utf-8").splitlines()[-10:]:
            ln = ln.strip()
            if not ln:
                continue
            try:
                rec = json.loads(ln)
            except json.JSONDecodeError:
                continue
            recent_fps.update(rec.get("slide_fingerprints") or [])
        if recent_fps and deck_fps:
            matches = sum(1 for fp in deck_fps if fp in recent_fps)
            hist_overlap_ratio = matches / len(deck_fps)
            if hist_overlap_ratio >= 0.30:
                errors.append(
                    f"Gate 4 (Cross-Project Repetition): {matches}/{len(deck_fps)} slides ({hist_overlap_ratio:.0%}) "
                    f"match layout fingerprints from recent decks in {history_path.name} (limit: <30%)."
                )

    # ------------------------------------------------------------------
    # Gate 5 — Zero-Template-Cloning Check
    # ------------------------------------------------------------------
    if not allow_edit_existing:
        errors.extend(_check_template_cloning(files))

    # ------------------------------------------------------------------
    # Gate 6 — Visual-Modality Variety & Blueprint-to-XML Reality Check
    # ------------------------------------------------------------------
    modalities: set[str] = set()
    if any(f["has_chart"] for f in feats):
        modalities.add("native_chart")
    if any(f["has_custom_geom"] for f in feats):
        modalities.add("custom_geometry")
    if any(f["has_3d"] for f in feats):
        modalities.add("3d_depth")
    if any(f["has_meaningful_pic"] for f in feats):
        modalities.add("pictures_media")
    if any(f["has_timing"] for f in feats):
        modalities.add("motion_timing")
    if any(f["has_morph"] for f in feats):
        modalities.add("morph_transition")
    if any(f["has_monumental_type"] for f in feats):
        modalities.add("monumental_typography")
    if any(f["has_table"] for f in feats):
        modalities.add("native_table")

    if len(feats) >= 4 and len(modalities) < 3:
        errors.append(
            f"Gate 6 (Visual-Modality Poverty): only {len(modalities)} non-card modality(ies) materialized "
            f"({sorted(modalities)}); decks with >=4 slides must materialize >=3 distinct modalities "
            "(charts, custGeom/vectors, 3D scene3d/sp3d, photography, <p:timing>, Morph, monumental >=44pt type, tables)."
        )

    if len(feats) >= 4 and total_non_text >= 8:
        card_share = total_cards / total_non_text
        if card_share >= 0.65 and len(modalities) < 3:
            errors.append(
                f"Gate 2 (Rounded-Rect Card Dominance): {card_share:.0%} of visual shapes ({total_cards}/{total_non_text}) "
                "are rect/roundRect containers with insufficient non-card modalities."
            )

    # Optional Blueprint-to-XML Reality Check (no "paper blueprints")
    if blueprint:
        feat_by_slide = {f["slide"]: f for f in feats}
        for s in blueprint.get("slides") or []:
            s_idx = int(s.get("slide_index", 0))
            f = feat_by_slide.get(s_idx)
            if not f:
                continue
            pr = s.get("primitives") or {}
            a2 = str(pr.get("A2_visual_focal_device") or "")
            a3 = str(pr.get("A3_motion_ooxml_mechanic") or "")
            if a3 == "scene3d_flip_or_explode" and not f["has_3d"]:
                warnings.append(f"Gate 6 (Blueprint Drift): Slide {s_idx} declared {a3} but XML has no <a:scene3d>/<a:sp3d>.")
            if a2 == "native_spotlight_chart" and not f["has_chart"]:
                warnings.append(f"Gate 6 (Blueprint Drift): Slide {s_idx} declared {a2} but XML has no native chart.")
            if a3 in ("timing_radial_bloom", "onclick_trigger_drawer_or_quiz") and not f["has_timing"]:
                warnings.append(f"Gate 6 (Blueprint Drift): Slide {s_idx} declared {a3} but XML has no <p:timing> animation.")

    return {
        "errors": errors,
        "warnings": warnings,
        "metrics": {
            "slide_count": len(feats),
            "uniform_card_grid_slides": uniform_grid_slides,
            "unique_bg_states": sorted(bg_states),
            "modalities": sorted(modalities),
            "card_shape_share": round(total_cards / total_non_text, 3) if total_non_text else 0.0,
            "history_overlap_ratio": round(hist_overlap_ratio, 3),
            "slide_fingerprints": deck_fps,
        },
    }


def record_history(
    history_path: Path,
    deck_name: str,
    slide_fingerprints: list[str],
    blueprint: dict[str, Any] | None = None,
) -> None:
    idea_ids: list[str] = []
    a1_a2_pairs: list[list[str]] = []
    if blueprint:
        for s in blueprint.get("slides") or []:
            idea_ids.extend(s.get("synthesized_idea_ids") or [])
            pr = s.get("primitives") or {}
            if pr.get("A1_spatial_topology") and pr.get("A2_visual_focal_device"):
                a1_a2_pairs.append([pr["A1_spatial_topology"], pr["A2_visual_focal_device"]])
    entry = {
        "timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
        "deck_name": deck_name,
        "slide_fingerprints": slide_fingerprints,
        "idea_ids": sorted(set(idea_ids)),
        "a1_a2_pairs": a1_a2_pairs,
    }
    history_path.parent.mkdir(parents=True, exist_ok=True)
    with history_path.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(entry, ensure_ascii=False) + "\n")


def main() -> None:
    parser = argparse.ArgumentParser(description="Run v9.0 Anti-Template & Visual-Diversity Gates on a PPTX deck.")
    parser.add_argument("pptx", type=Path, help="Path to .pptx/.potx/.pptm/.ppsx file")
    parser.add_argument("--blueprint", type=Path, default=None, help="Optional blueprint.json for reality check & morph_group_id.")
    parser.add_argument("--history", type=Path, default=_DEFAULT_HISTORY, help="Path to .ppt_history.jsonl.")
    parser.add_argument("--record-history", action="store_true", help="Append passed deck fingerprints to history ledger.")
    parser.add_argument("--allow-edit-existing", action="store_true", help="Skip Gate 5 template-cloning check (only for user-supplied file surgery).")
    parser.add_argument("--strict", action="store_true", help="Treat warnings as fatal errors.")
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON report.")
    args = parser.parse_args()

    if not args.pptx.is_file():
        sys.exit(f"Error: file not found: {args.pptx}")

    bp = json.loads(args.blueprint.read_text(encoding="utf-8")) if args.blueprint and args.blueprint.is_file() else None
    files = _read_package_map(args.pptx)
    report = audit_anti_template(
        files,
        blueprint=bp,
        history_path=args.history,
        allow_edit_existing=args.allow_edit_existing,
    )

    errors = report["errors"]
    warnings = report["warnings"]
    passed = not errors and (not args.strict or not warnings)

    if passed and args.record_history:
        record_history(args.history, args.pptx.name, report["metrics"]["slide_fingerprints"], blueprint=bp)

    if args.json:
        print(json.dumps({"passed": passed, **report}, ensure_ascii=False, indent=2))
        sys.exit(0 if passed else 1)

    for w in warnings:
        print(f"WARNING - {w}")
    for e in errors:
        print(f"ERROR - {e}")

    m = report["metrics"]
    if passed:
        print(
            f"PASSED - anti_template_gate ({m['slide_count']} slides, "
            f"modalities={m['modalities']}, bg_states={len(m['unique_bg_states'])}, "
            f"0 errors, {len(warnings)} warning(s))"
        )
        sys.exit(0)
    else:
        print(f"FAILED - anti_template_gate ({len(errors)} error(s), {len(warnings)} warning(s))")
        sys.exit(1)


if __name__ == "__main__":
    main()
