---
name: ppt-3d-showcase-deck-generator
description: >-
  Generates a polished 14-slide 16:9 widescreen bilingual (Arabic RTL + English)
  executive PowerPoint showcase deck via python-pptx with schema-valid OOXML
  Morph transitions (<p159:morph option="byObject"/>), Dubai Arabic RTL font
  shaping, OOXML 3D perspective/glow effects, vector KPI donut arcs, and
  automated PowerShell COM PNG export. Use when the user asks to generate an
  executive bilingual PowerPoint deck programmatically, inject valid OOXML Morph
  transitions, export slides to HD PNGs, or explain expected visual animation
  results with ASCII/Mermaid keyframe flows.
---

# 3D Showcase Deck Generator & Visual Results Reference

Generate a **14-slide 16:9 bilingual (Arabic RTL + English)** executive PowerPoint showcase deck with real OOXML Morph transitions, 3D tilt/bevel/glow styling, and crisp HD PNG previews — plus clear **before/after visual result breakdowns (`شرح كيف النتائج`)**.

## Included Resources

| File | Purpose |
| --- | --- |
| [generate_showcase_deck.py](./scripts/generate_showcase_deck.py) | Standalone `python-pptx` (1.0.2) builder generating the 14-slide executive deck with valid `<mc:AlternateContent>` `<p159:morph option="byObject"/>` XML |
| [visual-results-explained.md](./references/visual-results-explained.md) | ASCII & Mermaid keyframe diagrams (`Slide A -> Morph -> Slide B`), exact EN+AR click paths, numeric parameter tables, and audience-eye descriptions |

## Quick Usage

### 1. Generate the 14-Slide Showcase PPTX
```bash
python skills/ppt-3d-showcase-deck-generator/scripts/generate_showcase_deck.py
# Or specify a custom output path:
python skills/ppt-3d-showcase-deck-generator/scripts/generate_showcase_deck.py --output ./my_deck.pptx
```

### 2. Verify OOXML Structure & Morph Tags
```bash
python -c "
import zipfile
from lxml import etree
p = 'templates/Power_Skills_3D_Motion_Showcase.pptx'
with zipfile.ZipFile(p) as z:
    slides = [n for n in z.namelist() if n.startswith('ppt/slides/slide') and n.endswith('.xml')]
    morphs = sum(etree.fromstring(z.read(s)).find('.//{http://schemas.microsoft.com/office/powerpoint/2015/09/main}morph') is not None for s in slides)
    print(f'Slides: {len(slides)} | Morph transitions: {morphs}')
"
```

### 3. Export All 14 Slides to 1920×1080 PNG (Windows PowerPoint COM)
```powershell
$ppt = $null; $pres = $null
try {
    $ppt = New-Object -ComObject PowerPoint.Application
    $pres = $ppt.Presentations.Open((Resolve-Path "templates/Power_Skills_3D_Motion_Showcase.pptx").Path, -1, 0, 0)
    $pres.Export((Resolve-Path "docs/assets/slides").Path, "PNG", 1920, 1080)
} finally {
    if ($pres) { $pres.Close(); [void][Runtime.InteropServices.Marshal]::ReleaseComObject($pres) }
    if ($ppt)  { $ppt.Quit();   [void][Runtime.InteropServices.Marshal]::ReleaseComObject($ppt) }
}
```
> **Locale Note:** On Arabic-locale Windows PowerPoint, `Export()` writes `شريحة1.PNG .. شريحة14.PNG` — rename them using regex `(\d+)$` to clean ASCII `slide_01.png .. slide_14.png`.

## Key OOXML Rules Baked Into the Generator

- **Valid `ST_PositiveFixedAngle`:** Normalize all 3D camera rotations (`lat`, `lon`, `rev`) and `blockArc` angles (`adj1`, `adj2`) to `[0 .. 21600000)` (`(deg % 360) * 60000`) — negative values cause PowerPoint to reject the file!
- **Valid `ST_PresetCameraType`:** Use `perspectiveRelaxedModerately` (never `perspectiveRelaxed`).
- **True Arabic RTL Without Reversing Strings:** Set `lang="ar-SA"`, `<a:pPr rtl="1" algn="r"/>`, and `<a:cs typeface="Dubai"/>` alongside `<a:latin>` and `<a:ea>`. Keep English technical lines in separate `rtl="0"` paragraphs to prevent BiDi reversals.
- **Schema-Valid Morph Placement:** Insert `<mc:AlternateContent>` with `xmlns:p159="http://schemas.microsoft.com/office/powerpoint/2015/09/main"` right after `<p:clrMapOvr>` and before `<p:timing>`.

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** keep Arabic text (`rtl="1"`) and long English technical expressions/code (`rtl="0"`) in separate paragraphs or textboxes.
- **ALWAYS** normalize OOXML angles to `[0, 21600000)` for `blockArc` and `scene3d/camera/rot`.
- **ALWAYS** test generated `.pptx` files by opening/exporting with real Microsoft PowerPoint inside `try/finally` COM cleanup.
- **ALWAYS** visually inspect exported PNGs (`read_file`) to catch clipping, overlaps, and BiDi reordering.
- **ALWAYS** use `Path(__file__).resolve()` relative output paths inside scripts.

### NEVER DO
- **NEVER** manually reverse Arabic strings in Python — PowerPoint shapes logical Unicode RTL automatically.
- **NEVER** pass negative values to `shape.adjustments` on `MSO_SHAPE.BLOCK_ARC` — `python-pptx` multiplies by `100000` instead of `60000`.
- **NEVER** leave PowerPoint COM instances orphaned after an export script crashes.
- **NEVER** hardcode personal filesystem paths inside reusable scripts or published docs.
