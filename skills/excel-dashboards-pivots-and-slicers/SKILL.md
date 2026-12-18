---
name: excel-dashboards-pivots-and-slicers
description: >-
  Guides building refreshable, consulting-grade Excel dashboards, Power Query
  ETL pipelines, Pivot Tables with Calculated Items and borderless Slicers,
  no-macro Activity Trackers with 100% stacked progress bars, McKinsey radial
  bar charts, custom hyperlinked navigation sidebars, split-screen comparisons,
  and automated stock control sheets with conditional formatting in Arabic and
  English Excel interfaces.
---

# Excel Dashboards, Pivot Tables & Slicers — لوحات إكسل الاحترافية

Operational runbook for transforming raw spreadsheets and recurring CSV folders into clean, interactive, one-click refreshable Excel dashboards and trackers with bilingual English/Arabic Excel UI click paths.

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
1. Open `Data > Get Data > From File > From Folder` (`البيانات > إحضار البيانات > من ملف > من مجلد`) → click **Transform Data** (`تحويل البيانات`).
2. Filter `Extension` column to keep `.csv` / `.xlsx` only (exclude `~$` temp files).
3. Extract filename metadata via `Home > Split Column > By Delimiter` (`الشريط الرئيسي > تقسيم العمود > حسب المحدد`) → click **Combine Files** → run `Clean`, `Trim`, verify data types, and add formulas via `Add Column > Custom Column`.
4. **Load cleanly:** Standard reports load to **PivotTable Report**; datasets `> 1,048,576` rows MUST load as **`Only Create Connection` + `Add this data to the Data Model`**.
5. Refresh monthly with **one click**: `Data > Refresh All` (`البيانات > تحديث الكل`).

### 2. PivotTable + Slicer Dashboard Architecture
1. Convert raw ranges to official Excel Tables (**`Ctrl + T`**) so PivotTables auto-expand on refresh.
2. Insert PivotTables (**`Alt + N + V + T`** | `إدراج > PivotTable`) on a dedicated **`KPIs`** calculation sheet.
3. Combine sub-categories via `PivotTable Analyze > Fields, Items, & Sets > Calculated Item` (`تحليل PivotTable > الحقول والعناصر والمجموعات > عنصر محسوب`), then hide raw ungrouped items.
4. **Disable `GetPivotData` before linking KPI cards:** `PivotTable Analyze > PivotTable > Options dropdown > uncheck Generate GetPivotData` (`إلغاء تحديد إنشاء GetPivotData`) so card links (`=KPIs!B4`) stay draggable and clean.
5. Insert PivotCharts (**`Alt + F1`**) → hide field buttons (`Hide All Field Buttons`) → set `Axis Options > Maximum = 1.0` for `%` charts.
6. Insert Slicers (`Insert > Slicer` | `إدراج > مقسم طريقة العرض`) → right-click → `Slicer Settings > uncheck Display Header` → duplicate style with **`Fill: No Color`, `Border: None`**.
7. Connect every Slicer across all charts via **`Right-click Slicer > Report Connections`** (`اتصالات التقرير`).
8. Polish: hide gridlines (**`Alt + W + V + G`**), hide helper columns (**`Alt + H + O + U + C`**), stick to 1 base brand color, and uncheck PivotTable column autofit.

### 3. Dynamic Activity Tracker & Bonus Consulting Visuals
- **Activity Tracker:** Data Validation dropdowns (`High/Medium/Low`, `Done/In Work/Planned`) → Conditional Formatting auto-coloring → blue-font `=COUNTIF($E$2:$E$100, B2)` summary → **`100% Stacked Bar`** with mandatory **`Switch Row/Column`** and **`Gap Width: 0%`**.
- **McKinsey Radial Bar:** Helper column `= 100 - Value` → multi-ring **Doughnut Chart** → set helper slices to **`No Fill`** → remove title & legend.
- **Navigation Sidebar:** Dark-navy left column, white bold active row, link cells via **`Ctrl + K > Place in This Document`** (`مكان في هذا المستند`).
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
