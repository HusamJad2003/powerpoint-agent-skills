---
name: pbi-star-schema-and-data-modeling
description: >-
  Designs production-grade Star Schema data models in Microsoft Power BI
  Desktop, separating Fact and Dimension tables with single-direction 1:*
  relationships. Use this skill when the user asks about Star Schema vs. wide
  flat tables, Model View relationships, cardinality, cross-filter direction,
  role-playing dimensions (USERELATIONSHIP), Galaxy schemas, junk dimensions,
  dynamic gap-free DAX Date tables, disabling Auto date/time, _Measures table
  organization, PBIP Git projects, or TMDL View bulk editing.
---

# Power BI Star Schema & Data Modeling

Standalone runbook for building fast, unambiguous, VertiPaq-friendly semantic models in **Power BI Desktop**.

## Core Reference
- [Star Schema, Date Tables, PBIP & TMDL Modeling Guide](./references/star-schema-and-tmdl-guide.md)

## Universal Language & Locale Execution
- **Any-Language Interaction:** Interview, document grain statements, and deliver modeling guides natively in the user's language (LTR, RTL, or CJK scripts).
- **Multilingual Semantic Models:** Keep internal technical key names clean ASCII where tooling benefits, while providing **localized table/column/folder display names** (or **TMDL Translation layers** in `cultures/*.tmdl` for multi-language organizations).
- **Locale-Aware Date & Fiscal Calendars:** Parameterize `DimDate` for the user's **fiscal year start month** (`Fiscal Year`, `Fiscal Quarter`, `Fiscal Period`), regional **weekend/workweek** definition (e.g., Sunday–Thursday vs. Monday–Friday), and localized month/day labels via `FORMAT( 'DimDate'[Date], "MMMM", "<bcp-47>" )` sorted strictly by numeric `Month Number` / `Day of Week Number`.
- **Script, Sorting & BiDi Discipline:** Verify collation/sorting for Cyrillic, Greek, Indic, CJK, and RTL text dimensions (explicit sort-by columns where alphabetical ordering is undesirable), and keep surrogate keys numeric/ASCII to avoid mixed-script BiDi ambiguity in joins.
- **Canonical Syntax + Localized UI Labels:** Always write **canonical English DAX/TMDL syntax** (`CALENDAR`, `USERELATIONSHIP`, `Mark as date table`) paired with the user's localized Power BI Desktop menu captions.

## Mandatory Interactive Discovery Interview (Ask Before Building)
Before designing tables or editing TMDL, run a short **1–2 round interview** in the user's language:
1. **Analytical Decisions & Business Processes:** Which core questions or departments (Sales, Finance, Operations, HR) must this model answer?
2. **Language, Calendar & Regional Rules:** What language(s) do consumers use? Single-language or multi-language translations? What **fiscal year-end**, **week start day**, and **holiday/weekend** rules apply?
3. **Fact Grain & Role-Playing Dates:** What does **one row** represent in each Fact table, and which multiple date columns exist (e.g., `OrderDate`, `ShipDate`, `DueDate`)?
4. **Data Volume & Growth Horizon:** Approximate row counts per Fact table today, 3-year growth expectation, and whether multiple Facts require a **Galaxy Schema** with conformed dimensions?
5. **Dimensions, Hierarchies & Flags:** Which analytical slicers/drill-down hierarchies (`Region → Country → Store`, `Category → Product`) and low-cardinality flags (good candidates for a **Junk Dimension**) are required?
6. **Governance & Workflow:** Solo `.pbix` file or team **`.pbip` + Git + TMDL view** project? Any existing naming standards or Row-Level Security (RLS) roles?

- **Smart Recommended Defaults:** Pure Star Schema (`1:*` Single direction), gap-free `DimDate` (`Mark as date table`), `Auto date/time` OFF, `_Measures` table with display folders, hidden surrogate keys (`Don't summarize`), `.pbip` + TMDL view recommended for team models.
- **Fast-Track Rule:** If the user says *"use recommended defaults"* (or hands over an unambiguous schema spec), skip straight to the brief and proceed.
- **Pre-Build Confirmation Brief:** Present *(1) Fact table grain(s), (2) Dimension list + keys, (3) active vs. inactive role-playing relationships, (4) `DimDate` fiscal/locale settings, (5) governance/folder plan* and confirm before modifying the model.

## Target Architecture (Star Schema)

```mermaid
flowchart TB
    D1["DimDate (Date PK, Year, Quarter, Month)"] -->|"1 : * Single"| F["FactSales (DateKey, ProductKey, CustomerKey, Qty, NetSales)"]
    D2["DimProduct (ProductKey PK, Category, Subcategory)"] -->|"1 : * Single"| F
    D3["DimCustomer (CustomerKey PK, Region, Segment)"] -->|"1 : * Single"| F
    M["_Measures (Empty calculator container)"] -.->|"Home Table for DAX"| F
```

## 7-Step Modeling Procedure

1. **Declare the Grain:** Write one sentence stating what a single row represents in each **Fact table** (e.g., *"one order line"*). Split descriptive attributes out into **Dimension tables** (`Dim_Product`, `Dim_Customer`, `Dim_Store`, `Dim_Date`).
2. **Wire Clean `1:*` Relationships:** Open **Model view** → drag each Dimension's primary key (`1`) onto the Fact table's foreign key (`*`). Set **Cross-filter direction** to **`Single`** (`Dimension → Fact`). Use `Modeling > Manage relationships` to audit all links.
3. **Handle Multiple Dates & Flags Cleanly:**
   - **Role-Playing Dates** (e.g., `OrderDate` active, `ShipDate` inactive): activate secondary paths per measure with `USERELATIONSHIP()`.
   - **Junk Dimension:** bundle unrelated low-cardinality flags (`Promo`, `Channel`, `Status`) into one small table.
   - **Multiple Facts (Galaxy Schema):** share common Dimensions — *never* join Fact-to-Fact directly.
4. **Build a Gap-Free Date Table:** `Modeling > New Table` using `CALENDAR(DATE(YEAR(MIN(...)),1,1), DATE(YEAR(MAX(...)),12,31))`, add `Year`, `Quarter`, `Month Number`, `Month Name` (set **`Sort by column` → `Month Number`**), then click **`Table Tools > Mark as date table`**.
5. **Kill Hidden Bloat:** Go to `File > Options and settings > Options > Current File > Data Load` → **uncheck `Auto date/time`** and **`Autodetect new relationships`**.
6. **Hide Technical Keys & Stop Summing IDs:** Select FK/PK numeric ID columns → set **`Summarization > Don't summarize`** and hide technical keys from Report View.
7. **Create `_Measures` & Enable Code Workflow:** Add an empty **`_Measures`** table (leading underscore pins it to the top; `Measures` alone is reserved), hide its dummy column, and use **`TMDL view`** + **`.pbip`** projects for backups, bulk edits, and Git version control.

## Expected Result
A compact semantic model where every slicer filters predictably downward (`Dimension → Fact`), Time Intelligence works with zero gaps, visuals load quickly, and measures live in one organized `_Measures` container.

## ALWAYS DO Checklist
- **ALWAYS** split wide flat tables into narrow **Fact tables** and unique-key **Dimension tables** (`1:*`, **Single** direction).
- **ALWAYS** inspect **Model View relationships** *first* whenever visual numbers look wrong — before rewriting DAX.
- **ALWAYS** disable **`Auto date/time`** on multi-table or large models (hidden `LocalDateTable` objects can consume ~29% of RAM).
- **ALWAYS** mark your continuous, gap-free **`DimDate`** table via **`Mark as date table`** and sort `Month Name` by `Month Number`.
- **ALWAYS** set numeric ID columns to **`Don't summarize`** and hide surrogate keys from Report View.
- **ALWAYS** reuse Date tables and perform bulk renames via **TMDL view** (preserves `Sort by column` and formatting metadata).

## NEVER DO Checklist
- **NEVER** connect two **Fact tables** directly to each other.
- **NEVER** set cross-filter direction to **`Both`** (bi-directional) globally — it introduces filter ambiguity and degrades query performance.
- **NEVER** use **`Many-to-many (*:*)`** unless modeled intentionally with a proper bridge pattern and verified totals.
- **NEVER** leave date gaps (missing weekends/holidays/months) in a Date table used for Time Intelligence.
- **NEVER** name a table literally `Measures` (reserved keyword — use **`_Measures`** instead).

## Verification Steps
1. Open **Model view** and verify every relationship line shows **`1`** on the Dimension side, **`*`** on the Fact side, and a single arrow pointing toward the Fact table.
2. Check **Separate Layouts** (`Add related tables`) if the model has 2+ Fact tables to confirm zero ambiguous paths.
3. Confirm **`Auto date/time`** is unchecked and zero `LocalDateTable_*` bloat appears in DAX Studio / VertiPaq Analyzer.
4. Confirm **`_Measures`** shows the calculator icon at the top of the Data pane and `DimDate[Month Name]` sorts `January → December` (not alphabetically).

## Craft & Verification Gate
- **Anti-Slop Craft Bar:** Reject wide flat "one-giant-table" models, global bi-directional cross-filters, unaddressed date gaps, hidden `LocalDateTable_*` bloat, accidentally summed numeric IDs, and scattered measures hidden inside Fact tables. Every delivered schema must be **grain-declared, star-clean, fiscal/locale-aligned, and VertiPaq-lean**.
- **Pre-Delivery Check:** Confirm `1:*` **Single** relationships across Model View, zero Fact-to-Fact joins, `DimDate` marked as date table with localized sort-by columns, `Auto date/time` disabled, `_Measures` cleanly organized, and `.pbip`/TMDL artifacts cleanly saved when team versioning applies.
- **Cross-Skill Handoff:** For end-to-end multi-skill delivery (ETL → Star Schema → DAX → UX → Slides or Formal Report), coordinate through [`../power-skills-studio-orchestrator/SKILL.md`](../power-skills-studio-orchestrator/SKILL.md).
