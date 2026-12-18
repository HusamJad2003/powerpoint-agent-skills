---
name: ppt-python-ooxml-and-vba-automation
description: >-
  Automates PowerPoint generation, batch styling, and export using python-pptx,
  custom OOXML XML manipulation (native Morph transitions, 3D camera/bevel XML,
  .glb Content_Types), native Arabic RTL shaping (rtl="1", lang="ar-SA", a:cs
  complex-script fonts), PowerPoint VBA macros (Alt+F11), PptxGenJS quick
  patterns, and canonical GitHub AI Agent-Skill architecture patterns. Use when
  building data-driven .pptx files in code, automating recurring slide decks,
  patching Morph/3D XML, or authoring PowerPoint automation skills.
---

# PowerPoint Python, OOXML & VBA Automation

Generate standardized, bilingual (**Arabic RTL + English**), **Morph-enabled**, and **3D-styled** `.pptx` presentations reliably—using **VBA macros** for zero-Python office workflows or **`python-pptx` + `lxml` OOXML patching** for production automation pipelines.

## When to Use This Skill
- Generating high-volume, data-driven decks programmatically from CSV, Excel, JSON, or APIs via **`python-pptx`**.
- Injecting native **`<p159:morph>`** transitions, **`!!` object-matching names**, or **3D camera/bevel XML** (`<a:scene3d>`, `<a:sp3d>`) that high-level libraries lack.
- Formatting crisp **Arabic RTL** text in code (`rtl="1"`, `algn="r"`, `lang="ar-SA"`, `<a:cs typeface="Dubai"/>`) without corrupting Unicode order.
- Running zero-Python **VBA macros** (`Alt + F11`) for automated slide creation, batch brand styling, or batch PNG/PDF export.
- Designing reusable PowerPoint **AI Agent Skills** grounded in verified GitHub ecosystem patterns (`anthropics/skills/pptx`, `hugohe3/ppt-master`, `scanny/python-pptx`, `gitbrent/PptxGenJS`).

## Progressive Disclosure Reference
- [python-pptx, OOXML Morph/3D, Arabic RTL, VBA & GitHub Skill Patterns](./references/python-pptx-ooxml-vba.md) — Production Python helpers, OOXML XML snippets, VBA batch styling/export macros, `PptxGenJS` gotchas, headless verification loop, and verified GitHub/Microsoft URLs.

## Automation Method Selector
| Need | Best Tool | Key Advantage |
| :--- | :--- | :--- |
| Zero-Python office automation / batch export | **PowerPoint VBA** (`Alt + F11`) | Runs natively inside desktop PowerPoint; full access to live shapes & exports |
| Data-driven backend / CI deck generation | **`python-pptx` + `lxml`** | Template-first Slide Master inheritance, native Excel-backed charts, OOXML patching |
| Serverless / Node / React web `.pptx` export | **`PptxGenJS`** (`LAYOUT_WIDE`) | Runs directly in browser or Node.js/TypeScript |
| Custom Morph / 3D / Complex Script XML | **`lxml` OOXML Patching** | Unlocks `<p159:morph>`, `<a:scene3d>`, `<a:sp3d>`, and `<a:cs>` tags |
| Reusable agent automation playbook | **GitHub `SKILL.md` Pattern** | Progressive disclosure (`SKILL.md` + `references/` + `scripts/` + `templates/`) |

## Verification Loop (Mandatory Before Shipping)
1. **Structural ZIP/OOXML Audit:** Verify the output opens cleanly as a ZIP archive, check slide XML count, and confirm expected `<p159:morph>` tags.
2. **Render to PNG:** Use Windows **PowerPoint COM** inside `try/finally` (exact native fonts, Arabic BiDi, 3D rendering) or **LibreOffice + `pdftoppm`** on Linux/CI.
3. **Visual Inspection:** Inspect rendered PNGs for text overflow, clipped Arabic diacritics, font fallbacks, low contrast, and overlapping cards. XML validity alone *never* catches layout bugs.

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** start `python-pptx` decks from a branded **`template.pptx`** (Slide Master) or explicit `13.333" × 7.5"` widescreen `16:9` dimensions.
- **ALWAYS** set **`<a:pPr rtl="1" algn="r"/>`**, **`lang="ar-SA"`**, and **`<a:cs typeface="Dubai"/>`** on Arabic runs so PowerPoint renders proper RTL shaping and punctuation.
- **ALWAYS** wrap **`<p159:morph>`** inside **`<mc:AlternateContent>`** with a **`<p:fade/>`** fallback so older viewers never throw repair dialogs.
- **ALWAYS** verify **`Sub ... End Sub`** completeness when pasting AI-generated VBA macros, and strip macros by saving final deliverables as `.pptx` (not `.pptm`).
- **ALWAYS** release PowerPoint COM objects inside **`try/finally`** (`Close`, `Quit`, `ReleaseComObject`) to avoid orphan background `POWERPNT.EXE` processes.

### NEVER DO
- **NEVER** manually reverse Arabic strings (`text[::-1]`) or bake pre-shaped glyphs via `arabic_reshaper`—breaks copy/paste, screen readers, and PowerPoint's native BiDi engine.
- **NEVER** assign **`text_frame.text = "..."`** when modifying styled runs (it wipes formatting and resets RTL); edit `run.text` instead.
- **NEVER** pass raw `.svg` or `.emf` files to `python-pptx`'s `add_picture()` (raises `UnidentifiedImageError`)—convert to high-DPI PNG first.
- **NEVER** use `LAYOUT_16x9` (`10" × 5.625"`) in `PptxGenJS` expecting modern wide slides—use **`LAYOUT_WIDE`** (`13.333" × 7.5"`), and never include `#` prefixes in hex colors.
- **NEVER** ship generated `.pptx` files without visually inspecting rendered slide PNGs.
