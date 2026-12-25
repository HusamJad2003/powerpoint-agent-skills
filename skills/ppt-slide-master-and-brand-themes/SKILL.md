---
name: ppt-slide-master-and-brand-themes
description: Lightweight PowerPoint Slide Master Brand DNA tokens (12-slot themes, tri-slot fonts, 16:9 canvas hygiene) without rigid layout templates.
---

# PowerPoint Slide Master & Brand DNA Tokens (`v9.0`)

Lightweight **Brand DNA theme tokens** (`12-slot` Theme Colors, tri-slot `<a:latin>/<a:ea>/<a:cs>` font schemes, `16:9` canvas hygiene) — **NEVER** rigid `.potx` layout templates or pre-baked content boxes.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md)

> **Zero-Template Mandate (`v9.0`):** Never clone `.pptx`/`.potx` templates, never call `scene_composer.py` presets, never stamp repeated `add_chrome()` header/pill/footer frames, and never repeat a card/column skeleton across slides or projects. Every new deck starts from a blank 16:9 (`13.333" × 7.5"`) canvas with Brand DNA tokens only, synthesizes bespoke A1–A6 primitives from the 830-idea bank (`idea_bank.py --synthesize` — **166 mapped ideas** for this skill!) into a validated `blueprint.json` (`blueprint_gate.py`), builds from scratch with `ooxml_primitives.py`, and must pass `anti_template_gate.py` + `office/validate.py --strict`.

## When to Use
- Injecting **Brand DNA tokens** (`theme1.xml` 12-slot colors + major/minor font pairs + optional minimal slide number) into a blank `16:9` canvas.
- Auditing or re-skinning a **user-supplied existing deck** (`Use Destination Theme`, eliminating orphaned duplicate Slide Masters, replacing rogue RGBs).
- Querying this skill's **166 domain ideas** via `python scripts/pptx_toolkit/idea_bank.py --synthesize` for bespoke visual themes, surface polarity shifts, and brand-authentic craft.

## Core Rules & Guards
- **Tokens ONLY — Zero Rigid Layout Locks:** Slide Master holds ONLY 12-slot Theme Colors, tri-slot Theme Fonts, `16:9` dimensions, and optional subtle page number. **NEVER** pre-bake rigid 2/3-column grids, card frames, header bars, or repeated `add_chrome()` wrappers onto child layouts!
- **Color locks:** Assign Theme Color slots only (`dk1/lt1/dk2/lt2/accent1..6/hlink/folHlink`, zero rogue Office blue/orange) and lock `Hyperlink == Followed Hyperlink`.
- **Multilingual masters:** Bind `<a:latin>`, `<a:cs>`, `<a:ea>` (`1.15–1.35×` line spacing for diacritics/CJK); mirror optional page-number/RTL defaults with `rtl="1"` + `algn="r"`.
- **Verify:** Zero duplicate Masters, zero pre-baked content boilerplate, WCAG AA `>= 4.5:1`, `brand_dna.py --audit-pptx --strict`, and `anti_template_gate.py`.

## Full Reference
- [master-layouts-and-tokens.md](./references/master-layouts-and-tokens.md) — 12-slot Brand DNA tokens, tri-slot fonts, legacy import hygiene & zero-template rules.
