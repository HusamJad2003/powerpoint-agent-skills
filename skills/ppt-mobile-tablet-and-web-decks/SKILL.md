---
name: ppt-mobile-tablet-and-web-decks
description: Touch-friendly PowerPoint decks for iOS, Android, iPad, and PowerPoint.new web.
---

# Mobile, Tablet & Web-Browser Decks

Smooth, touch-friendly decks across **iOS**, **Android**, **iPad**, and **`PowerPoint.new`** web browsers.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md)

## When to Use
- Authoring or presenting on phones/tablets, browser fallback when older desktop Office blocks add-ins, or Canva mobile spin wheels.
- Cross-platform pill toggles (`Line + Wipe + 0.5 s delay`) working reliably on Android, iPad, and Desktop.

## Touch, RTL & Font Guards
- **Tap targets:** Invisible hit-boxes **`>= 44–48 pt` (`1.5+ cm`)** with zero coordinate drift across slides.
- **NO `Mouse Over` anywhere** in touch-targeted decks — **`Mouse Click` only!**
- **RTL tablet rail:** Place persistent icon bar on the **RIGHT edge** for thumb reach.
- **Safe fonts only:** `Segoe UI`, `Aptos`, `Arial`, `Calibri`, `Noto Sans`, `Dubai` (or embed via desktop — avoid `Hanson`, `Avenir Next`, `Futura Condensed`).
- **Verify:** Uniform subtle top-row transitions, safe fonts, mobile Presenter View Speaker Notes legibility.

## Full Reference
- [mobile-tablet-and-web-recipes.md](./references/mobile-tablet-and-web-recipes.md) — Device matrix, pill toggles, browser fallback & archived skill guide.
