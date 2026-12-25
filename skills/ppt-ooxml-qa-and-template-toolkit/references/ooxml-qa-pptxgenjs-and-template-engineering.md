# OOXML QA, Blank-Canvas Bespoke Engineering & Legacy File Surgery (`v9.0`)

Complete engineering reference for **Skill #28 (`ppt-ooxml-qa-and-template-toolkit`)** and the cross-platform executable toolchain in `scripts/pptx_toolkit/`.

> **Zero-Template Mandate (`v9.0`):** Every new presentation starts from a bare 16:9 (`13.333" × 7.5"`) blank canvas with Brand DNA tokens only, synthesized via `idea_bank.py --synthesize` → `blueprint_gate.py` → `ooxml_primitives.py` → `anti_template_gate.py`. Reserve `unpack.py` / `add_slide.py` / `pack.py` strictly for editing **user-supplied existing `.pptx` files** (with `--allow-edit-existing`) or intentional `!!` Morph continuity frames — **never** clone starter templates for new projects.

> **License Note:** Certain toolkit scripts under `scripts/pptx_toolkit/` are adapted from Apache-2.0 components (see root `NOTICE`) alongside ISO/IEC 29500-4:2016 XSD schemas. Original toolkit additions (`unpack.py`, `pack.py`, `xml_compat.py`, `pptx_rtl_morph.py`, `ooxml_primitives.py`, `blueprint_gate.py`, `anti_template_gate.py`, `--check-placeholders`, `--strict`, and PowerPoint COM fallback) are MIT licensed.

---

## 1. Executable Toolchain Overview (`scripts/pptx_toolkit/`)

| Script | Purpose | Key Flags / Modes |
| :--- | :--- | :--- |
| `idea_bank.py` | Multi-axis 830-idea synthesizer (Schema `v2.0` A1–A6 primitives across 7 categories). | `--synthesize --topic "<q>" --slides N --mode <live|preread|kiosk> [--rtl] [--exclude-history]` |
| `blueprint_gate.py` | Pre-build validator for `blueprint.json` (unique `(A1, A2)`, valid idea IDs across `>=4` categories, `content_metaphor`, `unswappable_rationale`, `.ppt_history.jsonl` check, `morph_group_id` exemption). | `blueprint_gate.py blueprint.json` |
| `ooxml_primitives.py` | Pure layout-agnostic OOXML/WCAG/Morph/3D/Chart/RTL primitives for blank-canvas bespoke builders (replaces deprecated `scene_composer.py`). | Imported as Python module |
| `anti_template_gate.py` | 6-gate anti-template & anti-slop detector (Spatial Jaccard `< 0.55`, uniform N-card/rounded-rect slop, stamped `add_chrome()` headers, polarity stagnation, `.ppt_history.jsonl`, zero-template-cloning, visual modality variety). | `anti_template_gate.py out.pptx --blueprint blueprint.json [--allow-edit-existing] [--record-history]` |
| `unpack.py` | Safe ZIP extraction for **user-supplied legacy file surgery ONLY** (blocks Zip Slip, anchored paths, symlinks). | `unpack.py existing.pptx [out_dir]` |
| `pack.py` | Atomic rezip stripping ZIP folder entries, storing `[Content_Types].xml` uncompressed (`ZIP_STORED`), POSIX `/` paths. Replaces `zip -XrDy`. | `pack.py unpacked_dir out.pptx` |
| `slide_text.py` | Markdown extractor (titles, text, tables, charts, picture alt text, speaker notes). | `--check-placeholders` (exits `1` on hits) |
| `add_slide.py` | Duplicate `slideN.xml` strictly for **user-supplied legacy edits or intentional `!!` Morph continuity frames**. | `--after slideN.xml`, `-o out.pptx` |
| `clean.py` | Delete orphaned slides, media, embeddings, charts, diagrams, drawings, ink, themes, notes, `[trash]`, `.rels`, and `[Content_Types]` overrides with refusal safety guards. | `clean.py unpacked_dir` |
| `apply_theme.js` | Node.js module + CLI injecting 12-slot `THEME` colors & XML-escaped theme/fontScheme name, fixing `<c:crossesAt val="autoZero"/>`, validating `<a:srgbClr>`/`<a:prstDash>`, stripping ZIP dirs. | `node apply_theme.js deck.pptx theme.json [out.pptx]` |
| `thumbnail.py` | Labeled slide thumbnail grids (LibreOffice + `pdftoppm`, or Windows PowerPoint COM fallback). Always pass a unique prefix! | `thumbnail.py deck.pptx prefix --cols 4` |
| `office/soffice.py` | LibreOffice wrapper auto-discovering PATH or `C:\Program Files\LibreOffice\program\soffice.exe`, sanitizing external `.rels`, Linux `LD_PRELOAD` shim, plus Windows PowerPoint COM fallback. | `soffice.py --headless --convert-to pdf deck.pptx` |
| `office/validate.py` | XSD + namespace + unique ID + relationship + content-type + chart + slide + **RTL/Morph** + **anti-template** validator. | `--original src.pptx`, `-v`, `--auto-repair`, `--strict` |
| `office/helpers/xml_compat.py` | Uses `defusedxml` when installed; safely falls back to stdlib XML blocking `<!DOCTYPE` and `<!ENTITY` (Python 3.14 portable). | Library module |
| `office/helpers/pptx_rtl_morph.py` | Catches Arabic/Persian/Urdu `byChar` Morph errors, Arabic Presentation Forms (`\uFB50-\uFDFF`, `\uFE70-\uFEFF`), missing `<mc:Fallback><p:fade/>`, missing `rtl="1"`/`<a:cs>`, incomplete Morph sequences, Arabic chart parentheses, and layout repetition. | Standalone CLI or via `validate.py` |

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
# 1) Synthesize Idea-DNA & validate pre-build blueprint.json
python scripts/pptx_toolkit/idea_bank.py --synthesize --topic "Your topic" --slides 10 --mode live --exclude-history
python scripts/pptx_toolkit/blueprint_gate.py blueprint.json

# 2) Apply 12-slot Brand DNA theme to a blank-canvas PptxGenJS deck
node scripts/pptx_toolkit/apply_theme.js out.pptx theme.json

# 3) Run v9.0 Hard QA Gates (placeholders + anti-template + XSD/RTL/Morph + Brand DNA)
python scripts/pptx_toolkit/slide_text.py out.pptx --check-placeholders
python scripts/pptx_toolkit/anti_template_gate.py out.pptx --blueprint blueprint.json --record-history
python scripts/pptx_toolkit/office/validate.py out.pptx --strict -v
python scripts/pptx_toolkit/brand_dna.py --audit-pptx out.pptx --brand-dna brand_dna.json --strict

# 4) Visual QA thumbnail grid (always pass a unique prefix!)
python scripts/pptx_toolkit/thumbnail.py out.pptx mydeck-thumbs --cols 4

# 5) ONLY when editing a user-supplied existing .pptx (never for new decks!)
python scripts/pptx_toolkit/unpack.py user_existing.pptx work_unpacked
python scripts/pptx_toolkit/clean.py work_unpacked
python scripts/pptx_toolkit/pack.py work_unpacked out.pptx
python scripts/pptx_toolkit/anti_template_gate.py out.pptx --allow-edit-existing
```

### Linux / macOS Bash
```bash
python3 scripts/pptx_toolkit/idea_bank.py --synthesize --topic "Your topic" --slides 10 --mode live --exclude-history
python3 scripts/pptx_toolkit/blueprint_gate.py blueprint.json
node scripts/pptx_toolkit/apply_theme.js out.pptx theme.json
python3 scripts/pptx_toolkit/slide_text.py out.pptx --check-placeholders
python3 scripts/pptx_toolkit/anti_template_gate.py out.pptx --blueprint blueprint.json --record-history
python3 scripts/pptx_toolkit/office/validate.py out.pptx --strict -v
python3 scripts/pptx_toolkit/office/soffice.py --headless --convert-to pdf out.pptx
pdftoppm -jpeg -r 150 out.pdf slide
```

---

## 3. PptxGenJS Blank-Canvas Bespoke Decks & All Footguns

### Blank-Canvas Architecture (6-Step Zero-Template Pattern)
1. **Theme first:** Define `THEME = { name, headFontFace, bodyFontFace, colors: { dk1, lt1, dk2, lt2, accent1..accent6, hlink, folHlink } }` using 6-digit hex (no `#`) from `brand_dna.py`. `pres.theme` only sets the two font faces; chart text defaults to Arial unless you pass `"+mn-lt"` (body) or `"+mj-lt"` (heading) in `*FontFace`.
2. **Use `const C = pres.SchemeColor`** for slide elements (`C.text1`/`C.text2` = `dk1`/`dk2`, `C.background1`/`C.background2` = `lt1`/`lt2`). **Hex-only options** (pass `THEME.colors.*`, NOT `SchemeColor`): `valGridLine.color`, `catGridLine.color`, `shadow.color`, and `invertedColors` or multi-color `chartColors` on a one-series bar chart (otherwise PptxGenJS silently emits `<a:srgbClr val="bg2"/>`).
3. **Sections:** Call `pres.addSection({ title })` immediately before that section's first slide, then pass `sectionTitle` on every `addSlide()` to avoid stray `"Default-N"` sections.
4. **Blank Canvas Only (`LAYOUT_WIDE`):** Start every slide from a bare `13.333" × 7.5"` blank canvas (`pres.layout = "LAYOUT_WIDE"`). Do **NOT** stamp identical header bars, logo badges, pill tags, or pre-baked card placeholders across every slide via `defineSlideMaster()` — reserve optional minimal `slideNumber` only when requested.
5. **Compose Bespoke Geometry Per `blueprint.json`:** Build each slide's unique A1–A6 topology (asymmetric editorial splits, full-bleed cutouts, native spotlight charts, custom vector/SVG art, monumental typography) with meaningful ASCII `objectName` values (`!!name` for Morph pairs).
6. **Write, then apply theme:** `await pres.writeFile({ fileName: "deck.pptx" })`, then `await applyTheme("deck.pptx", THEME)`. `apply_theme.js` resolves `jszip` from either standalone `jszip` or bundled inside `pptxgenjs`.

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

## 4. Legacy User-File XML Surgery Rules (Existing Decks ONLY)

*(Apply ONLY when modifying a user-supplied existing `.pptx` — pass `--allow-edit-existing` to `anti_template_gate.py`. Never use `unpack.py`/`add_slide.py` to clone a starter template for a new presentation.)*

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

### Brand DNA Typography & Headless QA Font Reliability
- **Brand DNA First (Aligned with `ppt-typography-and-font-pairing`):** Always honor the Brand DNA editorial pairing (`Inter`, `IBM Plex Sans`, `Cairo`, `IBM Plex Sans Arabic`, `Dubai`, `Noto Sans`, `Cambria`, `Segoe UI`) rather than downgrading a deck to generic Arial/Calibri. Embed licensed/open fonts or leave `~10%` container slack for LibreOffice headless previews (and prefer Windows PowerPoint COM for exact native font/RTL rendering).
- **Zero-substitution fallback fonts** (when embedding is unavailable and LibreOffice metric parity is required): **Cambria, Bookman Old Style, Century Schoolbook, Calibri, Arial, Times New Roman, Courier New**.
- **Fonts requiring ~10% slack in headless Linux QA:** Georgia, Trebuchet MS, Impact, Arial Black, Garamond, Consolas, Palatino Linotype, Calibri Light.
- **Avoid defaulting to Aptos** without embedding (missing from older Office installs and headless renderers).

### Anti-AI-Slop & Anti-Template Design Gate (`v9.0`)
- **NEVER** stamp repeated `add_chrome()` header/pill/footer frames or uniform N-card rounded-rectangle grids across slides (`anti_template_gate.py` rejects `>1` uniform card grid per deck and Spatial Jaccard `>= 0.55`).
- **NEVER** draw accent lines/underlines beneath slide titles — use whitespace or background contrast.
- **NEVER** add decorative color bars or edge stripes (full-width header/footer stripes, vertical sidebar bars, single-side card borders).
- **Never** default to cream/beige (`F5F5DC`, `FAF0E6`, `FAEBD7`, `FFF8E1`) when no brand palette is requested — use crisp white (`FFFFFF`) or a content-informed 60-30-10 palette with intentional polarity shifts across the deck.
- **Minimum floors:** `>= 0.5"` margins, `0.3–0.5"` gutters, body text `>= 14pt`, captions `>= 10pt`, title `>= 36pt` bold (no trailing period on titles).
- **Visual modality variety:** Mix native charts, photography/cutouts, typographic spreads, custom vector diagrams, and 3D/Morph sequences — never wrap every slide in rounded-rect cards.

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
