---
name: power-skills-studio-orchestrator
description: >-
  Master agency-grade Creative Brief, Motion Choreography, and Multi-Skill
  Orchestrator for Power Skills Hub. Interviews any user in their own language
  on visual aesthetic, brand palette, typography, LTR/RTL/CJK/BiDi script rules,
  motion and 3D choreography, interactivity, BI/data scope, and deliverables —
  locks a confirmed Creative & Technical Brief, then routes and coordinates the
  exact sequence of the 24 specialist skills.
---

# Power Skills Studio Orchestrator

The flagship **intake, creative direction, and routing hub** for all **24 granular specialist skills** in **Power Skills Hub**.

Use this skill first whenever a request spans **multiple skills**, starts with a **broad or vague creative goal**, requires **unified visual + motion + language direction**, or needs an executive-grade deck, dashboard, report, or automated pipeline engineered from scratch.

> Grounded in [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) and the [`25-Skill Architecture Matrix`](../../docs/guides/SKILLS_ARCHITECTURE_MATRIX.md).

## Included References

| File | Purpose |
| --- | --- |
| [master-creative-brief-interview.md](./references/master-creative-brief-interview.md) | Full 2-round agency intake bank, motion/3D choreography spec sheet, aesthetic presets, and Pre-Build Confirmation Brief template |
| [global-language-typography-matrix.md](./references/global-language-typography-matrix.md) | Global writing-system matrix (LTR, RTL Arabic/Hebrew/Persian/Urdu, CJK, Indic/Thai), OOXML `<a:latin>`/`<a:ea>`/`<a:cs>` font slots, BiDi rules, and locale formatting |

---

## Universal Language & Script Execution

Operate **natively in any human language worldwide** while keeping technical syntax canonical:

- **Mirror the User's Language:** Conduct the entire discovery interview, Confirmation Brief, progress updates, and final deliverables in the **exact language** the user writes in (unless they request another target language).
- **Adapt Script Direction End-to-End:**
  - **LTR (Latin, European, Cyrillic, Greek, Indic, Thai):** Standard left-to-right grid; sidebar on left; progress grows left → right.
  - **RTL (Arabic, Hebrew, Persian, Urdu):** Native `rtl="1"` / `algn="r"`, **mirrored** navigation/sidebar (right edge), mirrored arrows and column order, `<a:cs>` complex-script font slot, Excel `DisplayRightToLeft = True`. **Never** use `Morph: Characters` (`byChar`) on connected cursive scripts — use `byObject` or `byWord` only.
  - **CJK (Chinese, Japanese, Korean):** Populate `<a:ea>` East-Asian font slot, widen line-height (`1.35x–1.55x`), avoid cramped tracking, use `byObject` Morph.
  - **Indic & Thai Abugidas:** Extra vertical padding (`+15–25%`) to protect ascenders/matras/tone marks; use `byObject` Morph only.
  - **BiDi Isolation:** Wrap mixed LTR code, DAX, URLs, or ASCII acronyms inside RTL prose using Unicode Directional Isolates (`LRI`/`PDI`) or dedicated LTR runs.
- **Locale-Aware Data & Canonical Syntax:** Confirm date order, number/decimal separators, currency symbol/ISO code, numeral system, and fiscal year start. Always keep PowerPoint Ribbon click paths, DAX, Power Query M, Excel functions, and internal `!!` Morph IDs in **canonical English** (pairing localized UI labels in parentheses only when asked).

---

## Mandatory Interactive Discovery Interview (Ask Before Building)

**Never jump into building a multi-skill deliverable without aligning on direction.** Run a crisp **2-round maximum** interview using the full script in [master-creative-brief-interview.md](./references/master-creative-brief-interview.md).

### Round 1 — Core Studio Brief (Ask Together in One Scannable Message)
Ask these 6 compact choices with **recommended defaults** marked:
1. **Goal, Audience & Scope:** What deliverable(s) are we building (presentation, 3D Morph showcase, interactive game/hub, Power BI dashboard, Excel tracker, report/workshop), who is the audience, and what is the primary outcome?
2. **Language, Script & Locale:** Target output language, script direction (LTR/RTL/CJK/BiDi), numerals, date/currency format, and fiscal year start? *(Default: match user's prompt language + standard locale)*
3. **Visual Aesthetic & Surface:** Pick a named studio direction — Editorial Swiss Print, Warm Architectural Minimal, Vibrant Studio Color-Wash, Dual-Shadow Neumorphism (`#ECEFF1`), Frosted Glassmorphism, Consulting Gray-plus-One-Accent, or Intentional Dark Obsidian? *(Default: Consulting Gray-plus-One-Accent for board decks; Vibrant Studio Color-Wash for showcases)*
4. **Color System & Typography:** Exact brand hex codes and fonts, or use a curated high-contrast accessible palette (`WCAG AA >= 4.5:1`) with script-safe font pairings?
5. **Layout, Motion & 3D Choreography:** Aspect ratio / canvas (`16:9`, `1280×720`, `A4`), static vs. animated? If animated: pick motion mechanics (**Morph `byObject`**, **3D orbit / `.glb`**, **Parallax / Zoom**, **Motion Paths**) plus **Entry → Move → Rotate/Flip → Return** behavior, duration, and easing?
6. **Interactivity, Data & Outputs:** Need triggers, quizzes, spinning wheels, Power BI bookmarks/RLS, Excel macros/PDF print, or Python/OOXML automation? What source data exists, and what output formats do you need (`.pptx`, `.gif`, `.png`, `.pbip`/`.pbix`, `.xlsx`/`.xlsm`, `.md`)?

### Round 2 — Targeted Refinement (Only If Needed, Max 3 Questions)
Ask follow-ups **only** for unresolved ambiguities (e.g., slide-by-slide reveal storyboard, exact data grain/KPI definitions, or multi-language dual-script rules). Never exceed 2 rounds.

### Fast-Track Skip Rule
If the user writes **"use recommended defaults"**, **"skip questions"**, or **"surprise me"**, bypass the interview immediately, print the chosen defaults in an 8-line summary, and begin execution.

### Pre-Build Confirmation Brief
Before activating specialist skills, emit the structured **Creative & Technical Brief** (Deliverable · Language/Locale · Aesthetic · Hex Palette · Fonts & Script Slots · Layout · Motion/3D · Interactivity/Data · Verification · Active Skill Route) and confirm once — then pass that locked brief downstream so specialist skills do **not** re-ask answered questions.

---

## Multi-Skill Routing Matrix (1 Orchestrator → 24 Specialists)

| Deliverable Archetype | Primary Specialist Sequence |
| --- | --- |
| **Executive / Board Presentation** | `ppt-consulting-slides-and-scqa` → `ppt-slide-master-and-brand-themes` → `ppt-glassmorphism-neumorphism-and-lighting` → `ppt-data-charts-and-infographics` |
| **3D Motion & Live Morph Showcase** | `ppt-morph-transition-mastery` → `ppt-simple-3d-motion-graphics` → `ppt-motion-paths-and-looping-animations` → `ppt-parallax-and-infinite-zoom` → `ppt-3d-showcase-deck-generator` |
| **Interactive Hub, Quiz or Game** | `ppt-slide-zoom-and-website-navigation` → `ppt-interactive-quizzes-and-assessment` and/or `ppt-spinning-wheel-and-3d-games` |
| **Programmatic / Automated Deck** | `ppt-python-ooxml-and-vba-automation` (+ `ppt-ribbon-buttons-and-shortcuts` for manual UI handoff or `ppt-ai-presentation-pipelines` for rapid prototyping) |
| **Production Power BI Dashboard** | `pbi-power-query-etl-and-data-prep` → `pbi-star-schema-and-data-modeling` → `pbi-dax-measures-and-time-intelligence` → `pbi-modern-ux-bookmarks-and-ai-visuals` |
| **Excel Dashboard / Stats / Print PDF** | `excel-dashboards-pivots-and-slicers` → `excel-shortcuts-printing-macros-and-megastat` |
| **Executive / Audit / Academic Report** | `executive-and-academic-report-writing` → `data-storytelling-and-workshop-facilitation` |
| **Custom Cutouts / UI Click-Path Help** | `ppt-merge-shapes-and-image-masking` + `ppt-ribbon-buttons-and-shortcuts` |

> **Full 24-Skill Rule:** Pass the confirmed brief verbatim to each routed skill and instruct it to skip duplicate intake questions while still enforcing its domain Craft & Verification Gate.

---

## Anti-AI-Slop Craft & Orchestration Verification Gate

### ALWAYS DO
- **ALWAYS** commit to one named visual direction with balanced whitespace (`>= 30%`), intentional typography scale (`>= 2.0x` display-to-body), and WCAG AA contrast (`>= 4.5:1`).
- **ALWAYS** lock a single source-of-truth brief (palette hexes, script slots, motion physics, locale rules) across every skill invoked in a workflow.
- **ALWAYS** run artifact-appropriate verification after building: OOXML ZIP/Morph check + visual PNG inspection (`.pptx`), frame-delta check + `< 3 MB` size (`.gif`), Star Schema + `DIVIDE()` + Bookmark audit (Power BI), Print Area / RTL sheet check (Excel), and data/citation audit (reports).
- **ALWAYS** verify that RTL/CJK/Indic outputs actually preserve glyph shaping, mirrored layout geometry, and clean BiDi token order.

### NEVER DO
- **NEVER** default to generic dark-navy/black backgrounds filled with neon-bordered rectangles and identical bullet lists.
- **NEVER** mix disconnected visual styles across slides or dashboard pages built in the same workflow.
- **NEVER** use `Morph: Characters` (`byChar`) on connected cursive (Arabic, Persian, Urdu) or Indic/Thai scripts.
- **NEVER** force the user to answer duplicate intake questions across chained specialist skills.
- **NEVER** claim a deliverable is verified without running its technical check and inspecting rendered visual output whenever visual tooling is available.
