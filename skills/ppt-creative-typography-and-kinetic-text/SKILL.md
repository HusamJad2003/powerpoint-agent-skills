---
name: ppt-creative-typography-and-kinetic-text
description: "PowerPoint kinetic typography: neon, glitch, typewriter, Cyber Swivel, Split-Crop, pairings."
---

# Creative Typography & Kinetic Text

Broadcast-grade PowerPoint titles: Neon Glow, Arcade Flicker, Fill+Outline Glitch, Typewriter, Cyber `Swivel`, and editorial pairings.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md)

## When to Use
- Hero covers, section dividers, and video intros needing sharp typographic presence without After Effects.
- Masked entrances, Split-Crop line reveals, overlapped letters, pencil-scribble draws, circular 3D globe text, and kerning hacks.

## Core Parameters & CRITICAL Script Guard
- **LTR non-cursive only:** Typewriter **`0.03 s`** · Cyber `Swivel` (`10%` delay) · `byChar` Morph are safe on Latin/Cyrillic/Greek.
- **CRITICAL — Arabic/Persian/Urdu & Indic/Thai:** **NEVER** apply `Animate text: By letter` or `Morph: Characters` (`byChar`) — splits connected ligatures! Use `By word`, `All at once`, Masked `Fly In`, or `Wipe` (`From Right` RTL / `From Left` LTR).
- **CJK:** Populate `<a:ea>`, `1.35–1.55×` line spacing, skip extreme `20 pt` tracking.
- **Verify:** Spellcheck *before* `Merge Shapes`/`Paste as Picture` (keep hidden editable backup), zero mask `Shape Outline`, `Start: With Previous` on dual layers, test `Shift+F5`.

## Full Reference
- [kinetic-text-and-typography-recipes.md](./references/kinetic-text-and-typography-recipes.md) — All effects, font pairings & archived skill guide.
