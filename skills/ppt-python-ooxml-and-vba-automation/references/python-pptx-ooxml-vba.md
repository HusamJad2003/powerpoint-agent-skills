# `python-pptx`, OOXML Morph/3D, Arabic RTL, VBA & GitHub Skill Patterns

> Production code patterns for automating native, editable, bilingual (**Arabic RTL + English**), **Morph-animated**, and **3D-styled** `.pptx` presentations—plus verified GitHub AI Agent-Skill architecture patterns.

---

## 1. Template-First `python-pptx` Architecture

Install dependencies:
```bash
pip install python-pptx lxml
```

```python
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE

# Prefer loading a branded Slide Master template:
# prs = Presentation("template.pptx")
prs = Presentation()
prs.slide_width = Inches(13.333)   # Modern widescreen 16:9
prs.slide_height = Inches(7.5)

slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout

# Solid dark background
fill = slide.background.fill
fill.solid()
fill.fore_color.rgb = RGBColor(0x0B, 0x12, 0x20)

# Styled card with explicit Morph matching name (!!)
card = slide.shapes.add_shape(
    MSO_SHAPE.ROUNDED_RECTANGLE,
    Inches(0.8), Inches(1.5), Inches(5.6), Inches(4.2)
)
card.fill.solid()
card.fill.fore_color.rgb = RGBColor(0x13, 0x1E, 0x33)
card.line.color.rgb = RGBColor(0x38, 0xBD, 0xF8)
card.line.width = Pt(1.25)
card.name = "!!hero_card"  # Shown in PowerPoint Selection Pane (Alt+F10)

# Native editable embedded chart
chart_data = CategoryChartData()
chart_data.categories = ["Q1", "Q2", "Q3", "Q4"]
chart_data.add_series("Revenue ($M)", (12.4, 15.1, 18.6, 22.0))
slide.shapes.add_chart(
    XL_CHART_TYPE.COLUMN_CLUSTERED,
    Inches(6.9), Inches(1.5), Inches(5.6), Inches(4.2), chart_data
)

prs.save("output.pptx")
```

### Critical `python-pptx` & `PptxGenJS` Gotchas
- **`python-pptx` has no native `duplicate_slide()`** — build via `add_slide(layout)` or clone slide XML safely while updating relationship IDs.
- **Never assign `text_frame.text = "..."`** after styling — it erases fonts, colors, and RTL XML attributes. Assign **`run.text`** instead.
- **`add_picture()` rejects `.svg` and `.emf`** (`UnidentifiedImageError`) — rasterize to high-DPI PNG first.
- **`PptxGenJS` (Node/TS/Browser):**
  - Use **`LAYOUT_WIDE`** (`13.333" × 7.5"`), *not* `LAYOUT_16x9` (`10" × 5.625"`).
  - Omit `#` and alpha digits in hex colors (use `transparency: 0–100` for fills; `opacity: 0.0–1.0` for shadows).
  - Create fresh shadow/style objects per element (PptxGenJS mutates passed objects to EMU in place!).
  - Use `charSpacing` (not `letterSpacing`) and `bullet: true` (never manually type `•`).

---

## 2. Native Arabic RTL Shaping in `python-pptx` (Never Reverse Strings!)

Set DrawingML paragraph and run attributes explicitly via `lxml`:
- `<a:pPr rtl="1" algn="r"/>` — tells PowerPoint's BiDi engine the paragraph flows right-to-left.
- `<a:rPr lang="ar-SA">` + `<a:cs typeface="Dubai"/>` — guarantees complex-script Arabic font matches Latin font.

```python
from lxml import etree
from pptx.oxml.ns import qn
from pptx.util import Pt
from pptx.dml.color import RGBColor

def add_arabic_paragraph(text_frame, text, font_name="Dubai", size_pt=20,
                         bold=False, color_rgb=(0xF8, 0xFA, 0xFC), first=False):
    p = text_frame.paragraphs[0] if first else text_frame.add_paragraph()
    pPr = p._p.get_or_add_pPr()
    pPr.set("rtl", "1")
    pPr.set("algn", "r")

    run = p.add_run()
    run.text = text  # Logical Unicode order ONLY — NEVER reverse with [::-1]!
    run.font.name = font_name
    run.font.size = Pt(size_pt)
    run.font.bold = bold
    run.font.color.rgb = RGBColor(*color_rgb)

    rPr = run._r.get_or_add_rPr()
    rPr.set("lang", "ar-SA")
    # Ensure complex-script Arabic font matches Latin font
    for tag in ("a:latin", "a:cs"):
        el = rPr.find(qn(tag))
        if el is None:
            el = etree.SubElement(rPr, qn(tag))
        el.set("typeface", font_name)
    return p
```
- **Expected Visual Result:** Crisp Arabic ligatures, right-aligned bullets, punctuation properly placed on the left, and clean inline mixed English tokens (`Morph`, `OOXML`, `KPI`).

---

## 3. OOXML Morph Transitions (`<p159:morph>`) & `!!` Matching Rule

Microsoft's `[MS-PPTX]` extension defines Morph under namespace `http://schemas.microsoft.com/office/powerpoint/2015/09/main`. Wrap it in `<mc:AlternateContent>` so older viewers safely fall back to `<p:fade/>`:

```python
from lxml import etree

NS_MC = "http://schemas.openxmlformats.org/markup-compatibility/2006"
NS_P = "http://schemas.openxmlformats.org/presentationml/2006/main"
NS_P14 = "http://schemas.microsoft.com/office/powerpoint/2010/main"
NS_P159 = "http://schemas.microsoft.com/office/powerpoint/2015/09/main"

def add_morph_transition(slide, duration_ms=900, option="byObject"):
    """option: 'byObject' | 'byWord' | 'byChar'"""
    sld = slide._element
    for tag in (f"{{{NS_P}}}transition", f"{{{NS_MC}}}AlternateContent"):
        for el in sld.findall(tag):
            sld.remove(el)

    mc_ac = etree.SubElement(sld, f"{{{NS_MC}}}AlternateContent", nsmap={
        "mc": NS_MC, "p": NS_P, "p14": NS_P14, "p159": NS_P159
    })
    choice = etree.SubElement(mc_ac, f"{{{NS_MC}}}Choice", Requires="p159")
    trans = etree.SubElement(choice, f"{{{NS_P}}}transition", spd="med")
    trans.set(f"{{{NS_P14}}}dur", str(duration_ms))
    etree.SubElement(trans, f"{{{NS_P159}}}morph", option=option)

    fallback = etree.SubElement(mc_ac, f"{{{NS_MC}}}Fallback")
    trans_fb = etree.SubElement(fallback, f"{{{NS_P}}}transition", spd="med")
    etree.SubElement(trans_fb, f"{{{NS_P}}}fade")
```
- **Morph Options (`ST_TransitionMorphOption`):** `byObject` (shapes/cards/3D models), `byWord` (rearranging headlines), `byChar` (anagram letter morphs).
- **`!!` Naming Rule:** Set identical unique names starting with `!!` (e.g., `shape.name = "!!hero_card"`) on Slide A and Slide B (`1:1` per slide, matching object types) to force smooth cross-shape morphing.

---

## 4. OOXML 3D Camera, Bevel & `.glb` Model Notes

Inject true 3D perspective, bevels, and depth onto native shapes inside `<p:spPr>` using DrawingML `<a:scene3d>` and `<a:sp3d>`:

```python
from pptx.oxml.ns import qn
from lxml import etree

def apply_3d_card_effect(shape, rot_x=12, rot_y=-18, rot_z=0, depth_pt=8):
    """Apply subtle 3D perspective rotation and extruded depth to a shape."""
    spPr = shape._element.spPr
    for tag in ("a:scene3d", "a:sp3d"):
        old = spPr.find(qn(tag))
        if old is not None:
            spPr.remove(old)

    # OOXML angles use 60,000ths of a degree; distances use EMUs (1 pt = 12,700 EMU)
    scene3d = etree.SubElement(spPr, qn("a:scene3d"))
    camera = etree.SubElement(scene3d, qn("a:camera"), prst="perspectiveContrastingLeftFacing")
    etree.SubElement(camera, qn("a:rot"),
                     lat=str(int(rot_x * 60000)),
                     lon=str(int(rot_y * 60000)),
                     rev=str(int(rot_z * 60000)))
    light_rig = etree.SubElement(scene3d, qn("a:lightRig"), rig="threePt", dir="t")
    etree.SubElement(light_rig, qn("a:rot"), lat="0", lon="0", rev="0")

    sp3d = etree.SubElement(spPr, qn("a:sp3d"), extrusionH=str(int(depth_pt * 12700)), prstMaterial="matte")
    etree.SubElement(sp3d, qn("a:bevelT"), w="50800", h="25400", prst="circle")
```
- **Embedded `.glb` 3D Models:** Prefer cloning an existing PowerPoint-inserted `.glb` slide rather than hand-crafting `rId` relationships; PowerPoint automatically updates `[Content_Types].xml` (`Extension="glb"`, `ContentType="model/gltf-binary"`) and generates a fallback PNG thumbnail for non-WebGL viewers.

---

## 5. VBA Macros for Batch Styling & Slide Export (Zero-Python)

Open PowerPoint → press **`Alt + F11`** → **`Insert > Module`** → paste a complete `Sub ... End Sub` block → press **`F5`** to run.

### Macro A: Batch Brand Styling (Font + Accent Titles Across All Slides)
```vba
Option Explicit

Sub BatchApplyBrandStyling()
    Dim sld As Slide
    Dim shp As Shape
    Dim brandFont As String
    Dim titleColor As Long

    brandFont = "Dubai"
    titleColor = RGB(245, 158, 11) ' Gold accent (#F59E0B)

    For Each sld In ActivePresentation.Slides
        For Each shp In sld.Shapes
            If shp.HasTextFrame Then
                If shp.TextFrame.HasText Then
                    With shp.TextFrame.TextRange.Font
                        .Name = brandFont
                        .NameComplexScript = brandFont
                    End With
                    ' Highlight title placeholders consistently
                    If shp.Type = msoPlaceholder Then
                        If shp.PlaceholderFormat.Type = ppPlaceholderTitle _
                           Or shp.PlaceholderFormat.Type = ppPlaceholderCenterTitle Then
                            shp.TextFrame.TextRange.Font.Color.RGB = titleColor
                            shp.TextFrame.TextRange.Font.Bold = msoTrue
                        End If
                    End If
                End If
            End If
        Next shp
    Next sld
    MsgBox "Batch brand styling completed.", vbInformation
End Sub
```

### Macro B: Batch Export Every Slide to 1920×1080 PNG + PDF
```vba
Option Explicit

Sub BatchExportPngAndPdf()
    Dim outFolder As String
    Dim i As Long
    Dim pres As Presentation

    Set pres = ActivePresentation
    If pres.Path = "" Then
        MsgBox "Please save the presentation first.", vbExclamation
        Exit Sub
    End If

    outFolder = pres.Path & "\exports\"
    If Dir(outFolder, vbDirectory) = "" Then MkDir outFolder

    For i = 1 To pres.Slides.Count
        pres.Slides(i).Export outFolder & "slide_" & Format(i, "00") & ".png", "PNG", 1920, 1080
    Next i

    pres.ExportAsFixedFormat outFolder & "presentation.pdf", ppFixedFormatTypePDF
    MsgBox "Exported " & pres.Slides.Count & " PNGs and PDF to: " & outFolder, vbInformation
End Sub
```
- **Macro Security Hygiene:** Save finished deliverables as standard **`.pptx`** (macros stripped) for safe email/client distribution; retain `.pptm` only as your internal generator workbook.
- **Complete-Code AI VBA Prompt (Grok AI / ChatGPT — Zero Python):**
  > *"Generate VBA code for a PowerPoint presentation with 10 slides about [Topic], include full content for each slide, no placeholders."*
  - Enable `Developer` tab if hidden (`File > Options > Customize Ribbon > Developer`) → `Alt + F11` → `Insert > Module` → paste the **entire** `Sub ... End Sub` block → press `F5`. *(Only run VBA from trusted sources; partial pastes throw compile errors!)*

---

## 5B. Bulk Data-Driven Chart Decks, `marimo`, `7-Zip` `.glb` Fix & HTML Dashboards

- **Bulk `140+` Chart Slides in `~3 Seconds` (`python-pptx` + `pandas`):** Run a **`PPT Debug`** script first to print hidden zero-based `layout_idx` and `placeholder_idx` values from `template.pptx`, then populate charts from a 6-column `data.xlsx`! *(Full runnable scripts in [`ppt-excel-linked-charts-and-batch-decks`](../../ppt-excel-linked-charts-and-batch-decks/SKILL.md).)*
- **Grouped Shapes Gotcha (`python-pptx`):** `shape.has_text_frame` skips text nested inside **`GroupShape`** containers — recursively walk `shape.shapes` whenever auditing/updating grouped slides!
- **Database/API-to-Deck Pattern:** Pull structured records (e.g., CSV, SQL, or scientific APIs like UniProt IDs), generate high-DPI plots, and inject directly into a branded `Presentation("template.pptx")` Slide Master (keep normal slides empty in `template.pptx`!).
- **Interactive Python + SQL Slide Mode (`marimo`):** Replace static STEM/data decks with **`marimo` notebooks** running live Python/SQL cells, interactive sliders, searchable DataFrame widgets, minimap, and built-in speaker notes.
- **Gamma API Pipelines:** Use Gamma's **API** / **Agent Mode** when automating recurring research-to-styled-deck workflows outside Python OOXML.
- **`Plotly.js` Offline HTML Dashboard Deck Rule:** When prompting an LLM to emit a standalone interactive `Plotly.js` HTML presentation/dashboard, paste **ONLY 1 sample JSON row** to define schema — **never** paste thousands of raw CSV/JSON rows!
- **`7-Zip` Custom `.glb` Lighting Cleanup:** If a custom Vectary/Sketchfab `.glb` renders over-bright in PowerPoint, close PowerPoint → open `.pptx` via **`7-Zip`** → locate and adjust/remove the **4 extra default lights** PowerPoint injects into the slide/3D XML.

---

## 6. Headless Verification & Visual QA Pipelines

1. **ZIP / OOXML Structural Check (Python):**
   ```python
   import zipfile
   with zipfile.ZipFile("output.pptx") as z:
       slides = sorted(n for n in z.namelist() if n.startswith("ppt/slides/slide") and n.endswith(".xml"))
       morphs = sum("p159:morph" in z.read(s).decode("utf-8", "ignore") for s in slides)
       print(f"Slides: {len(slides)} | Morph slides: {morphs}")
   ```
2. **Windows PowerPoint COM Export (Exact Native Fonts, RTL & 3D):**
   ```powershell
   $ppt = $null; $pres = $null
   try {
       $ppt = New-Object -ComObject PowerPoint.Application
       $pres = $ppt.Presentations.Open($fullPath, -1, 0, 0) # ReadOnly, Untitled, NoWindow
       $pres.Export($outDir, "PNG", 1920, 1080)
   } finally {
       if ($pres) { $pres.Close(); [System.Runtime.InteropServices.Marshal]::ReleaseComObject($pres) | Out-Null }
       if ($ppt)  { $ppt.Quit();   [System.Runtime.InteropServices.Marshal]::ReleaseComObject($ppt) | Out-Null }
   }
   ```
3. **Linux / CI Headless Preview (LibreOffice + Poppler):**
   ```bash
   soffice --headless --convert-to pdf output.pptx
   pdftoppm -png -r 150 output.pdf slide_preview
   ```

---

## 7. GitHub AI Agent-Skill Architecture Patterns

Canonical layout distilled from leading open-source presentation skills:
```text
<skill-name>/
├── SKILL.md       # YAML frontmatter (kebab-case name + trigger description), concise router (<250 lines)
├── references/    # Deep playbooks, OOXML recipes, ribbon catalogs
├── scripts/       # Generators, XML validators, thumbnail/PNG exporters
└── templates/     # Branded .pptx / .potx masters or brand.tokens.json
```
- **Task-to-Approach Routing:** Explicitly map *Create* (`python-pptx`/`PptxGenJS`) vs. *Edit Template* (unpack → patch XML → repack → validate) vs. *Audit* (extract text + render PNG thumbnails).
- **Design Token Decoupling:** Store colors, typography, and spacing in a centralized JSON/dict injected into `ppt/theme/theme1.xml` instead of scattering magic hex values across code.

### Verified Ecosystem & Official References
- Anthropic PPTX Skill: https://github.com/anthropics/skills/tree/main/skills/pptx
- `hugohe3/ppt-master`: https://github.com/hugohe3/ppt-master
- `scanny/python-pptx`: https://github.com/scanny/python-pptx
- `gitbrent/PptxGenJS`: https://github.com/gitbrent/PptxGenJS
- `npogeant/claude-pptx-skills` (Token decoupling): https://github.com/npogeant/claude-pptx-skills
- `K-Dense-AI/scientific-agent-skills`: https://github.com/K-Dense-AI/scientific-agent-skills
- Microsoft Support — Morph transition tips and tricks: https://support.microsoft.com/en-us/office/morph-transition-tips-and-tricks-bc7f48ff-f152-4ee8-9081-d3121788024f

---

<!-- ARCHIVED_FULL_SKILL_DETAILS_V7 -->
## Quick Reference Appendix (Archived Verbatim from `SKILL.md`)

# PowerPoint Python, OOXML & VBA Automation

Generate standardized, bilingual (**Arabic RTL + English**), **Morph-enabled**, and **3D-styled** `.pptx` presentations reliably—using **VBA macros** for zero-Python office workflows or **`python-pptx` + `lxml` OOXML patching** for production automation pipelines.

---

## When to Use This Skill
- Generating high-volume, data-driven decks programmatically from CSV, JSON, or APIs via **`python-pptx`**.
- Injecting native **`<p159:morph>`** transitions, **`!!` object-matching names**, or **3D camera/bevel XML** (`<a:scene3d>`, `<a:sp3d>`) that high-level libraries lack.
- Formatting crisp **Arabic RTL** text in code (`rtl="1"`, `algn="r"`, `lang="ar-SA"`, `<a:cs typeface="Dubai"/>`) without corrupting Unicode order.
- Running zero-Python **VBA macros** (`Alt + F11`) for automated slide creation, batch brand styling, or batch PNG/PDF export.
- Designing reusable PowerPoint **AI Agent Skills** grounded in verified GitHub ecosystem patterns (`anthropics/skills/pptx`, `hugohe3/ppt-master`, `scanny/python-pptx`, `gitbrent/PptxGenJS`).

---

## Progressive Disclosure Reference
- [python-pptx, OOXML Morph/3D, Arabic RTL, VBA & GitHub Skill Patterns](./python-pptx-ooxml-vba.md) — Production Python helpers, OOXML XML snippets, VBA batch styling/export macros, `PptxGenJS` gotchas, headless verification loop, and verified GitHub/Microsoft URLs.

---

## Automation Method Selector
| Need | Best Tool | Key Advantage |
| :--- | :--- | :--- |
| Zero-Python office automation / batch export | **PowerPoint VBA** (`Alt + F11`) | Runs natively inside desktop PowerPoint; full access to live shapes & exports |
| Data-driven backend / CI deck generation | **`python-pptx` + `lxml`** | Template-first Slide Master inheritance, native editable charts, OOXML patching |
| Serverless / Node / React web `.pptx` export | **`PptxGenJS`** (`LAYOUT_WIDE`) | Runs directly in browser or Node.js/TypeScript |
| Custom Morph / 3D / Complex Script XML | **`lxml` OOXML Patching** | Unlocks `<p159:morph>`, `<a:scene3d>`, `<a:sp3d>`, and `<a:cs>` tags |
| Reusable agent automation playbook | **GitHub `SKILL.md` Pattern** | Progressive disclosure (`SKILL.md` + `references/` + `scripts/` + `templates/`) |

---

## Verification Loop (Mandatory Before Shipping)
1. **Structural ZIP/OOXML Audit:** Verify the output opens cleanly as a ZIP archive, check slide XML count, and confirm expected `<p159:morph>` tags.
2. **Render to PNG:** Use Windows **PowerPoint COM** inside `try/finally` (exact native fonts, Arabic BiDi, 3D rendering) or **LibreOffice + `pdftoppm`** on Linux/CI.
3. **Visual Inspection:** Inspect rendered PNGs for text overflow, clipped Arabic diacritics, font fallbacks, low contrast, and overlapping cards. XML validity alone *never* catches layout bugs.

---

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

---

## Protocol & Verification Gate

Follow [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) for multilingual execution, 2-round intake (Fast-Track skip + Pre-Build Brief), and Anti-AI-Slop rules.

- **Intake focus:** Confirm (1) runtime (`python-pptx`+`lxml`, `PptxGenJS`, VBA, OOXML patcher, `SKILL.md`), (2) CSV/JSON/API + `template.pptx` volume, (3) aesthetic/hex palette, (4) static vs. `<mc:AlternateContent><p159:morph option="byObject"/>` + `<p:fade/>`, `advTm`, `<a:scene3d>`/`<a:sp3d>`, (5) BCP-47 locale/`is_rtl`/tri-slot fonts, (6) COM vs. LibreOffice+`pdftoppm`, macro-stripping, CI limits.
- **OOXML multilingual rules:** Set explicit `lang` on every run, populate `<a:latin>`, `<a:ea>`, `<a:cs>`, set `<a:pPr rtl="1" algn="r"/>` driven by one `is_rtl` flag, force `encoding="utf-8"`, format numbers via `Babel`/`Intl`, keep `!!` & VBA IDs ASCII, **NEVER** reverse strings (`text[::-1]`), never emit `byChar` on cursive scripts.
- **Verify:** Valid ZIP + slide XML count + `lxml` namespaces + `[Content_Types].xml` (`.glb`), tri-slot fonts + stripped `.pptm` macros, Windows COM inside `try/finally` (zero orphaned `POWERPNT.EXE`), and visual PNG inspection of every slide (clipping, diacritics, fallbacks, BiDi, contrast). Handoff via [`powerpoint-studio-orchestrator`](../../powerpoint-studio-orchestrator/SKILL.md).
