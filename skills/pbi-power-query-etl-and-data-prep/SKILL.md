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

# Power BI Power Query ETL & Data Prep

Standalone runbook for repeatable Extract-Transform-Load (ETL) inside **Power Query Editor** before building a data model or writing DAX.

## Core Reference
- [Power Query ETL, Transformations & Connectivity Guide](./references/power-query-etl-guide.md)

## Universal Language & Locale Execution
- **Any-Language Interaction:** Interview, explain every Applied Step, and document ETL rules in the user's chosen language (LTR Latin/European/Cyrillic/Greek/Indic/Thai, RTL Arabic/Hebrew/Persian/Urdu, or CJK Chinese/Japanese/Korean).
- **Locale-Aware Parsing & Encoding:** Always import delimited/CSV files with explicit **`UTF-8` (`65001`)** encoding to preserve non-ASCII scripts without garbled characters. Use **`Change Type with Locale`** (explicit BCP-47 culture such as `en-GB`, `de-DE`, `fr-FR`, `ar-SA`, `ja-JP`) whenever parsing dates (`DD/MM/YYYY` vs. `MM/DD/YYYY`), currency symbols, or comma/dot decimal separators — never trust OS default locale blindly.
- **Month/Day & Fiscal Safety:** Parse localized month/weekday text using explicit culture parameters rather than hardcoded English names, and confirm the target **fiscal year start month** before deriving period columns.
- **Canonical Syntax + Localized Labels:** Keep **canonical English M-language functions** (`Table.UnpivotOtherColumns`, `Text.Clean`, `Text.Trim`, `Table.Combine`, `Table.NestedJoin`) and Ribbon references paired with the user's localized Power BI/Excel UI captions and business-friendly column aliases.
- **RTL & Script Hygiene:** For RTL target workbooks/reports, note sheet mirroring (`DisplayRightToLeft = True`) when loading to Excel tables and isolate embedded LTR codes/SKUs/URLs (BiDi hygiene) so mixed-script text stays readable.

## Mandatory Interactive Discovery Interview (Ask Before Building)
Before writing M code or finalizing ETL steps, run a concise **1–2 round interview** in the user's language (ask only what is missing):
1. **Business Goal & Downstream Consumer:** What report, dashboard, or Excel model consumes these tables, and who owns refreshes?
2. **Language, Locale & Encoding:** What language should we respond/document in, what file encoding (`UTF-8`, `Windows-1252`, `Shift-JIS`), and what source date/decimal/currency locale apply?
3. **Sources, Structure & Volume:** Which files/folders/databases feed the pipeline (CSV, XLSX, SQL, SharePoint, Web), roughly how many rows/files, and are wide cross-tab sheets present?
4. **Storage Mode & Refresh SLA:** Is **Import** viable, or do real-time/size limits require **DirectQuery** or a **Composite Model**? How often will it refresh?
5. **Cleaning & Business Rules:** What are the primary keys for deduplication, blank/null rules, exclusion filters (e.g., `~$` temp files, test rows), and conditional columns needed?
6. **Destination & Path Portability:** Single workbook, Power BI Desktop `.pbix`/`.pbip`, or Dataflow? Should paths use a **Source Folder Parameter** for easy team/server handoff?

- **Smart Recommended Defaults:** `Import` mode, `UTF-8` encoding, `SourceFolderPath` parameter, early column pruning, explicit `Change Type with Locale`, `Enable Load` OFF on staging queries, `F2`-renamed steps.
- **Fast-Track Rule:** If the user says *"use recommended defaults"* (or provides complete specs upfront), skip straight to the brief and execute.
- **Pre-Build Confirmation Brief:** Summarize *(1) storage mode, (2) locale/encoding, (3) source → staging → output tables, (4) key cleaning/unpivot rules, (5) refresh design* in 5 compact bullets and confirm before building.

## Quick Decision: Storage Mode

| Mode | Where Data Lives | Use When | Avoid When |
| :--- | :--- | :--- | :--- |
| **Import** *(Default)* | Compressed in-memory (VertiPaq) | 90%+ of reports; fastest performance; full DAX & Power Query (`1 GB` Pro / `10 GB+` Premium) | Strict real-time streaming or memory limits exceeded |
| **DirectQuery** | Source database (live queries) | Huge datasets exceeding Import limits or real-time monitoring | Operational OLTP sources (causes slow 10–20 s visual loads) |
| **Composite Model** | Hybrid (Import + DirectQuery) | Import aggregated summary table + DirectQuery granular detail | Simple single-source reports |

## Standard 8-Step Power Query Pipeline

1. **Open the Editor:** `Home > Transform data` — *never click raw `Load` on uncleaned files*.
2. **Reduce Early (Performance):** Select only needed columns (`Ctrl + Click`) → right-click → **`Remove Other Columns`**. Drop blank rows and duplicates via `Home > Remove Rows`.
3. **Promote Headers & Lock Types:** `Home > Use First Row as Headers`. Explicitly verify every column's data type (`Whole Number`, `Fixed Decimal`, `Date`, `Text`) — auto-detection scans only the **first 200 rows**.
4. **Sanitize Text:** Select text columns → `Transform > Format > Clean` (removes non-printable line breaks) → `Trim` (removes leading/trailing spaces).
5. **Reshape Cross-Tabs (`Unpivot`):** Select non-period ID columns → `Transform > Unpivot Columns > Unpivot Other Columns` to turn wide month columns (`Jan, Feb, Mar`) into filterable rows (`Attribute`, `Value`).
6. **Split, Group & Derive:** Use `Split Column > By Delimiter`, `Transform > Group By`, or `Add Column > Conditional Column` for no-code `IF/ELSE` rules.
7. **Combine Tables:** Use **`Append Queries`** to stack matching schemas vertically (`SQL UNION`), or **`Merge Queries`** to join lookup columns horizontally (`SQL JOIN`).
8. **Hygiene & Load:** Rename `Applied Steps` with **`F2`**, uncheck **`Enable Load`** on staging/helper queries, use **`Reference`** instead of `Duplicate` when branching, then click **`Home > Close & Apply`**.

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
2. Check **Column Quality** (`View > Column quality`) to confirm `0%` unexpected errors/blanks on key columns.
3. Click **`Close & Apply`** and verify staging helper queries do **not** appear in the Report View Data pane.
4. Click **`Home > Refresh`** once to confirm the pipeline executes end-to-end with zero errors.

## Craft & Verification Gate
- **Anti-Slop Craft Bar:** Reject raw `Load` dumps, unexplained auto-generated `Changed Type1` chains, brittle user-desktop paths, blind OS-locale date parsing, and bloated models containing staging queries. Every delivered query must be **parameterized, self-documenting, locale-safe, strongly typed, and one-click refreshable**.
- **Pre-Delivery Check:** Confirm explicit UTF-8 / locale tags appear on file/date/number conversions, staging queries have `Enable Load` disabled, `Column quality` shows `0%` unexpected errors, and zero personal/hardcoded local file paths leak into shared templates.
- **Cross-Skill Handoff:** For end-to-end multi-skill delivery (Power Query → Star Schema → DAX → Executive UX → PowerPoint Deck or Report), coordinate through [`../power-skills-studio-orchestrator/SKILL.md`](../power-skills-studio-orchestrator/SKILL.md).
