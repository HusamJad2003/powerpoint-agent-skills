---
name: ppt-ribbon-buttons-and-shortcuts
description: Official PowerPoint Ribbon paths, Merge Shapes, bespoke blank-canvas craft controls, task panes, and 42 shortcuts.
---

# PowerPoint Ribbon Buttons, Panes & Shortcuts (`v9.0`)

Official English Desktop Ribbon click paths, bespoke blank-canvas craft controls, task panes, and **42 verified shortcuts**.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) · **Idea Bank (`60` mapped ideas):** `python scripts/pptx_toolkit/idea_bank.py --synthesize --skill ppt-ribbon-buttons-and-shortcuts`

## Zero-Template Mandate (`v9.0`)
Never clone `.pptx`/`.potx` templates, never call `scene_composer.py` presets, and never repeat a card/column skeleton across slides or projects. Every deck starts from a blank 16:9 canvas with Brand DNA tokens only, synthesizes bespoke A1–A6 primitives from the 830-idea bank (`idea_bank.py --synthesize`) into a validated `blueprint.json` (`blueprint_gate.py`), builds from scratch with `ooxml_primitives.py`, and must pass `anti_template_gate.py` + `office/validate.py --strict`.

## When to Use (Bespoke Craft Workflow Tie-In)
- Executing manual bespoke finishes on blank-canvas slides: `Selection Pane` (`Alt+F10`) for `!!` Morph layer naming, `Edit Points` for custom vector silhouettes, `Merge Shapes` for photo/text cutouts, and `Format Shape` precision alignment.
- Locating exact `Tab > Group > Command` paths across 9 core + 4 contextual tabs (`Shape Format`, `Picture Format`, `3D Model Format`, plus `Slide Master` strictly for Brand DNA tokens/user-supplied legacy decks).
- Running accessibility (`Review > Check Accessibility`) or B&W print (`View > Grayscale`) checks before delivery.

## Essential Controls & Guards
- **Top shortcuts:** `Ctrl+D` smart duplicate · `Ctrl+G` / `Ctrl+Shift+G` group/ungroup · `Alt+F10` Selection Pane · `Shift+F5` current-slide show · `Ctrl+Shift+C/V` format copy.
- **Merge Shapes:** Desktop-only (`Shape Format > Merge Shapes`: `Union`, `Combine`, `Fragment`, `Intersect`, `Subtract`).
- **UI & Locale:** Always anchor canonical English paths (+ localized label only if asked); note RTL mirroring (`Home > Paragraph > Right-to-Left`), regional shortcuts (e.g., German `Ctrl+M`), and BCP-47 `Review > Language > Set Proofing Language`.
- **NEVER** invent Ribbon commands or advise `byChar` Morph on cursive scripts; keep shortcuts in inline code for BiDi clarity.

## Full Reference
- [ribbon-tabs-and-shortcuts.md](./references/ribbon-tabs-and-shortcuts.md) — Complete 9+4 tabs table, task panes, 42 shortcuts & archived skill guide.
