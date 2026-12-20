---
name: ppt-color-theory-and-palettes
description: PowerPoint 60-30-10 color balance, harmonies, WCAG contrast, colorblind-safe palettes, 12-slot themes.
---

# Color Theory & Accessible Palettes

Editorial **60-30-10 balance**, harmonies, **WCAG 2.2 AA/AAA contrast**, colorblind-safe charts, and 12-slot theme XML.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md)

## When to Use
- Setting or auditing light/editorial deck palettes and anti-slop brand color systems.
- Extracting Hex palettes from logos/photos and mapping them to PowerPoint's 12-slot Theme XML.
- Making charts, status badges, and heatmaps safe for colorblind and grayscale viewers.

## Core Rules & Guards
- **60-30-10 & polarity:** Bright/editorial light canvas default (`60%` canvas, `30%` primary/cards, `10%` accent); dark only if requested — no dark-navy neon slop.
- **WCAG 2.2:** Body `>= 4.5:1` AA (`>= 7:1` AAA), large/UI `>= 3.0:1`; test buttons vs. canvas *and* `#FFFFFF` ink.
- **Colorblind safety:** Never red/green alone — pair Okabe-Ito or Blue/Orange ramps with icons, dashes, or labels.
- **Theme locks:** Map Hex slots to `dk1/lt1/dk2/lt2/accent1..6/hlink/folHlink` — zero rogue RGBs.
- **Verify:** Luminance audit, `View > Grayscale` pass, logo harmony check.

## Full Reference
- [color-palettes-and-wcag.md](./references/color-palettes-and-wcag.md) — 10 verified palettes, harmonies, WCAG math, Okabe-Ito, extraction & XML.
