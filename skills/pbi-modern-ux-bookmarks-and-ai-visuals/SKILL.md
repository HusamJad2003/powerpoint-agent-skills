---
name: pbi-modern-ux-bookmarks-and-ai-visuals
description: >-
  Designs app-like Microsoft Power BI Desktop executive dashboards with EN/AR
  Ribbon mastery, custom PowerPoint/Figma backgrounds, Liquid Glass navigation,
  Card (new) KPIs, Matrix conditional formatting, Bookmarks/Slicer panels, AI
  visuals (Key Influencers, Decomposition Tree), and performance auditing. Use
  this skill when the user asks about Power BI UI/UX layout, EN/AR Ribbon
  buttons, Optimize tab controls, slicer drawers, navigation buttons,
  conditional formatting, Small Multiples, Visual Interactions, TreeMap, AI
  root-cause visuals, Performance Analyzer, DAX Studio, or Tabular Editor BPA.
---

# Power BI Modern UX, Bookmarks & AI Visuals — واجهات باور بي آي والإشارات والذكاء الاصطناعي

Standalone bilingual (EN + AR) runbook for turning clean semantic models into fast, executive-ready Power BI reports with app-like navigation and AI root-cause exploration.

## Core Reference
- [UX/UI, EN+AR Ribbon Tabs, Bookmarks, AI Visuals & Performance Audit Guide](./references/powerbi-ux-ribbon-and-ai.md)

## Executive Layout Formula (RTL & LTR)
- **Visual Budget:** **`5–7` visuals + `5–7` KPI cards max** per overview page.
- **Reading Order:** **LTR (EN):** Top-Left → Bottom-Right · **RTL (AR):** Top-Right → Bottom-Left.
- **3-Row Grid:** Top = KPI Cards (`Card (new)`) · Middle = Trends/Drivers (Line/Bar/Small Multiples) · Bottom = Granular Detail (Matrix/TreeMap/Decomposition Tree).

## 5 Core Capabilities (EN + AR Click Paths)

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
   - Open **`View > Selection` (`التحديد`)** and **`View > Bookmarks` (`الإشارات المرجعية`)**.
   - Group drawer elements (`Right-click > Group` → `Slicer Panel`).
   - On *both* Open & Closed bookmarks: **UNCHECK `Data`**, **UNCHECK `Current Page`**, **CHECK `Display`**, pick **`Selected visuals`**, click **`Update`**.
   - Assign **`Action > Type: Bookmark`** to Filter/`X` buttons (or use **`Bookmark navigator`** / **`Apply all slicers`** on the **`Optimize` / `تحسين`** tab).
5. **AI Visuals & Performance Audit:**
   - **Key Influencers (`العوامل المؤثرة الرئيسية`):** Drag a **categorical column** into `Analyze` and related dimensions into `Explain by`. Check `Top segments`.
   - **Decomposition Tree (`شجرة التحليل`):** Drag a **Measure** into `Analyze`, dimensions into `Explain by`, click **`+`** → AI **`High value / Low value`** (max `50` levels / `5,000` points).
   - **Audit Speed:** **`Optimize > Performance analyzer` (`محلل الأداء`)** → **DAX Studio** (`Server Timings` + `VertiPaq Analyzer`) → **Tabular Editor BPA** (`F10`).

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
2. Verify every page uses `5–7` visuals max, clean RTL/LTR alignment, zero overlapping Matrix text, and `Show blank as: 0` on KPI cards.
3. Open **`Optimize > Performance analyzer`**, click **`Start recording` → `Refresh visuals`**, and verify all visuals render cleanly under `1–2 s` (Import mode).
