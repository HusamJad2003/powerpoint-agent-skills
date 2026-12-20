---
name: ppt-slide-master-and-brand-themes
description: >-
  PowerPoint Slide Master hierarchies, reusable child layouts, real placeholders,
  12-slot theme palettes, multilingual font pairings, Hyperlink color locks, Slide
  Sorter cleanup, and template import hygiene.
---

# PowerPoint Slide Master & Brand Themes

Build reusable, brand-locked `.pptx` / `.potx` foundations where updating a color, font, logo, or layout **once** cascades automatically across every slide in the deck.

---

## When to Use This Skill
- Setting up a new corporate, client, or recurring presentation template from scratch.
- Rebranding an existing presentation in minutes using custom **12-slot Theme Colors** and **Theme Fonts**.
- Locking logos, legal disclaimers, slide numbers, and Home buttons across all layouts without bloating file size.
- Designing custom content and picture placeholder layouts for non-designers on your team.
- Importing slides from external templates safely without spawning duplicate Slide Masters.

---

## Reference Guide
- [Master Layouts, Theme Color Tokens & Typography Reference](./references/master-layouts-and-tokens.md) — Step-by-step parent vs. child master workflow, 12-slot theme color architecture, Hyperlink color lock, corporate font pairings, bold display placeholder math, Slide Sorter cleanup, and `Use Destination Theme` rules.

---

## Core Execution Workflow
1. **Open Slide Master:** `View > Slide Master` (Shortcut: **`Shift + Normal View icon`** in bottom-right status bar).
2. **Edit the Top Parent Master First:** Select the largest top thumbnail (Theme Slide Master) to apply global fonts, colors, logo, footer, and disclaimers—keeping all **5 core placeholders** intact (`Title`, `Text`, `Date`, `Footer`, `Slide Number`).
3. **Define 12-Slot Theme Colors:** `Slide Master > Colors > Customize Colors` → lock 4 Light/Dark base slots, populate `Accent 1–6` with brand HEX values, and copy `Hyperlink` HEX into `Followed Hyperlink`.
4. **Define Theme Fonts:** `Slide Master > Fonts > Customize Fonts` → bind `+Headings` and `+Body` (e.g., `Segoe UI` / `Poppins` / `Arial` for clean corporate decks, or `Dubai` for multi-script decks).
5. **Build Clean Child Layouts:** Duplicate layouts, add editable **`Insert Placeholder`** boxes (never static shapes!), check `Hide Background Graphics` on cover/divider layouts, rename clearly, and delete unused defaults.
6. **Lock Defaults & Apply:** Set `Set as Default Shape` and `Set as Default Text Box`, click `Close Master View`, and apply layouts via `Home > Layout` + `Home > Reset`.

---

## Expected Visual Result
Every slide shares pixel-identical margins, logo placement, slide numbers, and cohesive brand colors. Switching a single Theme Color or Font instantly re-skins shapes, charts, tables, and headers across the entire deck with zero manual reformatting.

---

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** apply global logos, footers, fonts, and colors on the **top-most parent Slide Master**, not on individual child layouts.
- **ALWAYS** preserve all 5 core placeholders (`Title`, `Text/Content`, `Date`, `Footer`, `Slide Number`) on the parent master to protect inheritance when merging decks.
- **ALWAYS** select colors from the **Theme Colors** top row (never `Recent Colors` / hardcoded RGB) so global theme switching cascades automatically.
- **ALWAYS** set `Hyperlink` and `Followed Hyperlink` to the same HEX code so clicked navigation buttons never turn purple.
- **ALWAYS** paste external slides using **`Use Destination Theme`** to avoid duplicate Slide Masters and bloated files.

### NEVER DO
- **NEVER** draw regular shapes (`Insert > Shapes`) or static pictures on a child layout expecting collaborators to type or drop photos inside them—use **`Insert Placeholder`**.
- **NEVER** paste company logos manually onto every individual slide (bloats file size and breaks alignment).
- **NEVER** override fonts manually slide-by-slide instead of editing **Theme Fonts**.
- **NEVER** leave unused clutter layouts in a shared corporate `.potx` template.

---

## Protocol & Verification Gate

Follow [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) for multilingual execution, 2-round intake (Fast-Track skip + Pre-Build Brief), and Anti-AI-Slop rules.

- **Intake focus:** Confirm (1) brand tone, (2) 12-slot palette HEX + locked `Hyperlink`, (3) language/bilingual/RTL/CJK fonts, (4) child layout inventory (`8` core: Cover, Divider, Title+Content, 2/3-Col, Chart+Insight, KPI, Photo Grid, Quote, Closing), (5) logo/legal/date/footer/slide #/Home button, (6) `.potx`/`.pptx`/`python-pptx`, ratio (`16:9`/`4:3`/A4), B&W print.
- **Tri-slot & RTL master:** Bind `a:latin`, `a:cs`, `a:ea` (`1.15–1.35×` line spacing for diacritics/CJK); mirror title/logo/footer/slide #/nav rail horizontally for RTL with default `rtl="1"` + `algn="r"` placeholders; default templates to `Objects`/`Words` Morph (never `byChar` on cursive).
- **Verify:** All 5 parent placeholders intact (`Title`, `Text`, `Date`, `Footer`, `Slide Number`), Theme Color slots only (zero rogue RGBs), `Hyperlink == Followed Hyperlink`, real `Insert Placeholder` boxes, zero duplicate Masters, `Home > Reset` snaps cleanly, WCAG AA `>= 4.5:1` + `View > Grayscale`. Handoff via [`powerpoint-studio-orchestrator`](../powerpoint-studio-orchestrator/SKILL.md).
