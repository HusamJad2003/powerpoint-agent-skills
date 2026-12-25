---
name: ppt-morph-transition-mastery
description: "PowerPoint Morph transitions, !! matching, Fly-In ladders, carousels, and <p159:morph> XML."
---

# PowerPoint Morph Transition Mastery

Precision bespoke Morph choreography across blank-canvas slides using **`!!` matching**, 3 official modes, `morph_group_id` continuity, and schema-valid **`<p159:morph>`** OOXML via `ooxml_primitives.py`.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md)
> **Zero-Template Mandate (`v9.0`):** Never clone `.pptx`/`.potx` templates, never call `scene_composer.py` presets, and never repeat a card/column skeleton across slides or projects. Every deck starts from a blank 16:9 canvas with Brand DNA tokens only, synthesizes bespoke A1–A6 primitives from the 830-idea bank (`idea_bank.py --synthesize`) into a validated `blueprint.json` (`blueprint_gate.py`), builds from scratch with `ooxml_primitives.py`, and must pass `anti_template_gate.py` + `office/validate.py --strict`.

## Bespoke Morph Synthesis & Idea-DNA (45 Bank Ideas)
- **Idea Bank Link (`45` mapped ideas):** Synthesize bespoke Morph choreography from `data/powerpoint_ideas_bank.json` via `python scripts/pptx_toolkit/idea_bank.py --synthesize --topic "<topic>" --slides N` (maps to **A3 Motion & OOXML Mechanic**: `!!` Morph Camera Pan/Zoom, Split-Crop Curtain, and **A1 Spatial Topology**: Off-Canvas Panoramic Strip, Interlocking Drawer/Spine, Radial/Orbital Field).
- **Mandatory `morph_group_id` Continuity:** Declare `morph_group_id` in `blueprint.json` for every intentional multi-frame `!!` Morph sequence so `anti_template_gate.py` exempts deliberate frame-to-frame continuity while still enforcing unique `(A1, A2)` across unrelated slides.
- **Programmatic Build:** Inject `<mc:AlternateContent><p159:morph/>` + `<p:fade/>` fallback exclusively via layout-agnostic `scripts/pptx_toolkit/ooxml_primitives.py` — never call `scene_composer.py` canned presets.

## When to Use
- Bespoke hero focal expansions, staggered off-canvas Fly-In ladders, Crop-Expand photo zooms, Liquid-Wave Sidebars, Accordion Tabs, Sliding Drawers, Timeline Wheels, or Object Spotlights built from scratch.
- Programmatic `<mc:AlternateContent><p159:morph/>` XML injection with `<p:fade/>` fallback via `ooxml_primitives.py`.

## Golden Rules & Guards
- **Strict `1:1` ASCII `!!` IDs** in `Selection Pane` per slide (zero duplicates); park outgoing/incoming objects **off-canvas** (never delete them).
- **Timing sweet spots:** `0.50–0.80 s` snappy UI · `0.80–1.10 s` standard · `1.00–1.50 s` wheel; enable Morph on reverse slides for live Q&A.
- **Complete Sequence Traversal Law:** Never show 5 orbiting nodes, 4 quarters, 4 drawers, or 3 tabs and stop halfway — emit **1 Morph slide per sibling** (`validate.py --strict` checks this!).
- **RTL/BiDi & Chart Axis Rule:** Split mixed Latin/codes into `lang="en-US"` runs vs Arabic `lang="ar-SA"`; replace ASCII `(...)` in Arabic chart axes with **` · `** or **` — `** (prevents `((` flips!).
- **CRITICAL script rule:** **NEVER** use `Morph: Characters` (`byChar`) on Arabic/Urdu/Persian or Indic conjuncts — use `byObject` or `byWord` (`byWord`/`byObject` for CJK).
- **RTL:** Mirror Sidebars right, Tab spines right→left, Drawers from right, Wheels CCW; group wheels (`Ctrl+G`) before rotating; test `Shift+F5`.

## Full Reference
- [morph-rules-and-choreography.md](./references/morph-rules-and-choreography.md) — 3 modes, timing benchmarks, patterns, OOXML & archived skill guide.
