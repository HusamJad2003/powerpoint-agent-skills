---
name: ppt-morph-transition-mastery
description: "PowerPoint Morph transitions, !! matching, Fly-In ladders, carousels, and <p159:morph> XML."
---

# PowerPoint Morph Transition Mastery

Precision Morph choreography across slides using **`!!` matching**, 3 official modes, and schema-valid **`<p159:morph>`** OOXML.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md)

## When to Use
- Hero card expands, staggered off-canvas Fly-In ladders, Crop-Expand photo zooms, Liquid-Wave Sidebars, Accordion Tabs, Sliding Drawers, Timeline Wheels, or Object Spotlights.
- Programmatic `<mc:AlternateContent><p159:morph/>` XML injection with `<p:fade/>` fallback.

## Golden Rules & Guards
- **Strict `1:1` ASCII `!!` IDs** in `Selection Pane` per slide (zero duplicates); park outgoing/incoming objects **off-canvas** (never delete them).
- **Timing sweet spots:** `0.50–0.80 s` snappy UI · `0.80–1.10 s` standard · `1.00–1.50 s` wheel; enable Morph on reverse slides for live Q&A.
- **Complete Sequence Traversal Law:** Never show 5 orbiting nodes, 4 quarters, 4 drawers, or 3 tabs and stop halfway — emit **1 Morph slide per sibling** (`validate.py --strict` checks this!).
- **RTL/BiDi & Chart Axis Rule:** Split mixed Latin/codes into `lang="en-US"` runs vs Arabic `lang="ar-SA"`; replace ASCII `(...)` in Arabic chart axes with **` · `** or **` — `** (prevents `((` flips!).
- **CRITICAL script rule:** **NEVER** use `Morph: Characters` (`byChar`) on Arabic/Urdu/Persian or Indic conjuncts — use `byObject` or `byWord` (`byWord`/`byObject` for CJK).
- **RTL:** Mirror Sidebars right, Tab spines right→left, Drawers from right, Wheels CCW; group wheels (`Ctrl+G`) before rotating; test `Shift+F5`.

## Full Reference
- [morph-rules-and-choreography.md](./references/morph-rules-and-choreography.md) — 3 modes, timing benchmarks, patterns, OOXML & archived skill guide.
