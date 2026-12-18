---
name: excel-dashboards-pivots-and-slicers
description: >-
  Guides building refreshable, consulting-grade Excel dashboards, Power Query
  ETL pipelines, Pivot Tables with Calculated Items and borderless Slicers,
  no-macro Activity Trackers with 100% stacked progress bars, McKinsey radial
  bar charts, custom hyperlinked navigation sidebars, split-screen comparisons,
  and automated stock control sheets with conditional formatting in Microsoft
  Excel.
---

# Excel Dashboards, Pivot Tables & Slicers

Operational runbook for transforming raw spreadsheets and recurring CSV folders into clean, interactive, one-click refreshable Excel dashboards and trackers.

## Universal Language & Locale Execution
- **Any-Language Workbooks:** Interview, label KPIs/slicers/navigation sidebars, and document sheet logic natively in **any language worldwide** (LTR, RTL, or CJK).
- **RTL Excel Sheet Mirroring:** For RTL languages (Arabic, Hebrew, Persian, Urdu), enable **`Page Layout > Sheet Right-to-Left`** (`DisplayRightToLeft = True`), place the **dark navigation sidebar on the right**, and mirror KPI card rows, slicer docks, and chart progression (**Top-Right → Bottom-Left**).
- **Locale-Aware Number, Currency & Date Formats:** Use explicit Excel custom formats (with `[$-<lcid>]` locale codes when sharing across regions) for currencies, thousand/decimal separators, percentage signs, and **fiscal year groupings** — avoid hardcoded `$` signs on non-USD workbooks.
- **Script-Safe Fonts & Overflow Protection:** Pick clean system-available fonts for Latin, Cyrillic, Greek, Indic, Thai, CJK, and RTL text with generous column widths and row heights so localized labels never wrap awkwardly or trigger `###` truncation.
- **Canonical Formula Syntax + Localized UI Labels:** Author formulas in **canonical English Excel/M syntax** (`COUNTIF`, `IF`, `SUMIFS`, `Table.Combine`), noting that Excel auto-translates function names in localized Desktop UIs and may swap `,` for `;` list separators based on OS Regional Settings.

## Mandatory Interactive Discovery Interview (Ask Before Building)
Before building Power Query connections, PivotTables, or dashboard layouts, run a crisp **1–2 round interview** in the user's language:
1. **Dashboard Purpose & Users:** Is this an executive KPI dashboard, monthly folder report, activity tracker, or stock-control sheet, and who refreshes/consumes it?
2. **Language, Script & Locale:** What display language, sheet direction (`LTR` or `Sheet Right-to-Left`), currency/decimal/date format, and fiscal year rules apply?
3. **Data Sources, Volume & Cadence:** Single sheet or recurring CSV/XLSX folder? Approximate row count (**`<1M` worksheet** vs. **`>1,048,576` Data Model**)? How often does `Refresh All` run?
4. **KPIs, Visuals & Thresholds:** Which KPI cards, PivotTables/Calculated Items, Slicers, specialty charts (**100% Stacked Bar**, **McKinsey Radial Bar**), or conditional alert thresholds (e.g., `Available <= 20`) are needed?
5. **Visual Aesthetic & Layout:** Light studio minimal, warm corporate, or dark executive theme? Exact brand hex color (`1 base accent + neutral grays`), navigation sidebar placement (left/right), and icon preferences?
6. **Platform & Sharing Constraints:** Desktop Windows/Mac vs. Excel for the Web, no-macro policy, protection needs, and 1-page PDF/print targets?

- **Smart Recommended Defaults:** Official Excel Table (`Ctrl + T`), separate `Data` / `KPIs` / `Dashboard` tabs, `Generate GetPivotData` OFF, borderless transparent Slicers wired to all Pivots, `Autofit column widths` OFF, gridlines OFF, 1 base brand color + neutral grays.
- **Fast-Track Rule:** If the user says *"use recommended defaults"* (or provides complete workbook specs), skip straight to the brief and execute.
- **Pre-Build Confirmation Brief:** Summarize *(1) tab architecture, (2) LTR/RTL + locale format settings, (3) source → Power Query / Data Model flow, (4) KPI/chart/slicer roster, (5) theme & refresh workflow* in 5 concise bullets before building.

## Component Decision Table

| Dashboard / Tracker Need | Best Technique | Reference |
| :--- | :--- | :--- |
| Combine & clean recurring monthly folders (`>1M` rows) | Power Query ETL (`From Folder` + Data Model) | [excel-dashboards-and-charts.md](./references/excel-dashboards-and-charts.md) |
| Interactive KPI summaries & multi-chart filtering | Excel Table + PivotTable + Calculated Items + Slicers | [excel-dashboards-and-charts.md](./references/excel-dashboards-and-charts.md) |
| No-macro task tracker with progress bar | Data Validation + Conditional Formatting + `COUNTIF` + 100% Stacked Bar | [excel-dashboards-and-charts.md](./references/excel-dashboards-and-charts.md) |
| Interactive row completion checkboxes | Form Control Check Box (`Developer` tab) linked to boolean cells | [excel-dashboards-and-charts.md](./references/excel-dashboards-and-charts.md) |
| Consulting-style curved progress chart | McKinsey Radial Bar (multi-ring Doughnut + `100 - Value` helper) | [excel-dashboards-and-charts.md](./references/excel-dashboards-and-charts.md) |
| App-like tab switching across sheets | Custom Dark Navigation Sidebar + `Ctrl + K` internal links | [excel-dashboards-and-charts.md](./references/excel-dashboards-and-charts.md) |
| Compare distant columns side-by-side (e.g., 2016 vs. 2026) | `Freeze Panes` + `Split` window view | [excel-dashboards-and-charts.md](./references/excel-dashboards-and-charts.md) |
| Retail inventory with automated reorder warnings | `IF` threshold formula + Red Conditional Formatting | [excel-dashboards-and-charts.md](./references/excel-dashboards-and-charts.md) |

## Core Procedures

### 1. Power Query ETL Foundation (`Alt + F12`)
1. Open `Data > Get Data > From File > From Folder` → click **Transform Data**.
2. Filter `Extension` column to keep `.csv` / `.xlsx` only (exclude `~$` temp files).
3. Extract filename metadata via `Home > Split Column > By Delimiter` → click **Combine Files** → run `Clean`, `Trim`, verify data types, and add formulas via `Add Column > Custom Column`.
4. **Load cleanly:** Standard reports load to **PivotTable Report**; datasets `> 1,048,576` rows MUST load as **`Only Create Connection` + `Add this data to the Data Model`**.
5. Refresh monthly with **one click**: `Data > Refresh All`.

### 2. PivotTable + Slicer Dashboard Architecture
1. Convert raw ranges to official Excel Tables (**`Ctrl + T`**) so PivotTables auto-expand on refresh.
2. Insert PivotTables (**`Alt + N + V + T`** | `Insert > PivotTable`) on a dedicated **`KPIs`** calculation sheet.
3. Combine sub-categories via `PivotTable Analyze > Fields, Items, & Sets > Calculated Item`, then hide raw ungrouped items.
4. **Disable `GetPivotData` before linking KPI cards:** `PivotTable Analyze > PivotTable > Options dropdown > uncheck Generate GetPivotData` so card links (`=KPIs!B4`) stay draggable and clean.
5. Insert PivotCharts (**`Alt + F1`**) → hide field buttons (`Hide All Field Buttons`) → set `Axis Options > Maximum = 1.0` for `%` charts.
6. Insert Slicers (`Insert > Slicer`) → right-click → `Slicer Settings > uncheck Display Header` → duplicate style with **`Fill: No Color`, `Border: None`**.
7. Connect every Slicer across all charts via **`Right-click Slicer > Report Connections`**.
8. Polish: hide gridlines (**`Alt + W + V + G`**), hide helper columns (**`Alt + H + O + U + C`**), stick to 1 base brand color, and uncheck PivotTable column autofit.

### 3. Dynamic Activity Tracker & Bonus Consulting Visuals
- **Activity Tracker:** Data Validation dropdowns (`High/Medium/Low`, `Done/In Work/Planned`) → Conditional Formatting auto-coloring → blue-font `=COUNTIF($E$2:$E$100, B2)` summary → **`100% Stacked Bar`** with mandatory **`Switch Row/Column`** and **`Gap Width: 0%`**.
- **McKinsey Radial Bar:** Helper column `= 100 - Value` → multi-ring **Doughnut Chart** → set helper slices to **`No Fill`** → remove title & legend.
- **Navigation Sidebar:** Dark-navy left column, white bold active row, link cells via **`Ctrl + K > Place in This Document`**.
- **Stock Control:** `Available = Qty_in_Hand - Qty_Sold`; `Status = IF(Available<=20, "Reorder", "Available")`; Conditional Formatting fills `"Reorder"` in **Red**.

## ALWAYS DO Checklist
- **ALWAYS** wrap raw tabular sources in an Excel Table (`Ctrl + T`) before building PivotTables or Power Query references.
- **ALWAYS** place PivotTables on a separate `KPIs` / `Calculations` tab and keep the front-end `Dashboard` tab strictly visual.
- **ALWAYS** uncheck **`Generate GetPivotData`** before referencing PivotTable cells inside KPI cards or formulas.
- **ALWAYS** connect Slicers to *every* relevant PivotTable via **`Report Connections`** and disable PivotTable column autofit (`Options > Autofit column widths on update` OFF).
- **ALWAYS** load datasets exceeding `1,048,576` rows as **`Only Create Connection + Add to Data Model`**.
- **ALWAYS** run **`Switch Row/Column`** when building a unified 100% Stacked Bar progress chart and color formula-driven summary cells **blue** so teammates don't overwrite them.
- **ALWAYS** create the `= 100 - Value` helper column before building a McKinsey Radial Bar Doughnut chart.
- **ALWAYS** use `Reference` (not `Duplicate`) when branching base queries inside Power Query.

## NEVER DO Checklist
- **NEVER** load uncleaned folders directly with raw `Load` instead of `Transform Data`.
- **NEVER** paste `>1M` rows directly into a worksheet tab (freezes or truncates data).
- **NEVER** leave default Slicer headers/borders or PivotChart gray field buttons cluttering an executive dashboard.
- **NEVER** hardcode `"Reorder"` text in stock control sheets instead of formula-driven `IF` alerts.
- **NEVER** skip `Switch Row/Column` on the Activity Tracker progress bar (plots 3 separate bars instead of 1 unified bar).
- **NEVER** leave worksheet gridlines visible on a final presentation-ready Excel dashboard.

## Verification Steps
1. **Refresh Test:** Add one test row to the source Table (or drop a matching CSV in the Power Query folder), click **`Data > Refresh All`**, and confirm all PivotTables, KPI cards, and charts update without scrambling column widths.
2. **Slicer Test:** Click each Slicer value and verify *all* connected charts/KPI cards filter simultaneously.
3. **Visual Polish Test:** Confirm zero gridlines, zero field buttons, borderless slicers, single unified 100% stacked bar on trackers, `No Fill` helper arcs on radial charts, and matching white active row across every hyperlinked sidebar sheet.

## References
- [Power Query ETL, PivotTables, Slicers, Activity Trackers, McKinsey Radial Charts, Sidebars, Split Screen & Stock Control](./references/excel-dashboards-and-charts.md)

## Craft & Verification Gate
- **Anti-Slop Craft Bar:** Reject default garish Office blue charts, visible gridlines, cluttered slicer headers/borders, gray PivotChart field buttons, mixed formulas on the `Dashboard` tab, hardcoded `"Reorder"` labels, `GetPivotData` spaghetti, and `>1M`-row worksheet pastes. Every workbook must feel like a **consulting-grade analytical app with one-click refresh**.
- **Pre-Delivery Check:** Test `Data > Refresh All` with one new record, click every Slicer to verify cross-chart filtering, confirm `###`-free column widths across localized labels, check `DisplayRightToLeft` mirroring (if RTL), and verify clean `Data` / `KPIs` / `Dashboard` tab separation.
- **Cross-Skill Handoff:** For end-to-end multi-skill delivery (Excel Dashboards → 1-Page Print/Macros → Power BI Upgrade → PowerPoint Executive Deck), coordinate through [`../power-skills-studio-orchestrator/SKILL.md`](../power-skills-studio-orchestrator/SKILL.md).
