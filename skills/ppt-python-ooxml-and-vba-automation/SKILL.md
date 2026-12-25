---
name: ppt-python-ooxml-and-vba-automation
description: PowerPoint python-pptx, OOXML Morph/3D, native Arabic RTL XML, VBA, PptxGenJS.
---

# PowerPoint Python, OOXML & VBA Automation

Code-driven `.pptx` engineering via **`python-pptx` + `lxml`**, raw OOXML Morph/3D patching, **native Arabic RTL**, **VBA**, and `PptxGenJS`.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md)

## When to Use
- Data-driven `.pptx` generators, CI pipelines, or zero-Python PowerPoint VBA macros (`Alt+F11`).
- Injecting `<mc:AlternateContent><p159:morph/>` (+ `<p:fade/>`), `<a:scene3d>`, `<a:sp3d>`, or `.glb` `[Content_Types].xml`.

## Hard Engineering & Multilingual Guards
- **OOXML multilingual rules:** Explicit `encoding="utf-8"`, BCP-47 `lang` per run, populate **all 3 slots** (`<a:latin>`, `<a:ea>`, `<a:cs>`), single `is_rtl` flag driving `<a:pPr rtl="1" algn="r"/>` + mirroring, `Babel`/`Intl` locale formats, pure ASCII `!!` & VBA IDs.
- **NEVER** reverse strings (`text[::-1]`), emit `byChar` Morph on cursive scripts, or ship `.pptm` macros unintentionally.
- **Verify:** Use Skill #28 ([`ppt-ooxml-qa-and-template-toolkit`](../ppt-ooxml-qa-and-template-toolkit/SKILL.md)) and [`scripts/pptx_toolkit/`](../../scripts/pptx_toolkit/) (`slide_text.py --check-placeholders`, `office/validate.py`, `thumbnail.py`) for XSD, chart, `<p:timing>`, RTL/Morph, and visual checks. Keep Windows COM inside `try/finally` (zero orphaned `POWERPNT.EXE`).

## Full Reference
- [python-pptx-ooxml-vba.md](./references/python-pptx-ooxml-vba.md) — XML templates, VBA macros, PptxGenJS, skill patterns & archived skill guide.
