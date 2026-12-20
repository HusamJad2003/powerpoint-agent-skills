---
name: ppt-typography-and-font-pairing
description: PowerPoint static editorial typography, LTR/RTL/CJK/Indic font pairings, modular scales, embedding.
---

# Typography & Font Pairing

Static editorial readability, **LTR/RTL/CJK/Indic pairings**, modular `pt` scales, and `<a:latin>/<a:ea>/<a:cs>` embedding. *(Animated kinetic titles: `ppt-creative-typography-and-kinetic-text`.)*

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md)

## When to Use
- Pairing Display, Body, and Mono fonts for corporate, editorial, bilingual, or CJK/Indic decks.
- Setting modular `pt` scales, line height, tracking, and scannable hierarchy on `16:9` slides.
- Fixing font reflow across Windows, macOS, LibreOffice, and PDF exports.

## Core Rules & Guards
- **2-family ceiling:** Max `1` Display + `1` Body (+ optional Mono); separate hierarchy by size (`>= 2.0×`) and weight first.
- **Tri-slot XML:** Populate `<a:latin>`, `<a:ea>`, and `<a:cs>` — Arabic (`Dubai`/`Cairo`/`IBM Plex Sans Arabic`), CJK (`Noto Sans JP/SC`/`Yu Gothic`), Indic (`Noto Sans Devanagari`).
- **Rhythm:** Leading `1.15–1.35×` Latin (`1.25–1.55×` Arabic/CJK/Indic), `45–75` chars/line, `-0.02em` headlines, `+0.08em` uppercase pills.
- **Portability:** Embed only licensed fonts (`File > Options > Save > Embed fonts`) or use open Google/M365 fonts (`Inter`, `IBM Plex`, `Noto`).
- **Verify:** Clean PDF/PNG reflow check, zero clipped diacritics, `14-word` Action Titles.

## Full Reference
- [font-pairings-and-scales.md](./references/font-pairings-and-scales.md) — 12 pairings, modular scales, spacing, embedding & OOXML helper.
