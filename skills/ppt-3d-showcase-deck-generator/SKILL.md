---
name: ppt-3d-showcase-deck-generator
description: python-pptx 22-slide PowerPoint Morph/3D showcase generator with GIF and PNG export.
---

# 3D Motion Showcase Deck Generator (22 Slides)

Executable `python-pptx` generator building **22 slides (16:9)** across **8 live Morph & 3D demos**, plus PowerShell COM GIF/PNG export.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md)

## Included Demos & Pipeline
- **8 Demos (22 slides):** Liquid-Wave Sidebar · Accordion Tabs · Sliding Drawers · Orbiting Agenda · Neumorphic UI · Hanging Frames · Ratio Gauges · 3D Glass Tubes / Card Flip.
- **Run via shell (never paste `.py` into context):** `python scripts/generate_showcase_deck.py --output out.pptx` (use bundled COM script for `1920×1080` PNGs + `800px` `12 fps` GIFs).

## Technical & Verification Guards
- **Exact integrity:** `z.testzip() is None` · **`Slides: 22`** · **`Morph transitions: 13`** (slides `2,3,5,6,8,9,11,12,14,16,17,19,21`) · angles normalized `[0..21600000)` · `<mc:AlternateContent><p159:morph>` after `<p:clrMapOvr>` · `1:1` `!!` IDs.
- **RTL & COM safety:** Mirror Beziers/Accordion/Drawers, counter-rotate Orbit ellipse, `rtl="1"`, `a:cs`/`a:ea`, keep `byObject`. Wrap COM in `try/finally` (`Close`, `Quit`, `ReleaseComObject`); rename PNGs by trailing `(\d+)$`; cap GIFs `< 2.5 MB`.

## Full Reference & Script
- [visual-results-explained.md](./references/visual-results-explained.md) — Demo specs, export commands, palette notes & archived skill guide.
- `./scripts/generate_showcase_deck.py` — Bundled generator (`25,312` c/4 tokens; **execute via shell**).
