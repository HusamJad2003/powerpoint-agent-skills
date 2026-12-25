---
name: ppt-3d-showcase-deck-generator
description: python-pptx 22-slide PowerPoint Morph/3D showcase generator with GIF and PNG export.
---

# 3D Motion Showcase Deck Generator (Reference Demo ONLY)

> **REFERENCE DEMO ONLY — NEVER CLONE AS A PROJECT TEMPLATE:** The bundled 22-slide `generate_showcase_deck.py` script and `templates/PowerPoint_3D_Motion_Showcase.pptx` exist **strictly as an inspectable mechanical reference and export demo** (for studying OOXML Morph/3D mechanics and testing COM PNG/GIF export). **NEVER** clone, unpack, or reuse this 22-slide deck as a starter template for any real user project.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md)
> **Zero-Template Mandate (`v9.0`):** Never clone `.pptx`/`.potx` templates, never call `scene_composer.py` presets, and never repeat a card/column skeleton across slides or projects. Every deck starts from a blank 16:9 canvas with Brand DNA tokens only, synthesizes bespoke A1–A6 primitives from the 830-idea bank (`idea_bank.py --synthesize`) into a validated `blueprint.json` (`blueprint_gate.py`), builds from scratch with `ooxml_primitives.py`, and must pass `anti_template_gate.py` + `office/validate.py --strict`.

## Blueprint-Driven Bespoke Synthesis Workflow (Production Projects)
1. **Synthesize Idea-DNA:** Run `python scripts/pptx_toolkit/idea_bank.py --synthesize --topic "<topic>" --slides N` to select bespoke A1–A6 primitives from the 830-idea bank.
2. **Contract & Gate:** Author `blueprint.json` with unique `(A1, A2)` per slide, `content_metaphor`, `unswappable_rationale`, and `morph_group_id` for intentional multi-frame Morph pairs; validate with `blueprint_gate.py`.
3. **Build From Scratch:** Start from a blank 16:9 `Presentation()` canvas with Brand DNA tokens only and compose bespoke `<p159:morph>`, `<a:scene3d>`, `<a:sp3d>`, and custom `<a:custGeom>` geometry using `scripts/pptx_toolkit/ooxml_primitives.py`.
4. **Verify:** Pass `anti_template_gate.py` + `office/validate.py --strict` before COM PNG/GIF export.

## Reference Demo Only (Mechanical Study & Export Verification)
- **8 Reference Mechanics (22 demo slides):** Liquid-Wave Sidebar · Accordion Tabs · Sliding Drawers · Orbiting Agenda · Neumorphic UI · Hanging Frames · Ratio Gauges · 3D Glass Tubes / Card Flip — study their OOXML recipes in `references/visual-results-explained.md`, never clone the deck.
- **Run demo via shell ONLY when testing export/mechanics (never paste `.py` into context):** `python scripts/generate_showcase_deck.py --output out.pptx` (use bundled COM script for `1920×1080` PNGs + `800px` `12 fps` GIFs).

## Technical & Verification Guards
- **Exact integrity:** `z.testzip() is None` · **`Slides: 22`** · **`Morph transitions: 13`** (slides `2,3,5,6,8,9,11,12,14,16,17,19,21`) · angles normalized `[0..21600000)` · `<mc:AlternateContent><p159:morph>` after `<p:clrMapOvr>` · `1:1` `!!` IDs.
- **RTL & COM safety:** Mirror Beziers/Accordion/Drawers, counter-rotate Orbit ellipse, `rtl="1"`, `a:cs`/`a:ea`, keep `byObject`. Wrap COM in `try/finally` (`Close`, `Quit`, `ReleaseComObject`); rename PNGs by trailing `(\d+)$`; cap GIFs `< 2.5 MB`.

## Full Reference & Script
- [visual-results-explained.md](./references/visual-results-explained.md) — Demo specs, export commands, palette notes & archived skill guide.
- `./scripts/generate_showcase_deck.py` — Bundled generator (`25,312` c/4 tokens; **execute via shell**).
