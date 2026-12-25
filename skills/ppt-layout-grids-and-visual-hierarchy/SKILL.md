---
name: ppt-layout-grids-and-visual-hierarchy
description: PowerPoint 12-column grids, Bento cards, whitespace ratios, RTL eye-tracking, optical alignment.
---

# Layout Grids & Visual Hierarchy

Precision **12-column / `1.5 cm` grids**, Bento cards, **`>= 30%` whitespace**, RTL-mirrored eye-tracking, and optical alignment.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md)

## When to Use
- Structuring balanced `16:9` wireframes, Bento grids, comparison cards, and photo-text splits.
- Rebalancing crowded slides for clear focal points, rhythm, and consistent gutters.
- Mirroring F/Z reading paths, anchor rails, and timelines for Arabic/Hebrew RTL decks.

## Core Rules & Guards
- **Grid lock:** `16:9` (`33.867 × 19.05 cm`), `1.5 cm` (`0.59"`) margin, `0.5 cm` gutter → `2.114 cm` × 12 cols; never eyeball placement.
- **Whitespace & rhythm:** Protect **`>= 30–40%`** empty canvas, **`<= 1`** message, **`<= 60`** prose words; **zero consecutive identical layouts** (except continuous Morph pairs).
- **Logo geometry match:** Read `brand_dna.json -> geometry_hints` (`sharp_architectural` `0–2 pt`, `balanced_corporate` `6 pt`, `organic_rounded` `12–16 pt`) + polarity/clearspace (`placement_ltr`/`placement_rtl`).
- **5-lever hierarchy:** Size (`>= 2.0×`), Weight, Contrast, Proximity (Gestalt), Isolation — skip boxes around plain bullets.
- **RTL mirror:** Flip F/Z entry points horizontally (top-right first, bottom-left exit) for Arabic/Hebrew; keep clocks/logos unmirrored.
- **Verify:** Optical check on play icons/pills, `Smart Guides` snap, 10-pt Clutter Audit.

## Full Reference
- [grids-whitespace-and-alignment.md](./references/grids-whitespace-and-alignment.md) — Grid math, 8 Bento layouts, hierarchy levers, RTL F/Z & 10-pt audit.
