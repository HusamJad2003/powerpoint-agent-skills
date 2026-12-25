# Universal Multilingual Execution, Interactive Intake & Zero-Template Craft Protocol (`v9.0`)

Engineering specification governing all **29 PowerPoint AI Agent Skills** in **`powerpoint-agent-skills` `v9.0`** (`1` Master Studio Orchestrator + `28` Granular `ppt-*` Specialist Skills + executable `scripts/pptx_toolkit/`).

This protocol establishes three non-negotiable guarantees across every presentation, 3D motion graphic, Morph choreography, interactive deck, game, and OOXML/VBA automation script:

1. **Universal Any-Language Execution** — Native operation in any human language, script, and regional locale worldwide (LTR, RTL, CJK, Indic, BiDi) inside Microsoft PowerPoint.
2. **Mandatory Interactive Discovery Interview + Pre-Build `blueprint.json` Gate** — Structured 2-round maximum intake followed by multi-axis 830-idea synthesis (`idea_bank.py --synthesize`) and validated bespoke `blueprint.json` (`blueprint_gate.py`).
3. **Zero-Template & Anti-AI-Slop Craft Contract (`v9.0`)** — Hard programmatic gates (`anti_template_gate.py` + `office/validate.py --strict`) that abolish template cloning, canned `scene_composer.py` presets, stamped `add_chrome()` headers/footers, and uniform rounded-rect card slop.

---

## 1. Universal Any-Language Execution

Every skill repository file is authored in canonical English for universal portability and unambiguous technical syntax, yet every skill **must converse, interview, plan, and build natively in the exact language the user writes in** (unless the user explicitly requests a different output language).

### 1.1 Script Direction & Writing-System Adaptation Matrix for PowerPoint

| Script Family | Representative Languages | Base Flow | Layout & Mirroring Rules | Safe Typography Strategy | Morph & Animation Constraints |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **LTR Latin & European** | English, Spanish, French, German, Portuguese, Italian, Dutch, Polish, Turkish, Vietnamese | Left -> Right (`rtl="0"`) | Sidebar/navigation on **left**; progress bars grow left -> right; reading hierarchy top-left -> bottom-right | `Segoe UI`, `Aptos`, `Inter`, `Calibri`, `Georgia` (with full Latin-Extended diacritic coverage) | All Morph modes safe (`byObject`, `byWord`, `byChar`) |
| **LTR Cyrillic & Greek** | Russian, Ukrainian, Bulgarian, Serbian, Greek | Left -> Right (`rtl="0"`) | Standard LTR grid; verify wide glyph kerning for uppercase headings | `Segoe UI`, `Aptos`, `Noto Sans`, `Liberation Sans` | All Morph modes safe (`byObject`, `byWord`, `byChar`) |
| **RTL Cursive & Abjad** | Arabic, Persian (Farsi), Urdu, Pashto | Right -> Left (`rtl="1"`) | **Mirror entire slide layout:** navigation/sidebar on **right**; timeline/progress flows right -> left; back/next arrows mirrored; table columns flow right -> left | Complex-script slot (`<a:cs>`): `Segoe UI`, `IBM Plex Sans Arabic`, `Cairo`, `Noto Naskh Arabic`, `Dubai`, `Arial` | **Use `byObject` or `byWord` ONLY.** **NEVER** use `Morph: Characters` (`byChar`) on connected cursive scripts (breaks ligatures/shaping) |
| **RTL Non-Cursive** | Hebrew, Yiddish | Right -> Left (`rtl="1"`) | Mirror slide layout, navigation, charts, and arrow semantics identically to RTL cursive | `<a:cs>`: `Segoe UI`, `Arial`, `Heebo`, `Noto Sans Hebrew` | `byObject` / `byWord` preferred; verify punctuation positioning before using `byChar` |
| **CJK (Ideographic / Syllabic)** | Chinese (Simplified & Traditional), Japanese, Korean | Horizontal LTR (`ea` font slot; optional vertical display only when requested) | Increase line-height to **`1.35x–1.55x`**; avoid cramped letter-spacing; reduce words-per-slide by ~20% for visual breathing room | East-Asian slot (`<a:ea>`): `Microsoft YaHei` / `Noto Sans SC`, `Microsoft JhengHei` / `Noto Sans TC`, `Yu Gothic` / `Noto Sans JP`, `Malgun Gothic` / `Noto Sans KR` | Use `byObject` (preferred) or `byWord` for spaced phrases; avoid slicing compound phrases awkwardly |
| **Indic & Southeast Asian Abugidas** | Hindi, Bengali, Tamil, Telugu, Thai, Khmer, Burmese | Left -> Right (`rtl="0"`) | Increase vertical text-box padding by **15–25%** so ascenders, matras, and stacked tone marks never clip | `Nirmala UI`, `Noto Sans Devanagari`, `Leelawadee UI`, `Noto Sans Thai`, `Noto Sans Tamil` | **Use `byObject` ONLY.** Never split grapheme clusters with `byChar` |

> For the detailed language-by-language font table and OOXML XML attribute snippets, see [`skills/powerpoint-studio-orchestrator/references/global-language-typography-matrix.md`](../../skills/powerpoint-studio-orchestrator/references/global-language-typography-matrix.md).

### 1.2 Technical OOXML / `python-pptx` Multilingual Rules

When generating or patching `.pptx` files programmatically:

1. **Paragraph & Text Direction:** Set `rtl="1"` and `algn="r"` on `<a:pPr>` for RTL paragraphs; explicitly set `rtl="0"` and `algn="l"` for LTR runs so inherited theme defaults never flip mixed text unexpectedly.
2. **All Three Font Slots:** Populate `<a:latin>` (Latin/digits), `<a:ea>` (East Asian/CJK), and `<a:cs>` (Complex Script/RTL/Indic) on every text run or theme font scheme (`<a:fontScheme>`) so glyphs never fall back to mismatched system defaults.
3. **BCP-47 Language Tags:** Tag every run `<a:rPr lang="...">` with the accurate locale (e.g., `en-US`, `fr-FR`, `de-DE`, `es-ES`, `ar-SA`, `he-IL`, `fa-IR`, `ur-PK`, `zh-CN`, `zh-TW`, `ja-JP`, `ko-KR`, `hi-IN`, `th-TH`) to enable proper spell-checking, hyphenation, and accessibility screen readers.
4. **Morph Matching IDs:** Keep internal `!!` Selection Pane Morph object names in **pure ASCII** (e.g., `!!card_01`, `!!wave_sidebar`, `!!gauge_needle_1`) even when the visible text inside the shape is localized in any script. This avoids encoding edge cases across PowerPoint locales and automation scripts.
5. **BiDi Isolation for Mixed Scripts:** Whenever mixing RTL prose with LTR code snippets, URLs, product names, or currency/unit tokens:
   - Wrap LTR formulas, IDs, and XML/code blocks in dedicated LTR paragraphs or isolate runs with Unicode Directional Isolate characters (`U+2066` LRI ... `U+2069` PDI, or `U+2067` RLI ... `U+2069` PDI).
   - Never rely on PowerPoint auto-ordering for parenthetical English acronyms inside RTL sentences.
6. **Mirrored Morph Coordinates:** For RTL decks, mirror horizontal slide geometry across `slide_width` (`x_rtl = slide_width - x_ltr - shape_width`), invert horizontal slide motion directions (`From Left` <-> `From Right`), and flip directional icons/arrows while keeping brand marks and symmetrical radial gauges balanced.

### 1.3 Locale-Aware Dates, Numbers & Currencies on Slides

| Dimension | Rules | Examples |
| :--- | :--- | :--- |
| **Date Formats** | Match target audience convention; explicitly label format in axis labels/footnotes when ambiguous | `MM/DD/YYYY` (`en-US`), `DD/MM/YYYY` (`en-GB`/`fr-FR`/`es-ES`), `YYYY-MM-DD` (`ISO-8601`/`zh-CN`/`ja-JP`), dual calendar note if requested (Gregorian + Hijri/Lunar) |
| **Number & Decimal Separators** | Respect locale grouping and decimal symbols in displayed KPI callouts and chart labels | `1,234.56` (`en-US`), `1.234,56` (`de-DE`/`es-ES`/`pt-BR`), `1 234,56` (`fr-FR`/`ru-RU`) |
| **Currency Placement & Code** | Confirm symbol vs. ISO 4217 code and prefix vs. suffix placement | `$1.2M`, `€1,2M`, `1 200 €`, `£950K`, `¥150M`, `SAR 4.5M`, `AED 2.1M` |
| **Numeral System** | Default to Western digits (`0-9`) for executive decks unless the user explicitly requests localized digits | Confirm Western vs. regional numerals during intake |
| **Chart Axis Reading Order** | Explicitly confirm whether chronological timelines and bar charts flow left-to-right or right-to-left on RTL slides | Mirror horizontal progress bars and timelines consistently across the deck |

### 1.4 Canonical English UI Paths + Localized User Guidance

Every skill pairs **canonical English Microsoft PowerPoint UI click paths** (unambiguous search targets across documentation and support articles) with explanations in the **user's language**:

- Example pattern: explain the action in the user's language while preserving the exact canonical ribbon anchor in backticks — e.g., ``Shape Format > Merge Shapes > Fragment`` or ``Transitions > Morph`` — and add the localized label in parentheses only when the user indicates their PowerPoint UI runs in a non-English language.
- Never invent or guess unverified translations of Microsoft menu labels.

---

## 2. Brand DNA Inspection & 5 High-Impact Discovery Questions

No skill should jump straight into building a blind, generic template or offer cookie-cutter color preset menus when a client brand exists. **Inspect Brand DNA first, ask 5 high-impact questions second, build third.**

### 2.1 Step 0 (Silent Auto-Inference) + Step 1 (Brand DNA Forensic Inspection)

- **Silent Auto-Inference (1-line confirmation, zero wasted questions):** Silently infer output language, script direction (`LTR`/`RTL`/`CJK`/`Indic`/`BiDi`), `16:9` widescreen canvas, WCAG 2.2 AA contrast (`>= 4.5:1`), and QA-safe font slots from the prompt. Confirm them in one line.
- **Forensic Brand DNA Inspection (Mandatory when brand assets exist):** Inspect logos/reference slides visually via `read_file` **and** run:
  ```powershell
  python scripts/pptx_toolkit/brand_dna.py path/to/logo.png --name "Brand" --out-theme theme.json --out-dna brand_dna.json
  ```
  Lock all 6 Logo Visual Language Traits: (1) Geometry & corners (`sharp_architectural` `0–2 pt`, `balanced_corporate` `6 pt`, `organic_rounded` `12–16 pt`), (2) Stroke grammar, (3) Derived hue-tinted surfaces (`4%` canvas, `8%` card, `14%` border), (4) Polarity, clearspace & RTL anchor, (5) One logo-derived quiet motif, (6) Typography personality match.

### 2.2 The 5 High-Impact Consultant / Art-Director Questions (2-Round Max)

Ask all 5 questions together in one scannable message (skip immediately on *"use recommended defaults"* / Fast-Track):

1. **Final-5-Minute Decision & Toughest Skeptic:** What decision or feeling must land in the final 5 minutes, and what #1 skeptic objection must the deck kill?
2. **Logo / Brand Asset / Reference Vibe (+ Hated Cliché):** Share logo/assets/references for Brand DNA extraction, plus name 1 cliché to ban.
3. **Room Physics & Reading Mode:** Live spoken, silent pre-read, or unattended booth/kiosk loop?
4. **Real Proof & Data Assets:** Which real sheets, metrics, photos, or case studies exist? (Zero invented metrics.)
5. **1–2 Climax / Hero Moments:** Which 1–2 slides deserve showstopping Morph/3D/visual craft while the rest stay calm?

If unresolved technical details remain (e.g., exact Morph sequence or chart datasheet), ask at most **2–4 targeted Round 2 follow-ups** — never exceed 2 rounds. Adapt narrative arc, density, polarity, and motion to the real **Sector / Context** (see the 8-sector matrix in [`master-creative-brief-interview.md`](../../skills/powerpoint-studio-orchestrator/references/master-creative-brief-interview.md)).

### 2.3 Fast-Track Skip Rule

If the user signals speed (*"use recommended defaults"*, *"surprise me"*, *"skip questions"*), skip the interview, emit the compact Pre-Build Brief + Storyboard once (declaring Brand DNA extraction or sensible fallback defaults), and build immediately.

### 2.4 Pre-Build Confirmation Brief & `blueprint.json` Contract (`v9.0`)

```markdown
### Pre-Build Brand DNA & Bespoke Blueprint Brief
- **Brand DNA & 6 Logo Traits:** `<logo inspected>` · Corners `<Npt>` · Stroke `<Npt>` · Polarity `<light/dark>` · Surfaces `<#4%/#8%/#14%>` · Motif `<cue>`
- **Auto-Inferred Baseline:** `<language · LTR/RTL/CJK · 16:9 · WCAG AA >= 4.5:1 · digits>`
- **Decision, Skeptic & Room Physics:** `<final-5-min goal · #1 objection · live/pre-read/kiosk · sector>`
- **Proof & Climax Slides:** `<real data sources · 1–2 hero slides>`
- **Color Palette (`theme.json`):** `dk1/lt1/dk2/lt2/accent1..6/hlink/folHlink` (WCAG AA checked; intentional polarity shifts planned)
- **Typography:** Display `<font>` · Body `<font>` · Script slots (`latin`/`ea`/`cs`)
- **Validated `blueprint.json`:** Generated via `idea_bank.py --synthesize` (2–3 ideas/slide across `>=4` categories, unique `(A1, A2)` pairs, `content_metaphor`, `unswappable_rationale`, `morph_group_id`) and verified by `blueprint_gate.py`
- **Tooling & Verification:** `scripts/pptx_toolkit/` (`ooxml_primitives.py`, `apply_theme.js`, `slide_text.py`, `anti_template_gate.py`, `office/validate.py --strict`, `brand_dna.py --audit-pptx --strict`, `thumbnail.py`)
- **Active Skill Route:** `<orchestrator + exact ppt-* specialist skill sequence>`
```

Ask for a crisp `"Approved — build"` (or adjustments) before heavy generation unless Fast-Track was requested.

---

## 3. Zero-Template & Anti-AI-Slop Craft Contract (`v9.0`)

Every skill in this library enforces a hard **Zero-Template Mandate**: never clone `.pptx`/`.potx` templates, never call `scene_composer.py` presets (deprecated / reference-only), never stamp repeated `add_chrome()` header/pill/footer frames across slides, and never repeat uniform N-card/column grids across slides or projects. Every new deck starts from a bare 16:9 (`13.333" × 7.5"`) blank canvas with Brand DNA tokens only and builds bespoke geometry with `ooxml_primitives.py`.

### 3.1 Explicitly Banned Anti-Patterns

- **Banned Template Cloning & Canned Presets:** Starting new decks from `.pptx`/`.potx` templates, "Template OS" kits, `unpack.py`/`add_slide.py` template cloning, or `scene_composer.py` canned scenes.
- **Banned Stamped Chrome & Card Slop:** Calling a global `add_chrome()` wrapper that stamps identical logo boxes, top-right pills, title bands, and footers onto every slide; wrapping `>1` slide per deck in uniform N-card rounded-rectangle rows; Bento grids with `max_area / min_area < 1.8`; monochromatic canvas stagnation.
- **Banned Default Look:** Generic dark-navy/black background covered in glowing neon cyan/purple bordered rectangles, **title accent underlines**, **decorative edge bars / single-side card stripes**, or **rogue stock Office blue/orange (`4472C4`, `ED7D31`, `5B9BD5`, `A5A5A5`)**.
- **Banned Typography Slop:** All-same-weight text, undersized body copy (`< 12 pt` except footers), unadjusted CJK/Indic line-height, broken cursive RTL shaping from `Morph: Characters`, or reversed Arabic Presentation Forms (`\uFB50-\uFEFF`).
- **Banned Motion Slop:** Random unrelated entrance animations on every bullet; unlinked shapes snapping instead of gliding; zero return state in multi-slide demos.
- **Banned Visual Density:** Unrelated slides with Spatial Jaccard/IoU `>= 0.55`, jamming more than 1 core message per consulting slide, burying KPIs inside decorative frames, or clipping labels across edges.
- **Banned Broken Morph Mechanics:** Duplicate `!!` names on the same slide, missing Z-order masking behind sliding drawers, or unnormalized rotation angles (`< 0` or `>= 21600000` OOXML units).

### 3.2 Required Studio Craft Standards

- **Logo-Derived Art Direction:** Every deck commits to one Brand DNA–derived or sector-appropriate aesthetic (clinical white, architectural blueprint, editorial paper, tactile `#ECEFF1` Neumorphism, consulting Gray-plus-One-Accent).
- **Physical Depth & Surface Restraint:** Shadows, blurs, reflections, and 3D camera tilts serve visual hierarchy and physical realism — never random glow noise.
- **Mechanical Motion Honesty:** Multi-slide Morph sequences respect exact `1:1` `!!` object naming, consistent Z-order masking, normalized `[0 .. 21600000)` OOXML angles, and intentional **Move Out -> Hold -> Return** arcs.
- **Typography & Contrast Discipline:** Clear display-to-body ratio (`>= 2.0x`), WCAG 2.2 AA contrast (`>= 4.5:1` body, `>= 3.0:1` large text), generous whitespace (`>= 30%`).
- **One Insight per Slide:** Action titles state the conclusion ("So What?"), highlighted charts isolate the focal series in brand accent while pushing comparisons to neutral gray.

### 3.3 Mandatory 5-Stage Critique & Post-Build Verification Gate

Run (1) Story/Insight audit, (2) Zero-consecutive-repeat layout rhythm audit, (3) Brand DNA audit, (4) OOXML/Placeholder/RTL-Morph check, and (5) Cold-eye visual render critique:

| Artifact Type | Mandatory Verification Gate |
| :--- | :--- |
| **Brand & Contrast (`.pptx`)** | `python scripts/pptx_toolkit/brand_dna.py --audit-pptx out.pptx --brand-dna brand_dna.json --strict` — zero rogue stock Office colors, zero theme drift, WCAG AA verified |
| **Pre-Build Blueprint (`blueprint.json`)** | `python scripts/pptx_toolkit/blueprint_gate.py blueprint.json` — unique `(A1, A2)` pairs, valid 830-bank IDs across `>=4` categories, `content_metaphor`, `unswappable_rationale`, `.ppt_history.jsonl` check |
| **PowerPoint (`.pptx`)** | `slide_text.py --check-placeholders`, `anti_template_gate.py out.pptx --blueprint blueprint.json --record-history`, `office/validate.py [--original] --strict -v` (XSD, charts, `<p:timing>`, tags, themes, **RTL/Morph**, **anti-template**), **and** visual PNG critique (`thumbnail.py` / `soffice.py` / PowerPoint COM) |
| **Animated GIFs (`.gif`)** | Two-pass `palettegen`/`paletteuse`, lightweight `< 3 MB` size, smooth frame-to-frame pixel delta verification (moving Morph steps present, zero single-frame glitch spikes), zero leftover temporary export files |
| **RTL / Multilingual Decks** | Verify `rtl="1"` / `algn="r"`, populated `<a:cs>`/`<a:ea>` font slots, mirrored navigation/arrows, zero `byChar` Morph on cursive/Indic scripts, zero Presentation Forms hacks |
| **Interactive Decks & Games** | Verify every hyperlink, Action button, Zoom target, Trigger click path, and Kiosk setting prevents dead-end slides |
| **Python / OOXML / VBA Scripts** | Syntax check, dry-run validation, strict schema-valid OOXML namespaces (`p159:morph`, `a:scene3d`), zero hardcoded secrets or user-specific paths |

---

## 4. Cross-Skill Routing Contract

- **Single focused request?** Activate the single matching `ppt-*` specialist skill directly; it inherits Brand DNA and runs its domain Craft Gate.
- **Multi-domain or ambiguous creative request?** Route first through **[`powerpoint-studio-orchestrator`](../../skills/powerpoint-studio-orchestrator/SKILL.md)** (Skill #23). It inspects Brand DNA, runs the 5 high-impact questions once, locks the Storyboard, and passes the confirmed brief to each specialist so none re-ask duplicate questions.
- See the **[28-Skill Architecture Matrix](SKILLS_ARCHITECTURE_MATRIX.md)** and [`README.md`](../../README.md) for the full routing table across all 5 PowerPoint domains.
