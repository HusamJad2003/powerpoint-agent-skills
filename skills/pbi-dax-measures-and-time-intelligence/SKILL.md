---
name: pbi-dax-measures-and-time-intelligence
description: >-
  Writes accurate, high-performance DAX measures, iterators, lookup logic,
  variables, Time Intelligence, Field Parameters, and Visual Calculations in
  Microsoft Power BI Desktop. Use this skill when the user asks to create or
  debug DAX measures vs. calculated columns, organize a _Measures table, write
  CALCULATE, SUMX, AVERAGEX, IF, SWITCH(TRUE()), LOOKUPVALUE, VAR/RETURN,
  DIVIDE, USERELATIONSHIP, MTD/QTD/YTD, SAMEPERIODLASTYEAR, DATEADD,
  DATESINPERIOD, Calculation Groups, Field Parameters, or Visual Calculations.
---

# Power BI DAX Measures & Time Intelligence

Standalone runbook for writing clean, filter-context-aware DAX formulas inside Power BI Desktop.

## Core Reference
- [Complete DAX Cookbook, Time Intelligence, Field Parameters & Visual Calcs](./references/dax-cookbook-and-patterns.md)

## Universal Language & Locale Execution
- **Any-Language Interaction:** Interview, annotate formula logic, and summarize business definitions in the user's preferred language (LTR, RTL, or CJK scripts).
- **Canonical English DAX + Localized Separators:** Always author **canonical English DAX function names** (`CALCULATE`, `SUMX`, `DIVIDE`, `SWITCH`, `SAMEPERIODLASTYEAR`). Flag clearly when a user's regional Power BI Desktop setting expects **semicolon (`;`)** list separators and comma decimal separators instead of English US commas (`,`).
- **Locale-Aware Currencies & Formats:** Apply explicit **currency symbols**, decimal precision, negative-number formatting, and **Dynamic Format Strings** for multi-currency or unit-switching (`K / M / B`) scenarios — never hardcode `$` when the user reports in `EUR`, `GBP`, `SAR`, `AED`, `JPY`, `INR`, or local units.
- **Fiscal & Cultural Time Intelligence:** Match `TOTALYTD` / `TOTALQTD` year-end parameters (e.g., `"6-30"`, `"3-31"`, `"12-31"`) and rolling-window definitions to the organization's actual fiscal calendar, weekend days, and week-numbering convention.
- **Localized Status & Display Captions:** Write measure **display names, descriptions, display folders, and `SWITCH(TRUE())` status labels** in the user's language (avoiding overly long strings or fragile truncation on RTL/CJK/Indic visuals) while keeping `fx` hex sentiment colors consistent.

## Mandatory Interactive Discovery Interview (Ask Before Building)
Before authoring measures or calculation groups, run a focused **1–2 round interview** in the user's language:
1. **Business KPIs & Decisions:** Which metrics are mission-critical (revenue, margin, churn, SLA, variance) and how will stakeholders act on them?
2. **Language, Currency & Calendar:** What display language, Desktop separator locale (`,` vs. `;`), currency/unit format, decimal precision, and **fiscal year-end date** apply?
3. **Model Schema Verification:** What are the exact **Fact/Dimension table names**, column names, key types, and active vs. inactive relationships (or share a TMDL/Model View snippet)?
4. **Time & Comparison Logic:** Which comparisons are needed — `MTD / QTD / YTD`, `MoM / YoY`, `Rolling 3/6/12M`, `Actual vs. Budget`, `% of Parent`, or `Rank`?
5. **Dynamic UX Requirements:** Should we build **Field Parameters** (metric switching), **Calculation Groups** (eliminating duplicate period measures), **Visual Calculations**, or **`fx` color/icon measures**?
6. **Edge Cases & Blank Policy:** Should divide-by-zero and missing periods return **`BLANK()`** (recommended for sparse charts) or **`0`** (for executive KPI cards)?

- **Smart Recommended Defaults:** Explicit measures inside `_Measures` with Display Folders, `VAR ... RETURN` structure, `DIVIDE()` safety, `BLANK()` on trend charts (`0` only where requested for cards), Calculation Group whenever 4+ base metrics share identical period logic.
- **Fast-Track Rule:** If the user says *"use recommended defaults"* (or provides complete schema + KPI definitions), skip directly to the brief and execute.
- **Pre-Build Confirmation Brief:** Confirm *(1) exact target table/column names, (2) measure catalog & formulas scope, (3) currency/locale/fiscal year-end, (4) `BLANK` vs. `0` policy, (5) Display Folder layout* before outputting final DAX.

## Measures vs. Calculated Columns vs. Visual Calculations

| Type | Evaluation Timing | RAM Footprint | Use For |
| :--- | :--- | :--- | :--- |
| **Explicit Measure** | Dynamic query time (**Filter Context**) | Minimal | **All KPIs, sums, averages, ratios, growth %** |
| **Calculated Column** | Static refresh time (**Row Context**) | High (stored per row) | *Only* static attributes used in **Slicers** or axes |
| **Visual Calculation** | Scoped to one visual's aggregated matrix | Zero model bloat | Running totals (`RUNNINGSUM`), rolling deltas (`PREVIOUS`), `%` of visual |

## Golden Syntax & Pattern Selection

| Goal | Best DAX Function | Quick Pattern |
| :--- | :--- | :--- |
| Single-column total / distinct count | `SUM` / `DISTINCTCOUNT` | `SUM( FactSales[Quantity] )` |
| Safe ratio / division | `DIVIDE` | `DIVIDE( [Net Sales], [Orders], 0 )` |
| Row-by-row math in memory | `SUMX` / `AVERAGEX` | `SUMX( FactSales, FactSales[Qty] * FactSales[Price] )` |
| Modify Filter Context / override slicer | `CALCULATE` + `ALL` | `CALCULATE( [Net Sales], ALL( DimStore[Region] ) )` |
| Activate inactive role-playing date | `USERELATIONSHIP` | `CALCULATE( [Net Sales], USERELATIONSHIP( ... ) )` |
| Multi-condition tiering / `fx` color | `SWITCH(TRUE(), ...)` | Order `<` **smallest → largest** (`>` largest → smallest) |
| Cross-table lookup (no relationship) | `LOOKUPVALUE` | Match data types; use `RELATED()` if relationship exists |
| Reuse intermediate math once | `VAR ... RETURN` | Makes formulas faster, readable, and debuggable |
| Period-to-date / YoY / Rolling window | `TOTALYTD`, `SAMEPERIODLASTYEAR`, `DATESINPERIOD` | Reference marked `'DimDate'[Date]` |
| Switch chart metric dynamically | **Field Parameters** | `Modeling > New parameter > Fields` |

## Core Build Steps
1. Create **`_Measures`** container (`Modeling > New table` → `_Measures = { 1 }`; hide placeholder column).
2. Click **`Home > New measure`**, set **`Measure tools > Home table: _Measures`**, and format with **`Shift + Enter`** line breaks.
3. Always write **`'Table'[Column]`** for columns and **`[Measure Name]`** (unprefixed) for measures.
4. For **Field Parameters**, add **Explicit Measures only**, set slicer to **`Tile` + `Single Select`**, and place parameter on chart **Values/Y-axis**.
5. Test complex formulas in **`DAX query view`** and cross-check visuals via **`Right-click > Show as a table`**.

## ALWAYS DO Checklist
- **ALWAYS** wrap numeric aggregations in **Explicit Measures** inside `_Measures` rather than dragging raw columns onto visuals.
- **ALWAYS** use `SUMX` (not `SUM(Qty) * SUM(Price)`) whenever multiplying or operating across columns row-by-row.
- **ALWAYS** use **`DIVIDE()`** instead of raw `/` to handle divide-by-zero cleanly.
- **ALWAYS** order **`SWITCH(TRUE(), ...)`** thresholds from most restrictive to least restrictive.
- **ALWAYS** use **`VAR / RETURN`** so repeated sub-expressions evaluate once per filter context.
- **ALWAYS** point Time Intelligence functions (`TOTALYTD`, `DATESMTD`, `SAMEPERIODLASTYEAR`, `DATESINPERIOD`) to a marked, gap-free **`'DimDate'[Date]`** table.
- **ALWAYS** put **Explicit Measures only** inside Field Parameters used on chart value wells.
- **ALWAYS** verify AI-generated DAX against real column names and Filter Context before publishing.

## NEVER DO Checklist
- **NEVER** create a Calculated Column for margins, growth percentages, or KPIs that depend on slicer selections.
- **NEVER** write `= Fact[A] - Fact[B]` inside a Measure without an aggregation/iterator function.
- **NEVER** put `Price < 1000` *above* `Price < 150` in `SWITCH(TRUE(), ...)` — the lower branch becomes unreachable.
- **NEVER** create 30 duplicate `MTD/QTD/YTD` measures when a **Calculation Group** (`SELECTEDMEASURE()`) solves it cleanly.
- **NEVER** place raw unaggregated columns into a Field Parameter used on a chart axis/values well.

## Verification Steps
1. Open **`DAX query view`** and run `EVALUATE` over a test slice to confirm zero syntax or circular-dependency errors.
2. Right-click a matrix/card visual → **`Show as a table`** and verify totals match raw granularity (especially for `SUMX` and `AVERAGEX`).
3. Toggle a slicer to confirm `CALCULATE` / `ALL` / `YoY %` react dynamically and `DIVIDE` returns `BLANK()` or `0` (never `Infinity` / `NaN`).

## Craft & Verification Gate
- **Anti-Slop Craft Bar:** Reject unformatted one-line DAX walls, implicit raw-column aggregations, calculated columns masquerading as KPI measures, hardcoded `$` symbols on non-USD reports, copy-pasted 30-measure time-intelligence bloat (use Calculation Groups), and unverified AI-guessed column names. Every measure must be **readable, locale-formatted, filter-context accurate, and edge-case safe**.
- **Pre-Delivery Check:** Confirm every formula uses exact verified `'Table'[Column]` / `[Measure]` names, `DIVIDE()` protects denominators, `VAR/RETURN` avoids repeated scans, fiscal year-end matches business policy, and `DAX query view` executes cleanly with zero circular dependencies.
- **Cross-Skill Handoff:** For end-to-end multi-skill delivery (Model → DAX → Modern UX → Data Story Deck or Executive Report), coordinate through [`../power-skills-studio-orchestrator/SKILL.md`](../power-skills-studio-orchestrator/SKILL.md).
