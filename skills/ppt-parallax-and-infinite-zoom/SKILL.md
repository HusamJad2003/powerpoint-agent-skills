---
name: ppt-parallax-and-infinite-zoom
description: PowerPoint parallax cutout reveals, Split-Crop titles, Newspaper and Infinite Zoom Morph.
---

# Parallax Reveals, Split-Crop & Infinite Zoom

After Effects-style multi-layer depth, broadcast **Split-Crop** laser titles, Newspaper Zoom, and chained **Infinite Zoom** Morph slides.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md)

## When to Use
- 3-layer cutout parallax (text rising behind mountain/building peak + drifting cloud PNGs) or editorial scrolling parallax.
- Split-Crop broadcast title reveals (`Paste as Picture + Crop`) and Earth→Clouds→Postcard Infinite Zoom chains.

## Core Parameters & Guards
- **Z-order stack:** `Full Photo` → `Title Text` → `Cutout Foreground` → `PNG Clouds` (`4` varied diagonal exit vectors).
- **Speed & timing:** Differential center-scaling (`Ctrl+Shift`): **`BG 1.0× / Mid 1.6× / FG 2.2×`**; Morph `1.25–5.00 s` calm drift / `1.00–1.50 s` zoom punch; `On Mouse Click` off + `Advance Slide > After 00:00.00` on bridges; `Slide Zoom` reflection = `None`.
- **Script-safe Split-Crop:** Finalize spelling/diacritics/RTL shaping *before* `Paste as Picture`; keep original editable text **hidden** underneath (`Eye` off); pad crops for tall diacritics/CJK; mirror drift/laser right→left for RTL; zero `byChar`.

## Full Reference
- [parallax-and-split-crop-recipes.md](./references/parallax-and-split-crop-recipes.md) — Layer stacks, cutout tips, zoom chains & archived skill guide.
