---
name: ppt-slide-master-and-brand-themes
description: >-
  Configures PowerPoint Slide Master hierarchies, reusable child layouts with real
  placeholders, 12-slot custom theme color palettes, theme font pairings (including
  bilingual Arabic/English typography), Hyperlink/Followed Hyperlink color locks,
  default shape/text-box styling, Slide Sorter cleanup, and safe template import
  hygiene. Use when creating corporate templates, rebranding multi-slide decks,
  locking recurring logos/footers, or eliminating manual slide-by-slide formatting.
---

# PowerPoint Slide Master & Brand Themes

Build reusable, brand-locked `.pptx` / `.potx` foundations where updating a color, font, logo, or layout **once** cascades automatically across every slide in the deck.

## When to Use This Skill
- Setting up a new corporate, client, or recurring presentation template from scratch.
- Rebranding an existing presentation in minutes using custom **12-slot Theme Colors** and **Theme Fonts**.
- Locking logos, legal disclaimers, slide numbers, and Home buttons across all layouts without bloating file size.
- Designing custom content and picture placeholder layouts for non-designers on your team.
- Importing slides from external templates safely without spawning duplicate Slide Masters.

## Reference Guide
- [Master Layouts, Theme Color Tokens & Typography Reference](./references/master-layouts-and-tokens.md) — Step-by-step parent vs. child master workflow, 12-slot theme color architecture, Hyperlink color lock, bilingual EN/AR font pairings, bold display placeholder math, Slide Sorter cleanup, and `Use Destination Theme` rules.

## Core Execution Workflow
1. **Open Slide Master:** `View > Slide Master | عرض > الشكل الرئيسي للشرائح` (Shortcut: **`Shift + Normal View icon`** in bottom-right status bar).
2. **Edit the Top Parent Master First:** Select the largest top thumbnail (Theme Slide Master) to apply global fonts, colors, logo, footer, and disclaimers—keeping all **5 core placeholders** intact (`Title`, `Text`, `Date`, `Footer`, `Slide Number`).
3. **Define 12-Slot Theme Colors:** `Slide Master > Colors > Customize Colors | تخصيص الألوان` → lock 4 Light/Dark base slots, populate `Accent 1–6` with brand HEX values, and copy `Hyperlink` HEX into `Followed Hyperlink`.
4. **Define Theme Fonts:** `Slide Master > Fonts > Customize Fonts | تخصيص الخطوط` → bind `+Headings` and `+Body` (e.g., `Dubai` for AR/EN bilingual decks, `Poppins` / `Arial` for English).
5. **Build Clean Child Layouts:** Duplicate layouts, add editable **`Insert Placeholder | إدراج عنصر نائب`** boxes (never static shapes!), check `Hide Background Graphics` on cover/divider layouts, rename clearly, and delete unused defaults.
6. **Lock Defaults & Apply:** Set `Set as Default Shape` and `Set as Default Text Box`, click `Close Master View | إغلاق طريقة عرض الشكل الرئيسي`, and apply layouts via `Home > Layout | تخطيط` + `Home > Reset | إعادة تعيين`.

## Expected Visual Result
Every slide shares pixel-identical margins, logo placement, slide numbers, and cohesive brand colors. Switching a single Theme Color or Font instantly re-skins shapes, charts, tables, and headers across the entire deck with zero manual reformatting.

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** apply global logos, footers, fonts, and colors on the **top-most parent Slide Master**, not on individual child layouts.
- **ALWAYS** preserve all 5 core placeholders (`Title`, `Text/Content`, `Date`, `Footer`, `Slide Number`) on the parent master to protect inheritance when merging decks.
- **ALWAYS** select colors from the **Theme Colors** top row (never `Recent Colors` / hardcoded RGB) so global theme switching cascades automatically.
- **ALWAYS** set `Hyperlink` and `Followed Hyperlink` to the same HEX code so clicked navigation buttons never turn purple.
- **ALWAYS** paste external slides using **`Use Destination Theme | استخدام نسق الوجهة`** to avoid duplicate Slide Masters and bloated files.

### NEVER DO
- **NEVER** draw regular shapes (`Insert > Shapes`) or static pictures on a child layout expecting collaborators to type or drop photos inside them—use **`Insert Placeholder`**.
- **NEVER** paste company logos manually onto every individual slide (bloats file size and breaks alignment).
- **NEVER** override fonts manually slide-by-slide instead of editing **Theme Fonts**.
- **NEVER** leave unused clutter layouts in a shared corporate `.potx` template.
