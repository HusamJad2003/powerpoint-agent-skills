---
name: ppt-ooxml-qa-and-template-toolkit
description: Executable PowerPoint OOXML QA, PptxGenJS structured decks, apply_theme.js, unpack/add_slide/clean/pack, XSD and RTL-Morph validator.
---

# PowerPoint OOXML QA & Template Toolkit

Cross-platform executable toolchain in [`scripts/pptx_toolkit/`](../../scripts/pptx_toolkit/) covering creation, safe template surgery, XSD validation, RTL/Morph safety, and visual QA.

## Route by Task
- **Create (new deck):** Build a **PptxGenJS structured deck** (`pres.theme` + `SchemeColor` + `defineSlideMaster()` + sections + named placeholders), call `await pres.writeFile(...)`, then run `apply_theme.js` to inject the 12-slot theme and reject invalid hex/dash XML.
- **Edit (existing `.pptx`/`.potx`/`.pptm`/`.ppsx`):** `unpack.py` → structural work first (`add_slide.py`, reorder `<p:sldIdLst>`, `clean.py`) → edit `slideN.xml` via `xml_compat`/minidom → `pack.py` (no bash `zip -XrDy`).
- **QA (required — `v8.4`):**
  1. `slide_text.py out.pptx --check-placeholders` (fails on `xxx`, `lorem`, `TODO`, `[insert`, layout boilerplate).
  2. `office/validate.py out.pptx [--original src.pptx] [--strict] -v` (XSD, charts, `<p:timing>`, tags, themes, **RTL/Morph**, **Complete Sequence Traversal**, **Chart BiDi Parentheses**, and **Anti-Repetition Layout Fingerprint Gate**).
  3. `brand_dna.py --audit-pptx out.pptx [--brand-dna brand_dna.json] [--strict]` (flags rogue stock Office colors, theme drift, text-on-fill contrast).
  4. `thumbnail.py out.pptx <deck>-thumbs` (LibreOffice + `pdftoppm`, or Windows PowerPoint COM fallback).

## Non-Negotiable Guards
- **Default canvas:** `LAYOUT_16x9` is `10"×5.625"` (not `13.3"`; use `LAYOUT_WIDE` for `13.333"×7.5"`).
- **Hex & charts:** 6-digit hex only (no `#`, no 8-digit alpha); `outEnd` on stacked bars corrupts PowerPoint; combo secondary axes require both `valAxes` and `catAxes`.
- **RTL & Morph:** Never emit `byChar` Morph on cursive RTL (`U+0600–U+06FF`) or pre-shaped Presentation Forms (`U+FB50–U+FEFF`).
- **Anti-slop:** Ban title accent underlines and decorative edge bars; prefer QA-safe fonts (Arial, Calibri, Cambria, Times New Roman).

## Full Reference
- [ooxml-qa-pptxgenjs-and-template-engineering.md](./references/ooxml-qa-pptxgenjs-and-template-engineering.md) — PptxGenJS footguns, template XML rules, font matrix, DocxNotebook Part 01 insights, and full Windows/Linux CLI recipes.
