---
name: ppt-slide-zoom-and-website-navigation
description: PowerPoint Summary/Section/Slide Zoom hubs, sidebar drawers, Morph bars, Hover Zoom.
---

# Slide Zoom & Website-Style Navigation

Bespoke non-linear, app-like PowerPoint decks: custom Summary/Section/Slide Zoom portals, interlocking sliding drawers, Morph icon docks, and Hover Zoom built from scratch on a blank 16:9 canvas.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md)
> **Zero-Template Mandate (`v9.0`):** Never clone `.pptx`/`.potx` templates, never call `scene_composer.py` presets, and never repeat a card/column skeleton across slides or projects. Every deck starts from a blank 16:9 canvas with Brand DNA tokens only, synthesizes bespoke A1–A6 primitives from the 830-idea bank (`idea_bank.py --synthesize`) into a validated `blueprint.json` (`blueprint_gate.py`), builds from scratch with `ooxml_primitives.py`, and must pass `anti_template_gate.py` + `office/validate.py --strict`.

## Bespoke Interactive Navigation & Idea-DNA (76 Bank Ideas)
- **Ban Static Hub-and-Spoke Template Reuse:** Never stamp a generic center-oval quad-hub or repeated 4-tile grid hub across projects (`anti_template_gate.py` rejects uniform hub/card repetition). Every interactive hub must embody the project's unique `content_metaphor` (e.g., spatial map, architectural spine, editorial index, interlocking drawer rail).
- **Idea Bank Link (`76` mapped ideas):** Synthesize bespoke navigation architectures from `data/powerpoint_ideas_bank.json` via `python scripts/pptx_toolkit/idea_bank.py --synthesize --topic "<topic>" --slides N` (maps to **A1**: Interlocking Drawer/Spine, Architectural Band; **A2**: Interactive Zoom Portal; **A3**: Slide-Zoom Hub, On-Click Trigger Drawer/Quiz, `!!` Morph Camera Pan/Zoom). Build OOXML triggers/Morph via `scripts/pptx_toolkit/ooxml_primitives.py` with `morph_group_id` for persistent navigation state changes.

## When to Use
- Bespoke interactive executive dashboards, kiosks, portfolios, or clickable web-style prototypes (`4–6` top sections + `Return to Zoom`).
- Collapsible sidebar menus (Motion Path sliding or Fade toggle), persistent Morph icon bars, ScreenTips, and invisible hit zones.

## Core Rules & Guards
- **Hub hygiene:** Uncheck `Advance Slide > On Mouse Click` on every hub/menu slide; use `>= 44 px` invisible hit zones; disable `Mouse Over` on touch/tablet decks (`Mouse Click` only!).
- **Motion defaults:** `0.50 s` Morph icon bar · `0.40 s` `Shift`-locked sliding drawer · remove default Zoom frames/reflections.
- **RTL & ASCII IDs:** Mirror drawers to **right edge** (invert X-offsets), place Morph docks/Home on leading edge, flip arrows; keep `Selection Pane` IDs ASCII (`Btn_Menu`, `Drawer_Panel`, `Hit_Home`); budget `20–35%` expansion, `1.25–1.35×` CJK height, no `byChar` on cursive.
- **Verify:** `Shift+F5` every tile/drawer/Home button + verify internal hyperlinks survive PDF export.

## Full Reference
- [zoom-and-sidebar-ux.md](./references/zoom-and-sidebar-ux.md) — Hub patterns, drawer rigs, Hover Zoom & archived skill guide.
