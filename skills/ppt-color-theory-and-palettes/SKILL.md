---
name: ppt-color-theory-and-palettes
description: PowerPoint 60-30-10 color balance, harmonies, WCAG contrast, colorblind-safe palettes, 12-slot themes.
---

# Color Theory & Accessible Palettes

Editorial **60-30-10 balance**, harmonies, **WCAG 2.2 AA/AAA contrast**, colorblind-safe charts, and 12-slot theme XML.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md)

## When to Use
- Setting or auditing light/editorial deck palettes and anti-slop brand color systems.
- Extracting Hex Brand DNA from logos via [`scripts/pptx_toolkit/brand_dna.py`](../../scripts/pptx_toolkit/brand_dna.py) (`--out-theme theme.json --out-dna brand_dna.json`) and injecting 12-slot themes via `apply_theme.js`.
- Making charts, status badges, and heatmaps safe for colorblind and grayscale viewers.

## Core Rules & Guards
- **60-30-10 & polarity:** Bright/editorial light canvas default (`60%` canvas, `30%` primary/cards, `10%` accent); dark only if requested — no dark-navy neon slop.
- **WCAG 2.2:** Body `>= 4.5:1` AA (`>= 7:1` AAA), large/UI `>= 3.0:1`; test buttons vs. canvas *and* `#FFFFFF` ink.
- **Colorblind safety:** Never red/green alone — pair Okabe-Ito or Blue/Orange ramps with icons, dashes, or labels.
- **Theme locks:** Derive hue-tinted surfaces (`4%`/`8%`/`14%`) and lock `dk1/lt1/dk2/lt2/accent1..6/hlink/folHlink` — zero rogue stock Office blue/orange (`4472C4`/`ED7D31`/`5B9BD5`).
- **Verify:** `brand_dna.py --audit-pptx deck.pptx --brand-dna brand_dna.json --strict`, luminance audit & `View > Grayscale`.

## Full Reference
- [color-palettes-and-wcag.md](./references/color-palettes-and-wcag.md) — 10 verified palettes, harmonies, WCAG math, Okabe-Ito, extraction & XML.
