# Universal Multilingual Execution, Interactive Intake & Craft Protocol

Engineering specification governing all **25 AI Agent Skills** in **Power Skills Hub** (`1` Master Studio Orchestrator + `24` Granular Specialist Skills).

This protocol establishes three non-negotiable guarantees across every presentation, 3D motion graphic, Power BI model, executive report, workshop package, and Excel workbook:

1. **Universal Any-Language Execution** — Native operation in any human language, script, and regional locale worldwide (LTR, RTL, CJK, Indic, BiDi).
2. **Mandatory Interactive Discovery Interview** — Structured 2-round maximum intake before building, capturing exact visual aesthetics, palette, typography, script direction, motion choreography, interactivity, and deliverables.
3. **Anti-AI-Slop Craft Contract** — Studio-grade visual, mechanical, and verification standards that eliminate generic AI-generated templates.

---

## 1. Universal Any-Language Execution

Every skill repository file is authored in canonical English for universal portability and unambiguous technical syntax, yet every skill **must converse, interview, plan, and build natively in the exact language the user writes in** (unless the user explicitly requests a different output language).

### 1.1 Script Direction & Writing-System Adaptation Matrix

| Script Family | Representative Languages | Base Flow | Layout & Mirroring Rules | Safe Typography Strategy | Morph & Animation Constraints |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **LTR Latin & European** | English, Spanish, French, German, Portuguese, Italian, Dutch, Polish, Turkish, Vietnamese | Left → Right (`rtl="0"`) | Sidebar/navigation on **left**; progress bars grow left → right; reading hierarchy top-left → bottom-right | `Segoe UI`, `Aptos`, `Inter`, `Calibri`, `Georgia` (with full Latin-Extended diacritic coverage) | All Morph modes safe (`byObject`, `byWord`, `byChar`) |
| **LTR Cyrillic & Greek** | Russian, Ukrainian, Bulgarian, Serbian, Greek | Left → Right (`rtl="0"`) | Standard LTR grid; verify wide glyph kerning for uppercase headings | `Segoe UI`, `Aptos`, `Noto Sans`, `Liberation Sans` | All Morph modes safe (`byObject`, `byWord`, `byChar`) |
| **RTL Cursive & Abjad** | Arabic, Persian (Farsi), Urdu, Pashto | Right → Left (`rtl="1"`) | **Mirror entire layout:** navigation/sidebar on **right**; timeline/progress flows right → left; back/next arrows mirrored; table columns flow right → left | Complex-script slot (`<a:cs>`): `Segoe UI`, `IBM Plex Sans Arabic`, `Cairo`, `Noto Naskh Arabic`, `Dubai`, `Arial` | **Use `byObject` or `byWord` ONLY.** **NEVER** use `Morph: Characters` (`byChar`) on connected cursive scripts (breaks ligatures/shaping) |
| **RTL Non-Cursive** | Hebrew, Yiddish | Right → Left (`rtl="1"`) | Mirror layout, navigation, charts, and arrow semantics identically to RTL cursive | `<a:cs>`: `Segoe UI`, `Arial`, `Heebo`, `Noto Sans Hebrew` | `byObject` / `byWord` preferred; verify punctuation positioning before using `byChar` |
| **CJK (Ideographic / Syllabic)** | Chinese (Simplified & Traditional), Japanese, Korean | Horizontal LTR (`ea` font slot; optional vertical display only when requested) | Increase line-height to **`1.35x–1.55x`**; avoid cramped letter-spacing; reduce words-per-slide by ~20% for visual breathing room | East-Asian slot (`<a:ea>`): `Microsoft YaHei` / `Noto Sans SC`, `Microsoft JhengHei` / `Noto Sans TC`, `Yu Gothic` / `Noto Sans JP`, `Malgun Gothic` / `Noto Sans KR` | Use `byObject` (preferred) or `byWord` for spaced phrases; avoid slicing compound phrases awkwardly |
| **Indic & Southeast Asian Abugidas** | Hindi, Bengali, Tamil, Telugu, Thai, Khmer, Burmese | Left → Right (`rtl="0"`) | Increase vertical box padding by **15–25%** so ascenders, matras, and stacked tone marks never clip | `Nirmala UI`, `Noto Sans Devanagari`, `Leelawadee UI`, `Noto Sans Thai`, `Noto Sans Tamil` | **Use `byObject` ONLY.** Never split grapheme clusters with `byChar` |

> For the detailed language-by-language font table, OOXML XML attribute snippets, and PowerPoint/Excel/Power BI rendering matrix, see [`skills/power-skills-studio-orchestrator/references/global-language-typography-matrix.md`](../../skills/power-skills-studio-orchestrator/references/global-language-typography-matrix.md).

### 1.2 Technical OOXML / `python-pptx` Multilingual Rules

When generating or patching `.pptx` files programmatically:

1. **Paragraph & Text Direction:** Set `rtl="1"` and `algn="r"` on `<a:pPr>` for RTL paragraphs; explicitly set `rtl="0"` and `algn="l"` for LTR runs so inherited theme defaults never flip mixed text unexpectedly.
2. **All Three Font Slots:** Populate `<a:latin>` (Latin/digits), `<a:ea>` (East Asian/CJK), and `<a:cs>` (Complex Script/RTL/Indic) on every text run or theme font scheme (`<a:fontScheme>`) so glyphs never fall back to mismatched system defaults.
3. **BCP-47 Language Tags:** Tag every run `<a:rPr lang="...">` with the accurate locale (e.g., `en-US`, `fr-FR`, `de-DE`, `es-ES`, `ar-SA`, `he-IL`, `fa-IR`, `ur-PK`, `zh-CN`, `zh-TW`, `ja-JP`, `ko-KR`, `hi-IN`, `th-TH`) to enable proper spell-checking, hyphenation, and accessibility screen readers.
4. **Morph Matching IDs:** Keep internal `!!` Selection Pane Morph object names in **pure ASCII** (e.g., `!!card_01`, `!!wave_sidebar`, `!!gauge_needle_1`) even when the visible text inside the shape is localized in any script. This avoids encoding edge cases across PowerPoint locales and automation scripts.
5. **BiDi Isolation for Mixed Scripts:** Whenever mixing RTL prose with LTR codes, URLs, DAX formulas, brand names, or currency/unit tokens:
   - Wrap LTR formulas, IDs, DAX, and M code in dedicated LTR paragraphs or isolate runs with Unicode Directional Isolate characters (`U+2066` LRI ... `U+2069` PDI, or `U+2067` RLI ... `U+2069` PDI).
   - Never rely on PowerPoint auto-ordering for parenthetical English acronyms inside RTL sentences.

### 1.3 Locale-Aware Data, Dates, Currencies & Fiscal Years

| Dimension | Rules | Examples |
| :--- | :--- | :--- |
| **Date Formats** | Match target audience convention; explicitly state format in axis labels/footnotes when ambiguous | `MM/DD/YYYY` (`en-US`), `DD/MM/YYYY` (`en-GB`/`fr-FR`/`es-ES`), `YYYY-MM-DD` (`ISO-8601`/`zh-CN`/`ja-JP`), dual calendar note if requested (Gregorian + Hijri/Lunar) |
| **Number & Decimal Separators** | Respect locale grouping and decimal symbols in displayed labels while storing raw numeric types in the data model | `1,234.56` (`en-US`), `1.234,56` (`de-DE`/`es-ES`/`pt-BR`), `1 234,56` (`fr-FR`/`ru-RU`) |
| **Currency Placement & Code** | Confirm symbol vs. ISO 4217 code and prefix vs. suffix placement | `$1.2M`, `€1,2M`, `1 200 €`, `£950K`, `¥150M`, `SAR 4.5M`, `AED 2.1M` |
| **Numeral System** | Default to Western digits (`0-9`) for executive BI/financial tables unless the user explicitly requests localized digits | Confirm Western vs. Eastern/regional numerals during intake |
| **Fiscal Calendar & Week Start** | Confirm fiscal year start month and weekend definition before building `DimDate` or Time Intelligence DAX | FY starting `Jan`, `Apr`, `Jul`, or `Oct`; week starting `Monday`, `Sunday`, or `Saturday` |

### 1.4 Power BI & Excel RTL / Multilingual Rules

- **Power BI Desktop:**
  - Keep **DAX function names** (`CALCULATE`, `DIVIDE`, `SAMEPERIODLASTYEAR`), **Power Query M** (`Table.UnpivotOtherColumns`), and internal table/column IDs in **canonical English** so models stay portable across global teams.
  - Localize visual titles, card labels, slicer headers, tooltips, and report page names into the user's language (or use `Field Parameters` / Metadata Translations for multi-language reports).
  - For RTL reports, mirror page canvas layout: place primary KPIs starting top-right, vertical navigation/slicer drawer on the **right** edge, and ensure axis reading direction makes analytical sense (note: chronological time axes should explicitly specify whether they run left-to-right or right-to-left for consistency with the audience's reading habit).
- **Microsoft Excel:**
  - Keep Excel formula keywords in canonical English in documentation/code (noting the localized formula equivalent only if requested).
  - For RTL workbooks, enable **Sheet Right-to-Left** (`Page Layout > Sheet Options > Sheet Right-to-Left` or VBA `ActiveSheet.DisplayRightToLeft = True`) so Column `A` anchors on the right.
  - Apply explicit Print Area, orientation, and font fallbacks before PDF export so CJK, Indic, or RTL glyphs never clip or substitute unexpectedly.

### 1.5 Canonical English UI Paths + Localized User Guidance

Every skill pairs **canonical English Microsoft UI click paths** (unambiguous search targets across documentation and support articles) with explanations in the **user's language**:

- Example pattern: explain the action in the user's language while preserving the exact canonical ribbon anchor in backticks — e.g., ``Shape Format > Merge Shapes > Fragment`` or ``Modeling > New Table`` — and add the localized label in parentheses only when the user indicates their Office/Power BI UI runs in a non-English language.
- Never invent or guess unverified translations of Microsoft menu labels.

---

## 2. Mandatory Interactive Discovery Interview Methodology

No skill should jump straight into building a blind, generic template when critical creative or technical decisions are unspecified. **Ask first, build second.**

### 2.1 The 2-Round Maximum Rule

To respect the user's time while capturing studio-level precision:

- **Round 1 (Always Run When Ambiguous):** Ask **5–6 focused, domain-tailored questions** grouped cleanly in a single scannable message — **one line per choice**, each paired with a **marked smart recommended default**.
- **Round 2 (Conditional Follow-Up Only):** Ask **at most 2–4 targeted clarifying questions** only if Round 1 reveals a conflict, complex multi-slide motion choreography, or missing technical inputs (e.g., exact data grain, brand hex codes, or slide-by-slide reveal sequence).
- **Zero Interrogation Loops:** Never exceed 2 rounds. Fill minor remaining details with tasteful recommended defaults, declare every assumption in the Pre-Build Confirmation Brief, and begin building.

### 2.2 The 8 Discovery Dimensions

The Master Studio Orchestrator covers all 8 dimensions; individual specialist skills select the 5–6 dimensions most relevant to their craft:

1. **Purpose, Audience & Tone** — Executive boardroom, investor pitch, client proposal, academic defense, classroom workshop, product launch, or operational dashboard.
2. **Language, Script & Locale** — Output language, script direction (LTR/RTL/CJK/Indic/BiDi), numeral system, date/currency format, fiscal year start, and software UI language.
3. **Visual Aesthetic & Surface Style** — Editorial Swiss print, Architectural warm-minimal, Vibrant studio-lit, Dual-shadow soft Neumorphism, Frosted Glassmorphism, Clean Corporate Consulting, or Dark Obsidian (explicitly chosen, never defaulted blindly).
4. **Color System & Brand Tokens** — Exact hex codes, brand kit, dominant canvas tone + neutral surfaces + 1–2 focal accent colors + accessible contrast target (WCAG AA `4.5:1` minimum for body copy).
5. **Typography & Hierarchy** — Exact font families per script slot (`<a:latin>`, `<a:ea>`, `<a:cs>`), headline-to-body scale, weight contrast, and density limit (words per slide / KPIs per canvas).
6. **Layout Grid & Aspect Ratio** — `16:9` widescreen, `16:10`, `4:3`, `A4` / `US Letter` portrait or landscape, `1280×720` Power BI canvas, sidebar placement (mirrored for RTL), and column rhythm.
7. **Motion, Depth & 3D Choreography** — For animated/interactive deliverables:
   - *Mechanism:* Morph (`byObject` / `byWord`), Motion Paths, 3D `<a:scene3d>` / `.glb`, Parallax, Zoom, or static print-ready.
   - *Sequence:* **Entry → Active Move / Orbit / Fill → Rotation / Flip → Return / Reset** state.
   - *Physics & Timing:* Duration (seconds), delay/stagger waterfall, easing (Smooth Start/End, Bounce End, linear loop), auto-advance (`advTm`) vs. click-triggered.
8. **Interactivity, Data & Deliverables** — Triggers, hyperlinks, Zoom hubs, quizzes/leaderboards, spinning wheels, Power BI bookmarks/RLS/PBIP, Excel macros/PDF print, target file formats (`.pptx`, `.gif`, `.png`, `.pbix`/`.pbip`, `.xlsx`/`.xlsm`, `.md`/`.docx`), and verification checks.

### 2.3 Fast-Track Skip Rule

If the user explicitly signals speed — for example:

> *"use recommended defaults"*, *"surprise me"*, *"just build it with your best judgment"*, or *"skip questions"*

then **skip the interview immediately**, state the exact chosen defaults in a compact 6–8 line Pre-Build Summary (aesthetic, palette, typography, language/script, layout, motion, deliverables), and execute right away.

### 2.4 Pre-Build Confirmation Brief Template

Before generating final deliverables (especially multi-file decks, dashboards, or code), output a concise Confirmation Brief:

```markdown
### Pre-Build Creative & Technical Brief
- **Deliverable & Audience:** <what we are building, who reads it, core objective>
- **Language / Script / Locale:** <language · LTR/RTL/CJK · numerals · date/currency/FY>
- **Visual Aesthetic & Surface:** <named art direction + surface technique>
- **Color Palette:** Canvas `#______` · Surface `#______` · Primary `#______` · Accent `#______` · Text `#______`
- **Typography:** Display `<font>` · Body `<font>` · Script slots (`latin`/`ea`/`cs`)
- **Layout & Density:** <ratio/canvas · grid · sidebar side · whitespace rule>
- **Motion / 3D / Interactivity:** <entry → move → rotate → return · duration/easing · triggers>
- **Data / Tooling / Verification:** <source files · formulas/OOXML · visual/integrity checks>
- **Active Skill Route:** <orchestrator + exact specialist skill sequence>
```

Ask for a crisp `"Approved — build"` (or adjustments) before heavy generation unless the user already gave Fast-Track approval.

---

## 3. Anti-AI-Slop Craft Contract

Every skill in this hub enforces an explicit quality floor to prevent generic, template-looking AI output.

### 3.1 Explicitly Banned Anti-Patterns

- **Banned Default Look:** Generic dark-navy/black background covered in glowing neon cyan/purple bordered rectangles filled with walls of identical bullet lists.
- **Banned Typography Slop:** All-same-weight text, undersized body copy (`< 12 pt` on slides unless footers), unadjusted CJK/Indic line-height, or broken cursive RTL shaping from `Morph: Characters`.
- **Banned Motion Slop:** Random unrelated entrance animations (Swivel, Checkerboard, Spiral) on every bullet; unlinked shapes snapping instead of gliding; zero return state in multi-slide demos.
- **Banned Visual Density:** Jamming more than 1 core message per consulting slide, burying KPIs inside decorative frames, or clipping labels across edges.
- **Banned Data/BI Slop:** Flat wide un-modeled Excel tables dumped into Power BI, missing `DimDate`, bidirectional many-to-many relationship spaghetti, hardcoded KPI totals instead of `DIVIDE()`/`VAR/RETURN` measures, or cluttered 15-visual report pages.

### 3.2 Required Studio Craft Standards

- **Intentional Art Direction:** Every deliverable commits to one named, cohesive aesthetic suited to its subject (warm editorial paper, Swiss grid, tactile `#ECEFF1` Neumorphism, studio-lit liquid color wash, clean consulting Gray-plus-One-Accent).
- **Physical Depth & Surface Restraint:** Shadows, blurs, reflections, and 3D camera tilts serve visual hierarchy and physical realism — never random glow noise.
- **Mechanical Motion Honesty:** Multi-slide Morph sequences respect exact `1:1` `!!` object naming, consistent Z-order masking, normalized `[0 .. 21600000)` OOXML angles, and intentional **Move Out → Hold → Return** arcs.
- **Typography & Contrast Discipline:** Clear display-to-body ratio (`>= 2.0x`), WCAG AA contrast (`>= 4.5:1` for body text), generous whitespace (`>= 30%` breathing room on executive slides).
- **One Insight per Visual:** Action titles state the conclusion ("So What?"), highlighted charts isolate the focal series in one accent color while pushing comparisons to neutral gray.

### 3.3 Mandatory Post-Build Verification Gate

Before declaring any deliverable complete, run the verification checks matching the artifact type:

| Artifact Type | Mandatory Verification Gate |
| :--- | :--- |
| **PowerPoint (`.pptx`)** | Valid ZIP/XML integrity (`testzip() is None`), verified `<p159:morph>` count & XML placement, normalized OOXML angles, zero `!!` name collisions per slide, **and visual inspection** of exported PNG keyframes for clipping/overlap/contrast |
| **Animated GIFs (`.gif`)** | Two-pass `palettegen`/`paletteuse`, lightweight `< 3 MB` size, smooth frame-to-frame pixel delta verification (moving Morph steps present, zero single-frame glitch spikes), zero leftover temporary export files |
| **RTL / Multilingual Decks** | Verify `rtl="1"` / `algn="r"`, populated `<a:cs>`/`<a:ea>` font slots, mirrored navigation/arrows, zero `byChar` Morph on cursive/Indic scripts, intact BiDi tokens & numerals |
| **Power BI Models & DAX** | Strict `1:*` single-direction Star Schema, gap-free `DimDate` marked as Date table, `Auto date/time` disabled, `_Measures` table organized, `DIVIDE()` safe ratios, slicer Bookmark `Data` unchecked on panels, Performance Analyzer check |
| **Excel Workbooks** | Clean structured tables/Power Query ETL, dynamic pivots/slicers wired cleanly, Print Area & 1-page scaling preview verified, RTL `DisplayRightToLeft` confirmed if RTL, macros saved as `.xlsm` |
| **Reports & Workshops** | Logical narrative arc (`SCQA` / `5C` / `Plot → Twist → Ending`), verified numbers/citations/units, exact timing budgets for workshops, audience-matched language register |

---

## 4. Cross-Skill Routing Contract

- **Single focused request?** Activate the single matching specialist skill directly; it runs its own compact 5–6 question intake and Craft Gate.
- **Multi-domain or ambiguous creative request?** Route first through **[`power-skills-studio-orchestrator`](../../skills/power-skills-studio-orchestrator/SKILL.md)** (Skill #25). It conducts the Master Creative Brief interview once, locks a unified visual, language, and motion contract, and passes that confirmed brief to each specialist skill so none re-ask duplicate questions.
- See the **[25-Skill Architecture Matrix](SKILLS_ARCHITECTURE_MATRIX.md)** for the full routing table across all 6 domains.
