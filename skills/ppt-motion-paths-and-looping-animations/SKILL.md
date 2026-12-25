---
name: ppt-motion-paths-and-looping-animations
description: PowerPoint Motion Paths, easing physics, waterfall delays, Audio Bookmark loops, charts.
---

# Motion Paths, Easing Physics & Loops

Calibrated bespoke Motion Paths, **Waterfall Delays**, seamless **Audio Bookmark** loops, rolling-wheel rigs, and chart reveals authored from scratch via `<p:timing>` and `ooxml_primitives.py`.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md)
> **Zero-Template Mandate (`v9.0`):** Never clone `.pptx`/`.potx` templates, never call `scene_composer.py` presets, and never repeat a card/column skeleton across slides or projects. Every deck starts from a blank 16:9 canvas with Brand DNA tokens only, synthesizes bespoke A1–A6 primitives from the 830-idea bank (`idea_bank.py --synthesize`) into a validated `blueprint.json` (`blueprint_gate.py`), builds from scratch with `ooxml_primitives.py`, and must pass `anti_template_gate.py` + `office/validate.py --strict`.

## Bespoke Timing & Path Synthesis (71 Bank Ideas)
- **Idea Bank Link (`71` mapped ideas):** Pull bespoke motion & loop DNA from `data/powerpoint_ideas_bank.json` via `python scripts/pptx_toolkit/idea_bank.py --synthesize --topic "<topic>" --slides N` (maps to **A3 Motion & OOXML Mechanic**: `<p:timing>` Radial Bloom, Audio-Bookmark Loop, By-Series Chart Build, Kinetic Type Waterfall/Swivel).
- **Zero Canned Presets:** Author `<p:timing>` motion paths, easing physics, and trigger graphs directly from scratch using `scripts/pptx_toolkit/ooxml_primitives.py` tailored to the slide's `content_metaphor` in `blueprint.json` — never invoke `scene_composer.py` presets or uniform card-cascade boilerplate.

## When to Use
- Bespoke executive waterfall cascades (`Delay = i × 0.08–0.12 s`), bouncy entrances, or continuous float loops on custom spatial layouts.
- Multi-step looping scenes (Audio Bookmark Hack), 3D orbiting agenda ellipses, or `v = π·D / T` rolling-wheel roads.

## Easing Math & Guards
- **Hard easing constraint:** `Smooth start + Smooth end <= Duration` (or `Bounce end`); **NEVER** combine `Smooth end` + `Bounce end`. Executive default: `Smooth End 0.25–0.50 s`; playful: `Bounce End 0.25–0.40 s`.
- **Stacking & origins:** Always use **`Add Animation`** with `Appear (With Previous)` pre-hide; drag **only the red endpoint dot** when reversing Motion Paths; use **Audio Bookmark Hack** (never unsynced `Repeat`) for multi-step loops; `Smooth Start/End = 0` on rolling wheels.
- **RTL & business restraint:** Mirror horizontal paths/cascades/wipes right→left; zero `Bounce`/`Swivel` on financial bars; pad masked text for diacritics/CJK.

## Full Reference
- [timing-physics-and-chart-animations.md](./references/timing-physics-and-chart-animations.md) — Physics tables, bookmark hack, wheel math & archived skill guide.
