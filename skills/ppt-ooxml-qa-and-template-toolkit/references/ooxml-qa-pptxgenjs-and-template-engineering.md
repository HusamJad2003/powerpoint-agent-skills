# OOXML QA, PptxGenJS Structured Decks & Template Engineering

Complete engineering reference for **Skill #28 (`ppt-ooxml-qa-and-template-toolkit`)** and the cross-platform executable toolchain in `scripts/pptx_toolkit/`.

> **License Note:** Certain toolkit scripts under `scripts/pptx_toolkit/` are adapted from Apache-2.0 components (see root `NOTICE`) alongside ISO/IEC 29500-4:2016 XSD schemas. Original toolkit additions (`unpack.py`, `pack.py`, `xml_compat.py`, `pptx_rtl_morph.py`, `--check-placeholders`, `--strict`, and PowerPoint COM fallback) are MIT licensed.

---

## 1. Executable Toolchain Overview (`scripts/pptx_toolkit/`)

| Script | Purpose | Key Flags / Modes |
| :--- | :--- | :--- |
| `unpack.py` | Safe ZIP extraction blocking Zip Slip, anchored paths, and symlinks. Supports `.pptx`, `.potx`, `.pptm`, `.ppsx`. | `unpack.py deck.pptx [out_dir]` |
| `pack.py` | Atomic rezip stripping ZIP folder entries, storing `[Content_Types].xml` uncompressed (`ZIP_STORED`), POSIX `/` paths. Replaces `zip -XrDy`. | `pack.py unpacked_dir out.pptx` |
| `slide_text.py` | Markdown extractor (titles, text, tables, charts, picture alt text, speaker notes). | `--check-placeholders` (exits `1` on hits) |
| `add_slide.py` | Duplicate `slideN.xml` or instantiate `slideLayoutN.xml` with full `[Content_Types].xml`, `.rels`, `<p:sldIdLst>`, `app.xml`, notes detachment, and per-slide `tags` cloning. | `--after slideN.xml`, `-o out.pptx` |
| `clean.py` | Delete orphaned slides, media, embeddings, charts, diagrams, drawings, ink, themes, notes, `[trash]`, `.rels`, and `[Content_Types]` overrides with refusal safety guards. | `clean.py unpacked_dir` |
| `apply_theme.js` | Node.js module + CLI injecting 12-slot `THEME` colors & XML-escaped theme/fontScheme name, fixing `<c:crossesAt val="autoZero"/>`, validating `<a:srgbClr>`/`<a:prstDash>`, stripping ZIP dirs. | `node apply_theme.js deck.pptx theme.json [out.pptx]` |
| `thumbnail.py` | Labeled slide thumbnail grids (LibreOffice + `pdftoppm`, or Windows PowerPoint COM fallback). Always pass a unique prefix! | `thumbnail.py deck.pptx prefix --cols 4` |
| `office/soffice.py` | LibreOffice wrapper auto-discovering PATH or `C:\Program Files\LibreOffice\program\soffice.exe`, sanitizing external `.rels`, Linux `LD_PRELOAD` shim, plus Windows PowerPoint COM fallback. | `soffice.py --headless --convert-to pdf deck.pptx` |
| `office/validate.py` | XSD + namespace + unique ID + relationship + content-type + chart + slide + **RTL/Morph** validator. | `--original src.pptx`, `-v`, `--auto-repair`, `--strict` |
| `office/helpers/xml_compat.py` | Uses `defusedxml` when installed; safely falls back to stdlib XML blocking `<!DOCTYPE` and `<!ENTITY` (Python 3.14 portable). | Library module |
| `office/helpers/pptx_rtl_morph.py` | Catches Arabic/Persian/Urdu `byChar` Morph errors, Arabic Presentation Forms (`\uFB50-\uFDFF`, `\uFE70-\uFEFF`) errors, missing `<mc:Fallback><p:fade/>`, and missing `rtl="1"`/`<a:cs>`. | Standalone CLI or via `validate.py` |

### Python & Node Dependencies
```bash
pip install -r scripts/pptx_toolkit/requirements.txt
# Minimum: python-pptx, lxml, Pillow (defusedxml recommended; xml_compat.py safely falls back when absent)
# Node (for PptxGenJS + apply_theme.js): pptxgenjs (includes jszip) or standalone jszip
```

---

## 2. Exact Cross-Platform CLI Commands

### Windows PowerShell 5.1 (No `&&` or `||` chaining)
```powershell
# 1) Extract markdown & check leftover placeholders
python scripts/pptx_toolkit/slide_text.py out.pptx
python scripts/pptx_toolkit/slide_text.py out.pptx --check-placeholders

# 2) Unpack -> add slide -> clean -> pack (template surgery)
python scripts/pptx_toolkit/unpack.py template.pptx work_unpacked
python scripts/pptx_toolkit/add_slide.py work_unpacked slide2.xml --after slide2.xml
python scripts/pptx_toolkit/clean.py work_unpacked
python scripts/pptx_toolkit/pack.py work_unpacked out.pptx

# 3) Apply 12-slot theme to a PptxGenJS-generated deck
node scripts/pptx_toolkit/apply_theme.js out.pptx theme.json

# 4) Validate (pass --original for template-derived decks; --strict promotes RTL/Morph warnings)
python scripts/pptx_toolkit/office/validate.py out.pptx -v
python scripts/pptx_toolkit/office/validate.py out.pptx --original template.pptx -v
python scripts/pptx_toolkit/office/validate.py out.pptx --strict -v

# 5) Visual QA thumbnail grid (always pass a unique prefix!)
python scripts/pptx_toolkit/thumbnail.py out.pptx mydeck-thumbs --cols 4

# 6) Standalone RTL/Morph audit on a deck or single slide XML
python scripts/pptx_toolkit/office/helpers/pptx_rtl_morph.py out.pptx --strict
```

### Linux / macOS Bash
```bash
python3 scripts/pptx_toolkit/slide_text.py out.pptx --check-placeholders
python3 scripts/pptx_toolkit/unpack.py template.pptx work_unpacked
python3 scripts/pptx_toolkit/add_slide.py work_unpacked slide2.xml --after slide2.xml
python3 scripts/pptx_toolkit/clean.py work_unpacked
python3 scripts/pptx_toolkit/pack.py work_unpacked out.pptx
node scripts/pptx_toolkit/apply_theme.js out.pptx theme.json
python3 scripts/pptx_toolkit/office/validate.py out.pptx --original template.pptx -v
python3 scripts/pptx_toolkit/office/soffice.py --headless --convert-to pdf out.pptx
pdftoppm -jpeg -r 150 out.pdf slide
```

---

## 3. PptxGenJS Structured Decks & All Footguns

### Structured Deck Architecture (7-Step Pattern)
1. **Theme first:** Define `THEME = { name, headFontFace, bodyFontFace, colors: { dk1, lt1, dk2, lt2, accent1..accent6, hlink, folHlink } }` using 6-digit hex (no `#`). `pres.theme` only sets the two font faces; chart text defaults to Arial unless you pass `"+mn-lt"` (body) or `"+mj-lt"` (heading) in `*FontFace`.
2. **Use `const C = pres.SchemeColor`** for slide elements (`C.text1`/`C.text2` = `dk1`/`dk2`, `C.background1`/`C.background2` = `lt1`/`lt2`). **Hex-only options** (pass `THEME.colors.*`, NOT `SchemeColor`): `valGridLine.color`, `catGridLine.color`, `shadow.color`, and `invertedColors` or multi-color `chartColors` on a one-series bar chart (otherwise PptxGenJS silently emits `<a:srgbClr val="bg2"/>`).
3. **Sections:** Call `pres.addSection({ title })` immediately before that section's first slide, then pass `sectionTitle` on every `addSlide()` (including table auto-paged continuations) to avoid stray `"Default-N"` sections.
4. **Layouts (`defineSlideMaster()`):** One layout per frame (title, section divider, title-only, chart+commentary, table; dark/light variants). Give chart, image, and table placeholders a `color` too. Put footer, logo, and `slideNumber` on the layout — never repeated per slide.
5. **Fill by name:** `addSlide({ masterName, sectionTitle })`, then `addText("...", { placeholder: "title" })`. Remember:
   - `addImage({ placeholder })` inherits `x`/`y` only — always pass `w` and `h`.
   - `addTable({ placeholder })` inherits `x`/`y` only — always pass `w`; when auto-paging, also pass `x`, `y`, and `autoPageSlideStartY` matching `y`, and fill continuation titles via `slide.newAutoPagedSlides`.
6. **Compose inside the frame:** Add cards, icons, stat callouts, and charts per slide with meaningful `objectName` values.
7. **Write, then apply theme:** `await pres.writeFile({ fileName: "deck.pptx" })`, then `await applyTheme("deck.pptx", THEME)`. `apply_theme.js` resolves `jszip` from either standalone `jszip` or bundled inside `pptxgenjs`.

### Critical PptxGenJS Footguns Checklist
- **Canvas dimensions:** Default `LAYOUT_16x9` is **`10" × 5.625"`** (NOT `13.3"`). Out-of-bounds shapes are silently written off-canvas. Use `LAYOUT_WIDE` for `13.333" × 7.5"`.
- **Hex colors:** Never use `#` prefix (`"#FF0000"`) or 8-digit RGBA hex (`"00000020"`) — both corrupt the `.pptx`. Use `transparency: 0-100` on fills/images and `opacity: 0.0-1.0` on shadows (each is silently ignored on the other).
- **Mutation in place:** PptxGenJS mutates option objects (e.g., converting to EMU) on first use. Never reuse one `shadow`/options object across two `add*` calls — construct a fresh object every time.
- **Shadow `offset >= 0`:** Negative offset corrupts the file. Cast upward shadows with `angle: 270` and a positive `offset`.
- **`charSpacing`, not `letterSpacing`:** `letterSpacing` is silently ignored.
- **Bullets:** Use `bullet: true` on each item (never literal `•`), `breakLine: true` on every item except the last, and space paragraphs with `paraSpaceAfter` (not `lineSpacing`).
- **One instance per output file:** Always create a fresh `new pptxgen()`.
- **`rectRadius`:** Works only on `ROUNDED_RECTANGLE`, never `RECTANGLE`.
- **Gradients:** Not natively supported in PptxGenJS fills — use a gradient PNG background or OOXML post-processing.
- **Accessibility (`isTextBox: true`):** Every `addText()` without a `placeholder` should include `isTextBox: true` so screen readers announce it as a text box instead of a graphic.
- **Text padding:** Set `margin: 0` whenever text must align exactly to a shape, line, or icon edge.
- **Speaker notes:** Use `slide.addNotes("...")` (plain text, once per slide).
- **Stacked bar data labels:** On stacked or percent-stacked bar/column charts, `dataLabelPosition` must be `ctr`, `inEnd`, or `inBase`. **`outEnd` corrupts the file!**
- **Combo secondary axes:** Using `secondaryValAxis`/`secondaryCatAxis` requires BOTH `valAxes` AND `catAxes` arrays (two entries each) — otherwise PptxGenJS emits undeclared axis IDs and PowerPoint discards the chart.
- **`valAxisCrossesAt: 0`:** PptxGenJS writes invalid `<c:crossesAt val="autoZero"/>`; `apply_theme.js` auto-fixes this to `<c:crosses val="autoZero"/>`.
- **Line dashes (`prstDash`):** Only valid OOXML values (`solid`, `dot`, `dash`, `lgDash`, `dashDot`, `lgDashDot`, `lgDashDotDot`, `sysDash`, `sysDot`, `sysDashDot`, `sysDashDotDot`). Never pass an array.
- **`<p:presentation>` child ordering:** Never reorder `<p:notesMasterIdLst>` away from directly after `<p:sldIdLst>` — PptxGenJS shares one theme part between both masters, and moving it makes PowerPoint refuse to open the deck.
- **Unescaped `&` in XML:** `pres.company` and `defineSlideMaster()` `title` (and matching `masterName`) are written unescaped — write `&amp;` explicitly.
- **Crisp vector icons:** Render `react-icons` via `ReactDOMServer.renderToStaticMarkup`, rasterize with `sharp` at `>= 256px`, and insert with `data: "image/png;base64," + buf.toString("base64")`.

---

## 4. Template XML Editing Rules

- **Structure before content:** Perform all `add_slide.py`, reordering in `<p:sldIdLst>`, and `clean.py` calls **before** editing slide text — `add_slide.py` copies verbatim and `clean.py` deletes any unlisted slide.
- **Preserve namespaces:** Parse OOXML with `xml_compat.parse_minidom` (or `defusedxml.minidom`), never `xml.etree.ElementTree` serialization (rewrites namespace prefixes and corrupts decks).
- **Delete whole groups, not just text:** If a template has 4 team cards and you need 3, remove the entire 4th group (picture + shapes + text boxes). When deleting an animated shape, delete the slide's `<p:timing>` element too (otherwise PowerPoint triggers repair — `validate.py` catches stranded `spid` targets).
- **Paragraphs & bullets:** One `<a:p>` per list item; copy sibling `<a:pPr>` for spacing; set `b="1"` on `<a:rPr>` for inline labels; inherit bullets or override via `<a:buChar>`, `<a:buAutoNum>`, or `<a:buNone>` (never literal `•`).
- **Whitespace:** Add `xml:space="preserve"` on any `<a:t>` with leading or trailing spaces (`validate.py --auto-repair` fixes this automatically).
- **Shared parts warning:** `add_slide.py` clones `tags` parts and detaches `notesSlide`, but duplicated slides still *share* chart/SmartArt/OLE parts.
- **`python-pptx` limitations:** Cannot duplicate slides, `text_frame.text = ...` strips run formatting (assign `run.text` instead), and `add_picture` rejects SVG/EMF template art.
- **Legacy `.ppt`:** Convert first via `python scripts/pptx_toolkit/office/soffice.py --headless --convert-to pptx file.ppt`. Keep `.potx` extension when unpacking/packing templates.

---

## 5. Typography Reliability & Anti-AI-Slop Rules

### QA Preview Font Reliability (LibreOffice Substitution)
- **QA-safe fonts** (true-to-width in preview AND ship with Office): **Arial, Calibri, Cambria, Times New Roman, Courier New, Bookman Old Style, Century Schoolbook**. Pair Cambria/Bookman/Century headers with Calibri/Arial body for personality at zero overflow risk.
- **QA-unreliable fonts** (substitute widths differ — leave ~10% container slack): Georgia, Trebuchet MS, Impact, Arial Black, Garamond, Consolas, Palatino Linotype, Calibri Light.
- **Avoid defaulting to Aptos:** Missing from older Office installs and lacks metric-compatible substitutes in headless QA renderers.

### Anti-AI-Slop Design Gate
- **NEVER** draw accent lines/underlines beneath slide titles — use whitespace or background contrast.
- **NEVER** add decorative color bars or edge stripes (full-width header/footer stripes, vertical sidebar bars, single-side card borders). Separate cards via subtle background tint, soft shadow, or icon circles.
- **Never** default to cream/beige (`F5F5DC`, `FAF0E6`, `FAEBD7`, `FFF8E1`) when no brand palette is requested — use crisp white (`FFFFFF`) or a content-informed 60-30-10 palette.
- **Minimum floors:** `>= 0.5"` margins, `0.3–0.5"` gutters, body text `>= 14pt`, captions `>= 10pt`, title `>= 36pt` bold (no trailing period on titles).
- **Every slide needs a visual** — image, native chart, icon circle, or diagram.

---

## 6. DocxNotebook `PowerPoint_Part_01` Distilled Insights

Key verified production recipes extracted from `PowerPoint_Part_01_of_07_265urls` (22 sources):

- **Overlapped Text Effect `[-hmbycbiVNc]`:** Put each character in its own text box (`League Spartan Black`, `150 pt`), name every letter in **Selection Pane**, apply Shadow (`Transparency 45%`, `Blur 15 pt`, `Distance 15 pt`), and interleave Z-order layers.
- **Slide Master 80% Logo Watermark `[0LagrfA9FBU]`:** `View > Slide Master` → select Master Slide 1 → `Insert > Shapes > Rectangle` → `Shape Fill > Picture` (choose logo) → `Format Picture > Fill > Transparency 80%` → `Close Master View`.
- **Affinity Vector → Native PowerPoint Shape `[--Xayi89Kcg]`:** Draw custom vector paths in Affinity Designer, paste into PowerPoint, and convert via **Convert to Shape** (keeps crisp editable points).
- **Fixed Y-Axis Jump Fix (Morph / Linked Charts) `[-Ple4ZfrFlM]`:** Manually lock `Maximum`/`Minimum` axis bounds so dynamic data updates or animated charts never auto-rescale and jump.
- **Morph Anti-Jitter Naming `[0p9idcFye0g]`:** Always match element names explicitly in Selection Pane (`!!name` for forced pair morphing).
- **Rapid Alignment Shortcuts `[-Ab-HYN0WUo]`:** `Ctrl + Shift + Drag` (linear duplicate), `F4` (repeat last action), `Alt + H + G + A` (quick Align menu).
- **10-Point Final QA Checklist:** Embedded fonts · named Selection Pane layers · `Distribute` spacing · `No Outline` cleanup · intentional `With Previous` timings · WCAG contrast · Master View closed · hyperlinks tested (`Ctrl+Click`) · Morph transitions verified · PDF export reviewed.
- **Reference Budgets:** Keep Claude-for-PowerPoint prompts concise (`<= 800` chars `[0EKUBCCOlxc]`) and check template bloat (~13 MB benchmark `[-TYH60lTBgY]`).

---

## 7. RTL & Morph Automated Checks (`pptx_rtl_morph.py`)

`PPTXSchemaValidator.validate()` automatically runs `validate_rtl_and_morph()`:
- **FATAL Error:** Cursive RTL chars (`U+0600–U+06FF`, `U+0750–U+077F`, `U+08A0–U+08FF`) combined with `<p159:morph option="byChar"/>` → breaks Arabic glyph joining. **Fix:** change to `option="byObject"` or `option="byWord"`.
- **FATAL Error:** Arabic Presentation Forms (`U+FB50–U+FDFF`, `U+FE70–U+FEFF`) indicating reversed/pre-shaped text hacks. **Fix:** replace with logical Unicode Arabic + `<a:pPr rtl="1" algn="r"/>` + `<a:cs typeface="..."/>`.
- **Warning** (fatal with `--strict`): `<p159:morph>` missing `<mc:Fallback><p:transition><p:fade/></p:transition></mc:Fallback>`.
- **Warning** (fatal with `--strict`): Paragraph with `>= 50%` RTL letters missing `rtl="1"` on `<a:pPr>` or missing `<a:cs>` complex-script font binding.


---

## `v8.3` Automated Validator Guards (`pptx_rtl_morph.py`)

`office/validate.py` now enforces two additional quality checks (warnings by default, fatal errors under `--strict`):

1. **`check_morph_sequence_completeness(files)` — Complete Sequence Traversal Law:**
   - Scans consecutive Morph slides for multi-node sibling families (`!!orbit_`, `!!lens_`, `!!tab_`, `!!drawer_`, `!!acc_`, `!!card_` with `>= 3` siblings).
   - Warns/fails if the hero/active spotlight changes fewer times than the sibling count without `hlinksldjump` jump coverage. Fix: add one Morph slide per item so every part is traversed!
2. **`check_chart_bidi_parentheses(files)` — Chart Axis Arabic Parentheses Guard:**
   - Scans `ppt/charts/chart*.xml` `<c:cat>/<c:pt><c:v>` labels for Arabic Unicode (`\u0600-\u06FF`) combined with ASCII `(` or `)` (which PowerPoint flips to `((`).
   - Fix: replace mixed parentheses in Arabic chart axis labels with **` · `** or **` — `** (e.g., `"الربع الثاني · ش4–6"`).
3. **Run-Level BiDi Split & Parametric Financial Storytelling:**
   - Always split mixed Arabic/Latin runs (`lang="ar-SA"` for Arabic vs `lang="en-US"` for codes, numbers, and equations) so hyphenated IDs never flip visually.
   - When pricing assumptions are TBD, present symbolic variables (`R, N, K, H, C_tr, C_log, α, F, p`), governing equations, a worked numeric example, and a 2-way `R × N` sensitivity table.
