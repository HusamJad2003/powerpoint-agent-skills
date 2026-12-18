---
name: pbi-power-query-etl-and-data-prep
description: >-
  Guides Power Query ETL, data cleaning, reshaping, and storage-mode selection
  in Microsoft Power BI Desktop and Excel. Use this skill when the user asks
  to connect data sources, choose Import vs. DirectQuery vs. Composite models,
  open Transform Data, clean text and data types, unpivot cross-tab sheets,
  split columns, group rows, merge or append queries, combine folders of CSV
  or Excel files, optimize Applied Steps, or fix moved source file paths.
---

# Power BI Power Query ETL & Data Prep — تنظيف وتجهيز البيانات بـ Power Query

Standalone bilingual (EN + AR) runbook for repeatable Extract-Transform-Load (ETL) inside **Power Query Editor** before building a data model or writing DAX.

## Core Reference
- [Power Query ETL, Transformations & Connectivity Guide](./references/power-query-etl-guide.md)

## Quick Decision: Storage Mode

| Mode | Where Data Lives | Use When | Avoid When |
| :--- | :--- | :--- | :--- |
| **Import** *(Default)* | Compressed in-memory (VertiPaq) | 90%+ of reports; fastest performance; full DAX & Power Query (`1 GB` Pro / `10 GB+` Premium) | Strict real-time streaming or memory limits exceeded |
| **DirectQuery** | Source database (live queries) | Huge datasets exceeding Import limits or real-time monitoring | Operational OLTP sources (causes slow 10–20 s visual loads) |
| **Composite Model** | Hybrid (Import + DirectQuery) | Import aggregated summary table + DirectQuery granular detail | Simple single-source reports |

## Standard 8-Step Power Query Pipeline (EN + AR)

1. **Open the Editor:** `Home > Transform data` (`الشريط الرئيسي > تحويل البيانات`) — *never click raw `Load` on uncleaned files*.
2. **Reduce Early (Performance):** Select only needed columns (`Ctrl + Click`) → right-click → **`Remove Other Columns` (`إزالة الأعمدة الأخرى`)**. Drop blank rows and duplicates via `Home > Remove Rows` (`إزالة الصفوف`).
3. **Promote Headers & Lock Types:** `Home > Use First Row as Headers` (`استخدام الصف الأول كرؤوس`). Explicitly verify every column's data type (`Whole Number`, `Fixed Decimal`, `Date`, `Text`) — auto-detection scans only the **first 200 rows**.
4. **Sanitize Text:** Select text columns → `Transform > Format > Clean` (`تنظيف` — non-printable breaks) → `Trim` (`اقتطاع` — leading/trailing spaces).
5. **Reshape Cross-Tabs (`Unpivot`):** Select non-period ID columns → `Transform > Unpivot Columns > Unpivot Other Columns` (`تحويل > إلغاء تبديل الأعمدة > إلغاء تبديل الأعمدة الأخرى`) to turn wide month columns (`Jan, Feb, Mar`) into filterable rows (`Attribute`, `Value`).
6. **Split, Group & Derive:** Use `Split Column > By Delimiter` (`تقسيم العمود > حسب محدد`), `Transform > Group By` (`تجميع حسب`), or `Add Column > Conditional Column` (`إضافة عمود > عمود شرطي`) for no-code `IF/ELSE` rules.
7. **Combine Tables:** Use **`Append Queries` (`إلحاق الاستعلامات`)** to stack matching schemas vertically (`SQL UNION`), or **`Merge Queries` (`دمج الاستعلامات`)** to join lookup columns horizontally (`SQL JOIN`).
8. **Hygiene & Load:** Rename `Applied Steps` with **`F2`**, uncheck **`Enable Load`** on staging/helper queries, use **`Reference`** instead of `Duplicate` when branching, then click **`Home > Close & Apply` (`إغلاق وتطبيق`)**.

## Expected Result
Every refresh replays the exact recorded M-code pipeline cleanly in one click, producing narrow, strongly typed, duplicate-free tables ready for a Star Schema — zero manual copy-pasting or broken spreadsheet formulas.

## ALWAYS DO Checklist
- **ALWAYS** choose **Import** mode by default unless real-time or dataset-size constraints force DirectQuery/Composite.
- **ALWAYS** remove unused columns and filter rows *before* changing data types or adding calculated columns.
- **ALWAYS** clean, trim, deduplicate, and unpivot wide cross-tabs inside Power Query rather than fixing them manually in Excel or DAX.
- **ALWAYS** disable `Enable Load` on intermediate staging or folder-helper queries so they don't bloat the semantic model.
- **ALWAYS** check the `Applied Steps > Source > gear icon > Browse` path when a source file moves.

## NEVER DO Checklist
- **NEVER** load raw messy spreadsheets straight into the model without opening `Transform data`.
- **NEVER** leave dates, currency, or numeric quantities typed as `Text` (breaks `SUM` and time-series axes).
- **NEVER** leave month names (`Jan, Feb, Mar`) as separate columns when you need time-based filtering or DAX Time Intelligence.
- **NEVER** rely on Power Query's automatic data-type step blindly (it inspects only the first 200 rows).
- **NEVER** connect DirectQuery directly to a transactional OLTP database expecting instant sub-second visual interactions.

## Verification Steps
1. Inspect every column header icon (`ABC`, `123`, `1.2`, Calendar) in Power Query Preview to confirm zero misclassified types.
2. Check **Column Quality** (`View > Column quality` \| `عرض > جودة العمود`) to confirm `0%` unexpected errors/blanks on key columns.
3. Click **`Close & Apply`** and verify staging helper queries do **not** appear in the Report View Data pane.
4. Click **`Home > Refresh`** (`تحديث`) once to confirm the pipeline executes end-to-end with zero errors.
