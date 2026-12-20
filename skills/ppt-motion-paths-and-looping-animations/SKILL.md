---
name: ppt-motion-paths-and-looping-animations
description: PowerPoint Motion Paths, easing physics, waterfall delays, Audio Bookmark loops, charts.
---

# Motion Paths, Easing Physics & Loops

Calibrated bouncy Motion Paths, **Waterfall Delays**, seamless **Audio Bookmark** loops, rolling-wheel rigs, and chart reveals.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md)

## When to Use
- Smooth executive waterfall card cascades (`Delay = i × 0.08–0.12 s`), bouncy entrances, or continuous float loops.
- Multi-step looping scenes (Audio Bookmark Hack), 3D orbiting agenda ellipses, or `v = π·D / T` rolling-wheel roads.

## Easing Math & Guards
- **Hard easing constraint:** `Smooth start + Smooth end <= Duration` (or `Bounce end`); **NEVER** combine `Smooth end` + `Bounce end`. Executive default: `Smooth End 0.25–0.50 s`; playful: `Bounce End 0.25–0.40 s`.
- **Stacking & origins:** Always use **`Add Animation`** with `Appear (With Previous)` pre-hide; drag **only the red endpoint dot** when reversing Motion Paths; use **Audio Bookmark Hack** (never unsynced `Repeat`) for multi-step loops; `Smooth Start/End = 0` on rolling wheels.
- **RTL & business restraint:** Mirror horizontal paths/cascades/wipes right→left; zero `Bounce`/`Swivel` on financial bars; pad masked text for diacritics/CJK.

## Full Reference
- [timing-physics-and-chart-animations.md](./references/timing-physics-and-chart-animations.md) — Physics tables, bookmark hack, wheel math & archived skill guide.
