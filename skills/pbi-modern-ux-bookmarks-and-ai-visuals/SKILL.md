---
name: pbi-modern-ux-bookmarks-and-ai-visuals
description: >-
  Designs app-like Microsoft Power BI Desktop executive dashboards with Ribbon
  mastery, custom PowerPoint/Figma backgrounds, Liquid Glass navigation,
  Card (new) KPIs, Matrix conditional formatting, Bookmarks/Slicer panels, AI
  visuals (Key Influencers, Decomposition Tree), and performance auditing. Use
  this skill when the user asks about Power BI UI/UX layout, Ribbon buttons,
  Optimize tab controls, slicer drawers, navigation buttons, conditional
  formatting, Small Multiples, Visual Interactions, TreeMap, AI root-cause
  visuals, Performance Analyzer, DAX Studio, or Tabular Editor BPA.
---

# Power BI Modern UX, Bookmarks & AI Visuals

Standalone runbook for turning clean semantic models into fast, executive-ready Power BI reports with app-like navigation and AI root-cause exploration.

## Core Reference
- [UX/UI, Ribbon Tabs, Bookmarks, AI Visuals & Performance Audit Guide](./references/powerbi-ux-ribbon-and-ai.md)

## Universal Language & Locale Execution
- **Any-Language Interaction:** Interview, write insight-driven chart titles, tooltips, and accessibility alt-text natively in the user's language while pairing canonical English Power BI Ribbon paths with localized UI labels.
- **Full RTL Canvas Mirroring:** For RTL languages (Arabic, Hebrew, Persian, Urdu), mirror the **entire layout**: navigation rail on the **right**, primary KPI anchor at **Top-Right**, reading order **Top-Right → Bottom-Left**, pop-out slicer drawer sliding/toggling from the **right**, right-aligned titles/labels, and verified bar/axis progression so visuals never read backwards.
- **Script-Safe Typography & Spacing:** Specify theme JSON fonts that natively render **Latin, Cyrillic, Greek, Indic, Thai, CJK, or RTL** glyphs cleanly; increase line-height and KPI card vertical padding slightly for tall diacritics, Indic conjuncts, or dense CJK characters so labels never clip.
- **Locale-Aware Formatting & Accessibility:** Localize currencies, thousand/decimal separators, date axis labels, `Card (new)` reference labels (`vs LM` / `vs LY` equivalents), and screen-reader alt-text. Never bake translated text or numbers into static SVG/PNG canvas backgrounds.
- **BiDi Isolation:** Keep mixed-script tokens (product SKUs, URLs, currency codes, Latin acronyms inside RTL copy) cleanly separated so punctuation and arrows render accurately.

## Mandatory Interactive Discovery Interview (Ask Before Building)
Before laying out pages, backgrounds, or bookmarks, run a concise **1–2 round interview** in the user's language:
1. **Executive Audience & Story:** Who consumes this report (Board, Ops, Analysts), how many pages are needed, and what top decision must Page 1 answer in 5 seconds?
2. **Language, Script Direction & Locale:** Which UI language(s), reading direction (`LTR` or `RTL` mirrored canvas), currency/date format, and WCAG accessibility contrast needs apply?
3. **Visual Aesthetic & Theme:** Which editorial feel (**crisp light studio**, **warm minimal**, **high-contrast corporate**, or **executive dark**), exact brand hex colors (1 accent + neutral grays), and background workflow (**PowerPoint PNG**, **Figma SVG**, or native shapes)?
4. **KPIs, Visual Mix & AI Exploration:** Which `5–7` KPI cards (`Card (new)` with reference labels), core trend/matrix visuals, and optional **AI visuals** (Key Influencers, Decomposition Tree) belong on each page?
5. **Navigation & Interactivity:** Left/right Liquid Glass rail, pop-out **Slicer Panel**, Field Parameter metric toggle, hover report-page tooltips, Bookmark navigator, or explicit cross-filter interactions?
6. **Target Device & Performance Budget:** Desktop 16:9 (`1280×720`), Service Web, Mobile layout, Embedded, or PDF export — and is every visual expected under **`<1–2 s`**?

- **Smart Recommended Defaults:** `1280×720` (16:9), crisp light/editorial neutral canvas with **1 brand accent + muted grays**, `5–7` KPIs + `5–7` visuals max, `Card (new)` reference labels, pop-out slicer drawer (`Data` UNCHECKED), zero baked-in background text.
- **Fast-Track Rule:** If the user says *"use recommended defaults"* (or supplies a finished brand kit + wireframe), skip straight to the brief and proceed.
- **Pre-Build Confirmation Brief:** Summarize *(1) page map & visual budget, (2) LTR/RTL layout grid, (3) hex palette & font pairing, (4) background & bookmark mechanics, (5) AI visuals & performance gate* before building.

## Executive Layout Formula (LTR & RTL)
- **Visual Budget:** **`5–7` visuals + `5–7` KPI cards max** per overview page.
- **Reading Order:** **LTR:** Top-Left → Bottom-Right · **RTL:** Top-Right → Bottom-Left.
- **3-Row Grid:** Top = KPI Cards (`Card (new)`) · Middle = Trends/Drivers (Line/Bar/Small Multiples) · Bottom = Granular Detail (Matrix/TreeMap/Decomposition Tree).

## 5 Core Capabilities

1. **Custom Layered Backgrounds (`PowerPoint 1280×720 PNG` / `Figma SVG`):**
   - Build Power BI visuals *first*, screenshot at **`View > Page view > Actual size`**, draw cards (`corner radius: 17`) around visuals, export background, and load as `Canvas background` (**Image fit: `Fit`**). Turn OFF redundant visual borders/backgrounds.
   - **Accessibility Rule:** Never bake text, numbers, or titles inside SVG/PNG backgrounds.
2. **Liquid Glass Navigation & `Card (new)` KPIs:**
   - Lock brand/sentiment palette via **`View > Themes > Customize current theme`**.
   - Use **`38 × 38 px`** SVG icons (`#0D0D0D` / white `40%` transparency) on Buttons styled for **`Default / Hover / Press / Selected`**.
   - Replace 3 separate cards with one **`Card (new)`** using **Reference labels** (`vs LM`, `vs LY`, `Show blank as: 0`, `fx` color measure).
3. **Matrix Polish, Interactions & Decluttering:**
   - Turn **`Data labels: ON`** and redundant **`X/Y value axis: OFF`**. Use 5 shades of 1 theme color (`~25%` steps).
   - Add Matrix **`Conditional formatting > Data bars`** (`Show bar only` if overlapping) + **`Icons`** (up/down triangles).
   - Configure cross-filtering explicitly via **`Format > Edit interactions`** (Filter vs. Highlight vs. None).
4. **Pop-Out Slicer Panel (`Bookmarks` + `Selection` + `Buttons`):**
   - Open **`View > Selection`** and **`View > Bookmarks`**.
   - Group drawer elements (`Right-click > Group` → `Slicer Panel`).
   - On *both* Open & Closed bookmarks: **UNCHECK `Data`**, **UNCHECK `Current Page`**, **CHECK `Display`**, pick **`Selected visuals`**, click **`Update`**.
   - Assign **`Action > Type: Bookmark`** to Filter/`X` buttons (or use **`Bookmark navigator`** / **`Apply all slicers`** on the **`Optimize`** tab).
5. **AI Visuals & Performance Audit:**
   - **Key Influencers:** Drag a **categorical column** into `Analyze` and related dimensions into `Explain by`. Check `Top segments`.
   - **Decomposition Tree:** Drag a **Measure** into `Analyze`, dimensions into `Explain by`, click **`+`** → AI **`High value / Low value`** (max `50` levels / `5,000` points).
   - **Audit Speed:** **`Optimize > Performance analyzer`** → **DAX Studio** (`Server Timings` + `VertiPaq Analyzer`) → **Tabular Editor BPA** (`F10`).

## ALWAYS DO Checklist
- **ALWAYS** size PowerPoint/Figma background boxes *to* your actual Power BI visuals (via an Actual Size screenshot).
- **ALWAYS** **uncheck `Data`** and **`Current Page`** and select **`Selected visuals`** on slicer-drawer / toggle Bookmarks.
- **ALWAYS** group drawer shapes/slicers in the Selection Pane before creating Bookmarks.
- **ALWAYS** use **Data labels ON + redundant axis OFF** and write insight-driven titles.
- **ALWAYS** test buttons inside Power BI Desktop with **`Ctrl + Click`**.
- **ALWAYS** run **`Performance analyzer`** (flag visuals `>1–2 s`) before production sign-off.

## NEVER DO Checklist
- **NEVER** leave `Data` checked on a navigation or drawer Bookmark (resets every filter the user selected!).
- **NEVER** bake text or KPI numbers inside Figma SVG backgrounds (unreadable to screen readers).
- **NEVER** use rainbow color palettes across categorical charts when 1 accent + muted grays tells the story cleanly.
- **NEVER** put a raw numeric Measure in **Key Influencers `Analyze`** when you want categorical outcome drivers.
- **NEVER** rely on Decomposition Tree AI splits in Power BI Report Server, Azure AS, or Publish to Web (unsupported).

## Verification Steps
1. Change a slicer value, close and reopen the Slicer Panel via **`Ctrl + Click`** — verify the slicer choice persists intact.
2. Verify every page uses `5–7` visuals max, clean alignment, zero overlapping Matrix text, and `Show blank as: 0` on KPI cards.
3. Open **`Optimize > Performance analyzer`**, click **`Start recording` → `Refresh visuals`**, and verify all visuals render cleanly under `1–2 s` (Import mode).

## Craft & Verification Gate
- **Anti-Slop Craft Bar:** Reject generic dark-navy neon-border dashboard templates, rainbow categorical charts, `>7`-visual crowded pages, baked-in text inside SVG/PNG backgrounds, redundant chart axes/borders, and bookmarks that silently wipe user slicers. Every page must deliver **crisp editorial hierarchy, gray-plus-one-accent contrast, mirrored LTR/RTL balance, and real interactive polish**.
- **Pre-Delivery Check:** Test **`Ctrl + Click`** on every navigation/drawer button (confirm slicers persist intact), check font rendering and diacritic padding across the target script, verify WCAG contrast and alt-text, and audit render times in **Performance Analyzer** (`<1–2 s` target).
- **Cross-Skill Handoff:** For end-to-end multi-skill delivery (Data Model → DAX → Executive UX → PowerPoint Deck or Board Report), coordinate through [`../power-skills-studio-orchestrator/SKILL.md`](../power-skills-studio-orchestrator/SKILL.md).
