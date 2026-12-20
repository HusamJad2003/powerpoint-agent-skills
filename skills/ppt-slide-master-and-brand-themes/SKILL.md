---
name: ppt-slide-master-and-brand-themes
description: PowerPoint Slide Master hierarchies, layouts, 12-slot themes, fonts, and template hygiene.
---

# PowerPoint Slide Master & Brand Themes

Parent/child Slide Master hierarchies, **12-slot Theme palettes**, tri-slot fonts, and template hygiene.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md)

## When to Use
- Building `.potx` corporate templates or rebranding multi-slide decks via `View > Slide Master`.
- Locking recurring logos, legal footers, slide numbers, and `Hyperlink` colors once deck-wide.
- Cleaning imported decks (`Slide Sorter` pruning, duplicate-Master removal, `Use Destination Theme`).

## Core Rules & Guards
- **Parent integrity:** Keep all 5 core placeholders intact (`Title`, `Text`, `Date`, `Footer`, `Slide Number`); build child layouts (`8` core: Cover, Divider, Title+Content, 2/3-Col, Chart+Insight, KPI, Photo Grid, Quote/Closing) using real `Insert Placeholder` boxes.
- **Color locks:** Assign Theme Color slots only (zero rogue RGBs) and lock `Hyperlink == Followed Hyperlink`.
- **Multilingual masters:** Bind `a:latin`, `a:cs`, `a:ea` (`1.15–1.35×` line spacing for diacritics/CJK); mirror logos/rails/footers horizontally for RTL with default `rtl="1"` + `algn="r"`.
- **Verify:** `Home > Reset` snaps test slides cleanly, zero duplicate Masters, WCAG AA `>= 4.5:1`, legible `View > Grayscale`.

## Full Reference
- [master-layouts-and-tokens.md](./references/master-layouts-and-tokens.md) — 12-slot tokens, layout specs, import hygiene & archived skill guide.
