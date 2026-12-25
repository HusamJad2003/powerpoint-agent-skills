---
name: ppt-merge-shapes-and-image-masking
description: PowerPoint bespoke A2 Merge Shapes, Text/Photo Masking, custGeom vector cutouts, and Remove Background.
---

# PowerPoint Merge Shapes & Image Masking (`v9.0`)

Bespoke **A2 visual focal craft**: Boolean vector geometry (`Union`, `Combine`, `Fragment`, `Intersect`, `Subtract`), **Text & Photo Masking**, programmatic **`<a:custGeom>`** paths, and `Remove Background` cutouts — built fresh per slide instead of Slide Master placeholder templates.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) · **Idea Bank (`22` mapped ideas):** `python scripts/pptx_toolkit/idea_bank.py --synthesize --skill ppt-merge-shapes-and-image-masking`

## Zero-Template Mandate (`v9.0`)
Never clone `.pptx`/`.potx` templates, never call `scene_composer.py` presets, and never repeat a card/column skeleton across slides or projects. Every deck starts from a blank 16:9 canvas with Brand DNA tokens only, synthesizes bespoke A1–A6 primitives from the 830-idea bank (`idea_bank.py --synthesize`) into a validated `blueprint.json` (`blueprint_gate.py`), builds from scratch with `ooxml_primitives.py`, and must pass `anti_template_gate.py` + `office/validate.py --strict`.

## When to Use (A2 Visual Focal Devices)
- Magazine-editorial **Text/Video-in-Mask** covers, **Cutout Z-Overlap** portraits (`Remove Background`), unified multi-shape photo mosaics, or custom Bezier (`Edit Points` / `<a:custGeom>`) dividers.
- On-slide bespoke vector/photo silhouettes that replace plain rectangular image boxes (avoid pre-baked Slide Master placeholder templates unless editing a user-supplied existing file).
- Note: `Merge Shapes` is **Desktop PowerPoint only**; for programmatic Python/OOXML decks, emit native `<a:custGeom>` + `<a:blipFill>` via `ooxml_primitives.py`.

## Golden Rules & Guards
- **Selection order controls the result:** Cutout = `Shape 1st → Text 2nd` (`Subtract`/`Combine`); Custom crop = `Photo/Shape 1st → Mask 2nd` (`Intersect`).
- **Pre-merge safety:** Spellcheck, verify diacritics/ligatures, and keep a **hidden editable text backup** (`Selection Pane` Eye off) before merging freezes vector paths.
- **Script rules:** Never break cursive RTL ligatures with spaces/tracking; use bold geometric sans/Gothic so CJK counters stay open; mirror slices/waves right→left for RTL; use `Morph: Objects` (never `byChar`).
- **Verify:** Zero stray outlines, hairline seams, or stretched photo aspect ratios; strong contrast at Slide Show scale; `anti_template_gate.py` + `office/validate.py --strict`.

## Full Reference
- [merge-shapes-and-masking-recipes.md](./references/merge-shapes-and-masking-recipes.md) — Boolean matrix, mosaics, Edit Points, `<a:custGeom>` & archived skill guide.
