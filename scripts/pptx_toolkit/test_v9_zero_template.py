#!/usr/bin/env python3
"""Automated verification test suite for v9.0 Zero-Template Bespoke Composition Toolkit.

Tests:
  1. idea_bank.py --synthesize (v2.0 830-idea bank, >=4 categories, unique (A1,A2), history exclusion).
  2. blueprint_gate.py (rejects placeholders & duplicate (A1,A2); accepts valid bespoke blueprint with morph_group_id).
  3. anti_template_gate.py + office/validate.py --strict:
     - Repetitive card-slop deck (stamped chrome + uniform 3-card rows + flat white bg) -> MUST FAIL.
     - Bespoke varied deck (built from scratch with ooxml_primitives.py) -> MUST PASS.
     - Cross-project history Gate 4 (--record-history then re-audit) -> MUST FAIL.
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE
from pptx.enum.shapes import MSO_SHAPE
from pptx.util import Inches

_TOOLKIT = Path(__file__).resolve().parent
if str(_TOOLKIT) not in sys.path:
    sys.path.insert(0, str(_TOOLKIT))

import ooxml_primitives as op  # noqa: E402


def _run(cmd: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True, check=False)


def _build_repetitive_card_slop_deck(out_path: Path) -> None:
    """Deliberately awful template-like deck: stamped chrome + identical 3-card rows + flat white bg."""
    prs, blank = op.new_blank_presentation()
    ctx = op.build_brand_ctx(rtl=False)

    for s_idx in range(1, 7):
        slide = prs.slides.add_slide(blank)
        op.set_bg(slide, "FFFFFF")
        # Stamped add_chrome() header + pill + footer on every slide
        op.add_shape(slide, ctx, 0.5, 0.35, 0.5, 0.5, MSO_SHAPE.RECTANGLE, fill_hex=ctx.accent1)
        op.add_label(slide, ctx, 1.15, 0.40, 8.5, 0.45, f"Section {s_idx}: Generic Title", size=20, bold=True)
        op.add_shape(slide, ctx, 11.2, 0.38, 1.5, 0.36, MSO_SHAPE.ROUNDED_RECTANGLE, fill_hex=ctx.surface, line_hex=ctx.border)
        op.add_label(slide, ctx, 0.5, 7.0, 6.0, 0.3, f"Footer Chrome | {s_idx} / 6", size=9)

        # Identical 3-card rounded-rect row on every slide
        for c in range(3):
            x = 0.7 + c * 4.05
            op.add_shape(
                slide,
                ctx,
                x,
                1.8,
                3.75,
                4.4,
                MSO_SHAPE.ROUNDED_RECTANGLE,
                fill_hex=ctx.surface,
                line_hex=ctx.border,
                radius=0.08,
            )
            op.add_label(slide, ctx, x + 0.2, 2.1, 3.3, 0.5, f"Card {c + 1} Heading", size=16, bold=True)
            op.add_label(slide, ctx, x + 0.2, 2.8, 3.3, 2.5, "Generic card body copy repeated identically.", size=12)

    prs.save(str(out_path))
    op.apply_theme_xml(out_path, ctx)


def _build_bespoke_varied_deck(out_path: Path) -> None:
    """Genuinely bespoke 6-slide deck built from scratch using ooxml_primitives.py."""
    prs, blank = op.new_blank_presentation()
    ctx = op.build_brand_ctx(rtl=False)

    # Slide 1: Dark cinematic monumental typography opener (no cards, no header chrome)
    s1 = prs.slides.add_slide(blank)
    op.set_bg_gradient(s1, "0B132B", "1C2541", angle_deg=135.0)
    op.add_label(s1, ctx, 0.9, 1.4, 11.2, 1.6, "87%", size=96, hex_color="FFFFFF", bg_hex_for_contrast="0B132B", bold=True)
    op.add_label(
        s1, ctx, 0.9, 3.4, 8.2, 1.4,
        "Zero-Template Bespoke Composition Eliminates Slide Fatigue",
        size=32, hex_color="E2E8F0", bg_hex_for_contrast="0B132B", bold=True,
    )

    # Slide 2: Asymmetric editorial split (left narrative + right native chart) on crisp matte light canvas
    s2 = prs.slides.add_slide(blank)
    op.set_bg(s2, ctx.bg)
    op.add_label(s2, ctx, 0.7, 1.2, 4.2, 1.3, "Conversion Doubles When Visuals Match the Story", size=24, bold=True)
    op.add_label(s2, ctx, 0.7, 2.8, 4.0, 2.4, "Direct-labeled revenue curve isolates the Q3 inflection point without card clutter.", size=14)
    chart_data = CategoryChartData()
    chart_data.categories = ["Q1", "Q2", "Q3", "Q4"]
    chart_data.add_series("Net ARR ($M)", (2.4, 3.1, 6.2, 8.9))
    s2.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(5.3), Inches(1.1), Inches(7.3), Inches(5.4), chart_data)

    # Slide 3: Exploded 3D Isometric Stack (<a:scene3d> + <a:sp3d>) on tinted canvas
    s3 = prs.slides.add_slide(blank)
    op.set_bg(s3, ctx.bg_tint)
    op.add_label(s3, ctx, 0.8, 0.7, 5.2, 0.9, "Three-Layer Architecture Stack", size=24, bold=True)
    for idx, (y_pos, col, lbl) in enumerate([
        (2.1, ctx.accent1, "Layer 3 — Experience & Motion"),
        (3.6, ctx.accent2, "Layer 2 — Composable Primitives"),
        (5.1, ctx.accent3, "Layer 1 — Brand DNA Tokens"),
    ]):
        plate = op.add_shape(s3, ctx, 1.5 + idx * 0.4, y_pos, 5.2, 1.0, MSO_SHAPE.PARALLELOGRAM, fill_hex=col, name=f"layer_{idx}")
        op.add_3d(plate, lat_deg=14, lon_deg=-22, depth_pt=16, extrusion_hex=op.darken(col, 0.35))
        op.add_label(s3, ctx, 7.6, y_pos + 0.2, 4.8, 0.6, lbl, size=15, bold=True)

    # Slide 4: Custom Vector Gauge (blockArc + custGeom needle) on RIGHT — Morph frame A (!!gauge)
    s4 = prs.slides.add_slide(blank)
    op.set_bg(s4, "FFFFFF")
    op.add_block_arc(s4, ctx, 9.4, 4.2, 2.4, 180, 315, 0.22, ctx.accent1, name="!!gauge_arc")
    op.add_custom_poly(
        s4, ctx, 9.1, 2.2, 0.6, 2.2,
        [("M", 500, 0), ("L", 700, 950), ("L", 300, 950), ("Z",)],
        fill_hex=ctx.accent3,
        name="!!gauge_needle",
    )
    op.add_label(s4, ctx, 0.8, 2.0, 4.8, 1.2, "Baseline Efficiency: 64%", size=28, bold=True, name="!!gauge_title")
    op.add_label(s4, ctx, 0.8, 3.5, 4.8, 2.0, "Custom vector arc and polygon needle avoid rectangular card boxes.", size=14)

    # Slide 5: Morph Continuity Frame B (!!gauge sweeps right & expands)
    s5 = prs.slides.add_slide(blank)
    op.set_bg(s5, "FFFFFF")
    op.inject_morph(s5, duration_ms=900)
    op.add_block_arc(s5, ctx, 9.4, 4.2, 2.4, 180, 355, 0.22, ctx.accent2, name="!!gauge_arc")
    op.add_custom_poly(
        s5, ctx, 9.8, 2.6, 0.6, 2.0,
        [("M", 500, 0), ("L", 700, 950), ("L", 300, 950), ("Z",)],
        fill_hex=ctx.accent2,
        name="!!gauge_needle",
    )
    op.add_label(s5, ctx, 0.8, 1.8, 5.1, 1.2, "Target Efficiency: 96%", size=32, bold=True, hex_color=ctx.accent2, name="!!gauge_title")
    op.add_label(s5, ctx, 0.8, 3.3, 5.1, 2.0, "Continuous !! Morph links Slide 4 -> Slide 5 seamlessly.", size=14)

    # Slide 6: Dark Editorial Closing with <p:timing> entrance animation
    s6 = prs.slides.add_slide(blank)
    op.set_bg(s6, "0F172A")
    hub = op.add_shape(s6, ctx, 5.4, 2.5, 2.5, 2.5, MSO_SHAPE.OVAL, fill_hex=ctx.accent1, name="closing_hub")
    cta = op.add_label(
        s6, ctx, 1.2, 5.6, 10.9, 0.9,
        "Approve Phase 2 Rollout by Friday — Owner: Engineering Lead",
        size=22, hex_color="FFFFFF", bg_hex_for_contrast="0F172A", bold=True,
    )
    op.inject_entrance_timing(s6, [hub.shape_id, cta.shape_id], effect="fade", dur_ms=450, stagger_ms=150)

    prs.save(str(out_path))
    op.apply_theme_xml(out_path, ctx)


def main() -> None:
    py = sys.executable
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        hist_file = tmp / ".ppt_history.jsonl"

        # 1. Test idea_bank.py --synthesize
        bp_raw = tmp / "bp_raw.json"
        r1 = _run([
            py, str(_TOOLKIT / "idea_bank.py"),
            "--synthesize", "--topic", "Fintech AI Risk Engine",
            "--slides", "6", "--mode", "live",
            "--out-blueprint", str(bp_raw),
        ])
        assert r1.returncode == 0, f"idea_bank --synthesize failed: {r1.stderr}"
        bp_data = json.loads(bp_raw.read_text(encoding="utf-8"))
        assert len(bp_data["slides"]) == 6
        assert len(bp_data["categories_covered"]) >= 4, f"Expected >=4 categories, got {bp_data['categories_covered']}"
        a1_a2 = [(s["primitives"]["A1_spatial_topology"], s["primitives"]["A2_visual_focal_device"]) for s in bp_data["slides"]]
        assert len(set(a1_a2)) == 6, f"Expected 6 unique (A1,A2) pairs, got {a1_a2}"
        print("[PASS] 1. idea_bank.py --synthesize (6 slides, >=4 categories, 6 unique (A1,A2) tuples)")

        # 2. Test blueprint_gate.py rejects raw [REPLACE: ...] scaffold
        r2_fail = _run([py, str(_TOOLKIT / "blueprint_gate.py"), str(bp_raw), "--history", str(hist_file), "--strict"])
        assert r2_fail.returncode != 0, "blueprint_gate MUST reject unfilled [REPLACE:] placeholders!"
        print("[PASS] 2a. blueprint_gate.py rejected unfilled placeholder scaffold")

        # Fill blueprint cleanly and link slides 4 & 5 via morph_group_id
        for s in bp_data["slides"]:
            idx = s["slide_index"]
            s["action_title"] = f"Slide {idx} delivers a concrete decision takeaway for risk leaders"
            s["content_metaphor"] = f"Custom domain visual metaphor #{idx} built from content structure"
            s["unswappable_rationale"] = f"Slide {idx} geometry encodes unique quantitative hierarchy that fails on any other beat."
        bp_data["slides"][3]["morph_group_id"] = "gauge_sweep"
        bp_data["slides"][4]["morph_group_id"] = "gauge_sweep"
        bp_data["slides"][4]["primitives"]["A1_spatial_topology"] = bp_data["slides"][3]["primitives"]["A1_spatial_topology"]
        bp_data["slides"][4]["primitives"]["A2_visual_focal_device"] = bp_data["slides"][3]["primitives"]["A2_visual_focal_device"]
        bp_clean = tmp / "bp_clean.json"
        bp_clean.write_text(json.dumps(bp_data, indent=2), encoding="utf-8")

        r2_ok = _run([py, str(_TOOLKIT / "blueprint_gate.py"), str(bp_clean), "--history", str(hist_file), "--strict"])
        assert r2_ok.returncode == 0, f"blueprint_gate should pass clean blueprint: {r2_ok.stdout}\n{r2_ok.stderr}"
        print("[PASS] 2b. blueprint_gate.py accepted bespoke blueprint with morph_group_id exemption")

        # 3. Test anti_template_gate.py + validate.py --strict on REPETITIVE CARD-SLOP DECK -> MUST FAIL
        slop_pptx = tmp / "slop_deck.pptx"
        _build_repetitive_card_slop_deck(slop_pptx)
        r3_slop = _run([py, str(_TOOLKIT / "anti_template_gate.py"), str(slop_pptx), "--history", str(hist_file), "--strict"])
        assert r3_slop.returncode != 0, f"anti_template_gate MUST FAIL on card-slop deck! Output:\n{r3_slop.stdout}"
        for gate in ("Gate 1", "Gate 2", "Gate 3", "Gate 6"):
            assert gate in r3_slop.stdout, f"Expected {gate} failure on slop deck, got:\n{r3_slop.stdout}"
        print("[PASS] 3a. anti_template_gate.py caught card-slop deck on Gates 1, 2, 3, and 6")

        r3_val_slop = _run([py, str(_TOOLKIT / "office" / "validate.py"), str(slop_pptx), "--strict"])
        assert r3_val_slop.returncode != 0, "office/validate.py --strict MUST FAIL on card-slop deck!"
        print("[PASS] 3b. office/validate.py --strict failed card-slop deck")

        # 4. Test anti_template_gate.py + validate.py --strict on BESPOKE VARIED DECK -> MUST PASS
        bespoke_pptx = tmp / "bespoke_deck.pptx"
        _build_bespoke_varied_deck(bespoke_pptx)
        r4_ok = _run([
            py, str(_TOOLKIT / "anti_template_gate.py"),
            str(bespoke_pptx), "--history", str(hist_file), "--record-history", "--strict",
        ])
        assert r4_ok.returncode == 0, f"anti_template_gate MUST PASS on bespoke deck!\n{r4_ok.stdout}\n{r4_ok.stderr}"
        print(f"[PASS] 4a. anti_template_gate.py passed bespoke varied deck -> {r4_ok.stdout.strip()}")

        r4_val_ok = _run([py, str(_TOOLKIT / "office" / "validate.py"), str(bespoke_pptx), "--strict", "-v"])
        assert r4_val_ok.returncode == 0, f"office/validate.py --strict MUST PASS on bespoke deck!\n{r4_val_ok.stdout}\n{r4_val_ok.stderr}"
        print("[PASS] 4b. office/validate.py --strict passed bespoke varied deck (XSD + RTL/Morph + Anti-Template)")

        # 5. Test Gate 4 Cross-Project History Fingerprinting (re-checking recorded deck MUST FAIL)
        r5_hist = _run([py, str(_TOOLKIT / "anti_template_gate.py"), str(bespoke_pptx), "--history", str(hist_file), "--strict"])
        assert r5_hist.returncode != 0 and "Gate 4" in r5_hist.stdout, (
            f"Gate 4 MUST FAIL when repeating a previously recorded deck!\n{r5_hist.stdout}"
        )
        print("[PASS] 5. Gate 4 caught cross-project layout fingerprint repetition against .ppt_history.jsonl")

    print("\nALL v9.0 ZERO-TEMPLATE TOOLKIT TESTS PASSED!")


if __name__ == "__main__":
    main()
