---
name: ppt-merge-shapes-and-image-masking
description: PowerPoint Merge Shapes, Text Masking, photo fills, placeholders, and Remove Background.
---

# PowerPoint Merge Shapes & Image Masking

Boolean vector craft (`Union`, `Combine`, `Fragment`, `Intersect`, `Subtract`), **Text Masking**, and custom Slide Master placeholders.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md)

## When to Use
- Magazine-style Text Mask covers, unified multi-shape photo mosaics (hex/diagonal), or Bezier wave dividers (`Edit Points`).
- Reusable custom-shaped Slide Master Picture Placeholders and `Remove Background` foreground cutouts.
- Note: `Merge Shapes` is **Desktop PowerPoint only**.

## Golden Rules & Guards
- **Selection order controls the result:** Cutout = `Shape 1st → Text 2nd` (`Subtract`/`Combine`); Master mask = `Placeholder 1st → Shape 2nd`.
- **Pre-merge safety:** Spellcheck, verify diacritics/ligatures, and keep a **hidden editable text backup** (`Selection Pane` Eye off) before merging freezes vector paths.
- **Script rules:** Never break cursive RTL ligatures with spaces/tracking; use bold geometric sans/Gothic so CJK counters stay open; mirror slices/waves right→left for RTL; use `Morph: Objects` (never `byChar`).
- **Verify:** Zero stray outlines, hairline seams, or stretched photo aspect ratios; strong contrast at Slide Show scale.

## Full Reference
- [merge-shapes-and-masking-recipes.md](./references/merge-shapes-and-masking-recipes.md) — Boolean matrix, mosaics, Edit Points & archived skill guide.
