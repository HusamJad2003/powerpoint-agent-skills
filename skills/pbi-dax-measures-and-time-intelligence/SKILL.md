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

# Power BI DAX Measures & Time Intelligence — معادلات DAX والذكاء الزمني

Standalone bilingual (EN + AR) runbook for writing clean, filter-context-aware DAX formulas inside Power BI Desktop.

## Core Reference
- [Complete DAX Cookbook, Time Intelligence, Field Parameters & Visual Calcs](./references/dax-cookbook-and-patterns.md)

## Measures vs. Calculated Columns vs. Visual Calculations

| Type | Evaluation Timing | RAM Footprint | Use For |
| :--- | :--- | :--- | :--- |
| **Explicit Measure (`مقياس صريح`)** | Dynamic query time (**Filter Context**) | Minimal | **All KPIs, sums, averages, ratios, growth %** |
| **Calculated Column (`عمود محسوب`)** | Static refresh time (**Row Context**) | High (stored per row) | *Only* static attributes used in **Slicers** or axes |
| **Visual Calculation (`حساب مرئي`)** | Scoped to one visual's aggregated matrix | Zero model bloat | Running totals (`RUNNINGSUM`), rolling deltas (`PREVIOUS`), `%` of visual |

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
| Switch chart metric dynamically | **Field Parameters** | `Modeling > New parameter > Fields` (`معلمات الحقول`) |

## Core Build Steps (EN + AR)
1. Create **`_Measures`** container (`Modeling > New table` \| `النمذجة > جدول جديد` → `_Measures = { 1 }`; hide placeholder column).
2. Click **`Home > New measure`** (`مقياس جديد`), set **`Measure tools > Home table: _Measures`**, and format with **`Shift + Enter`** line breaks.
3. Always write **`'Table'[Column]`** for columns and **`[Measure Name]`** (unprefixed) for measures.
4. For **Field Parameters**, add **Explicit Measures only**, set slicer to **`Tile` + `Single Select`**, and place parameter on chart **Values/Y-axis**.
5. Test complex formulas in **`DAX query view` (`عرض استعلام DAX`)** and cross-check visuals via **`Right-click > Show as a table` (`إظهار كجدول`)**.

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
