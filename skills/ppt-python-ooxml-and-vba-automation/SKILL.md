---
name: ppt-python-ooxml-and-vba-automation
description: Blank-canvas python-pptx, ooxml_primitives.py, OOXML Morph/3D, native Arabic RTL XML, VBA, and PptxGenJS automation.
---

# PowerPoint Python, OOXML & VBA Automation (`v9.0` Zero-Template)

Code-driven bespoke `.pptx` engineering from a **bare 16:9 blank canvas** via **`python-pptx` + `lxml` + `ooxml_primitives.py`**, raw OOXML Morph/3D patching, **native Arabic RTL**, **VBA**, and `PptxGenJS`.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md)

> **Zero-Template Mandate (`v9.0`):** Never clone `.pptx`/`.potx` templates, never start new decks from `Presentation("template.pptx")`, never call `scene_composer.py` presets, never write reusable `add_chrome()` or `add_card_grid()` boilerplate wrappers, and never repeat a card/column skeleton across slides or projects. Every new deck starts from a blank 16:9 (`13.333" × 7.5"`) canvas with Brand DNA tokens only, synthesizes bespoke A1–A6 primitives from the 830-idea bank (`idea_bank.py --synthesize` — **6 mapped ideas** for this skill!) into a validated `blueprint.json` (`blueprint_gate.py`), builds from scratch with `ooxml_primitives.py`, and must pass `anti_template_gate.py` + `office/validate.py --strict`.

## When to Use
- Bespoke `blueprint.json`-driven `.pptx` generators, CI pipelines, or zero-Python PowerPoint VBA macros (`Alt+F11`).
- Injecting `<mc:AlternateContent><p159:morph/>` (+ `<p:fade/>`), `<a:scene3d>`, `<a:sp3d>`, `<p:timing>`, or `.glb` `[Content_Types].xml` via `scripts/pptx_toolkit/ooxml_primitives.py`.

## Hard Engineering & Multilingual Guards
- **Blank-Canvas Builder:** Instantiate `prs = Presentation()` (`13.333" × 7.5"`, Blank layout `[6]`) + Brand DNA theme injection; compose each slide's bespoke geometry per `blueprint.json` (zero global chrome stamps or card-grid helpers).
- **OOXML multilingual rules:** Explicit `encoding="utf-8"`, BCP-47 `lang` per run, populate **all 3 slots** (`<a:latin>`, `<a:ea>`, `<a:cs>`), single `is_rtl` flag driving `<a:pPr rtl="1" algn="r"/>` + mirroring, `Babel`/`Intl` locale formats, pure ASCII `!!` & VBA IDs.
- **NEVER** reverse strings (`text[::-1]`), emit `byChar` Morph on cursive scripts, or ship `.pptm` macros unintentionally.
- **Verify:** Use Skill #28 ([`ppt-ooxml-qa-and-template-toolkit`](../ppt-ooxml-qa-and-template-toolkit/SKILL.md)) and [`scripts/pptx_toolkit/`](../../scripts/pptx_toolkit/) (`blueprint_gate.py`, `slide_text.py --check-placeholders`, `anti_template_gate.py`, `office/validate.py --strict`, `thumbnail.py`). Keep Windows COM inside `try/finally` (zero orphaned `POWERPNT.EXE`).

## Full Reference
- [python-pptx-ooxml-vba.md](./references/python-pptx-ooxml-vba.md) — Blank-canvas `ooxml_primitives.py` architecture, XML snippets, VBA macros, PptxGenJS & verification loop.
