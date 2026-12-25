---
name: ppt-parallax-and-infinite-zoom
description: PowerPoint parallax cutout reveals, Split-Crop titles, Newspaper and Infinite Zoom Morph.
---

# Parallax Reveals, Split-Crop & Infinite Zoom

Bespoke multi-layer depth, broadcast **Split-Crop** laser titles, Newspaper Zoom, and chained **Infinite Zoom** Morph sequences synthesized from scratch on a blank 16:9 canvas.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md)
> **Zero-Template Mandate (`v9.0`):** Never clone `.pptx`/`.potx` templates, never call `scene_composer.py` presets, and never repeat a card/column skeleton across slides or projects. Every deck starts from a blank 16:9 canvas with Brand DNA tokens only, synthesizes bespoke A1–A6 primitives from the 830-idea bank (`idea_bank.py --synthesize`) into a validated `blueprint.json` (`blueprint_gate.py`), builds from scratch with `ooxml_primitives.py`, and must pass `anti_template_gate.py` + `office/validate.py --strict`.

## Bespoke Multi-Layer Parallax & Zoom Synthesis (15 Bank Ideas)
- **Idea Bank Link (`15` mapped ideas):** Synthesize bespoke depth-plane and zoom choreography from `data/powerpoint_ideas_bank.json` via `python scripts/pptx_toolkit/idea_bank.py --synthesize --topic "<topic>" --slides N`.
- **A1 / A3 Primitive Mapping:** Map every parallax or zoom sequence in `blueprint.json` to **A1 Spatial Topology** (`Multi-Plane Parallax Stage`, `Full-Bleed Cutout`, `Macro-Zoom Editorial Spread`) and **A3 Motion & OOXML Mechanic** (`3-Layer Differential Parallax`, `Split-Crop Curtain`, `!!` Morph Camera Pan/Zoom). Group multi-slide parallax/zoom chains under a shared `morph_group_id` and build `<p159:morph>` + Z-ordered layers via `scripts/pptx_toolkit/ooxml_primitives.py`.

## When to Use
- Bespoke 3-layer cutout parallax (text rising behind mountain/building peak + drifting cloud PNGs) or editorial scrolling parallax.
- Split-Crop broadcast title reveals (`Paste as Picture + Crop`) and Earth→Clouds→Postcard Infinite Zoom chains.

## Core Parameters & Guards
- **Z-order stack:** `Full Photo` → `Title Text` → `Cutout Foreground` → `PNG Clouds` (`4` varied diagonal exit vectors).
- **Speed & timing:** Differential center-scaling (`Ctrl+Shift`): **`BG 1.0× / Mid 1.6× / FG 2.2×`**; Morph `1.25–5.00 s` calm drift / `1.00–1.50 s` zoom punch; `On Mouse Click` off + `Advance Slide > After 00:00.00` on bridges; `Slide Zoom` reflection = `None`.
- **Script-safe Split-Crop:** Finalize spelling/diacritics/RTL shaping *before* `Paste as Picture`; keep original editable text **hidden** underneath (`Eye` off); pad crops for tall diacritics/CJK; mirror drift/laser right→left for RTL; zero `byChar`.

## Full Reference
- [parallax-and-split-crop-recipes.md](./references/parallax-and-split-crop-recipes.md) — Layer stacks, cutout tips, zoom chains & archived skill guide.
