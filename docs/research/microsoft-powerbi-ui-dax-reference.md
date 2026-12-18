# Microsoft Power BI Desktop UI, Power Query, Star Schema & DAX Reference

> **Document Type:** Verified Official Microsoft Learn Reference  
> **Verification Status:** All `learn.microsoft.com` links below were verified returning `HTTP 200`.  
> **Scope:** All 5 core Ribbon tabs, Power Query Editor, Model View and Star Schema, Bookmarks and Buttons, Field Parameters, Visual Calculations, core DAX functions, AI visuals, and PBIP/TMDL workflows.

---

## 1. Main Ribbon Tabs in Power BI Desktop

### 1.1 Home
| Button | Function |
|---|---|
| Get data / Excel workbook / SQL Server | Connects to local and cloud data sources |
| **Transform data** | Opens the **Power Query Editor** for ETL and data shaping |
| Refresh | Pulls updated source data and recalculates model visuals |
| New visual / Text box / More visuals | Adds native visuals or imports custom visuals from AppSource |
| **New measure / Quick measure** | Creates explicit DAX measures inside the `_Measures` table |
| Publish | Deploys the report and semantic model to the Power BI Service |

### 1.2 Insert
- **New page** (Blank / Duplicate)
- **Visuals & AI:** `Q&A`, **`Key influencers`**, **`Decomposition tree`**, `Narrative` (`Smart Narrative`)
- **Elements:** `Text box`, **`Buttons`** (`Back`, `Blank`, `Bookmark Navigator`, `Page Navigator`, `Apply all slicers`, `Clear all slicers`), `Shapes`, `Image`

### 1.3 Modeling
- **Relationships:** `Manage relationships`
- **Calculations:** `New measure`, `New column`, `New table`, **`New parameter > Fields`** (Field Parameters) / `Numeric range`
- **Security:** `Manage roles` (Row-Level Security — RLS), `View as`
- **Q&A / Linguistics:** `Language`, `Q&A setup`

### 1.4 View
- **Themes** (JSON themes for corporate branding and dark/light customization)
- **Page view:** `Fit to page` / `Fit to width` / `Actual size`
- **Mobile layout**
- **Show panes:** `Filters`, **`Bookmarks`**, **`Selection`**, **`Performance analyzer`**, `Sync slicers`

### 1.5 Optimize
*(Highly recommended for large models and DirectQuery connections)*

| Button | Function |
|---|---|
| **Pause visuals** | Suspends live queries while you edit multiple page elements to eliminate lag |
| **Refresh visuals** | Performs a one-shot refresh of paused visuals without resuming auto-queries |
| **Optimization presets** | Switches rapidly between `Interactivity` and `Query reduction` modes |
| **Apply all slicers** / **Clear all slicers** | Lets users batch multiple slicer changes before firing a single query |
| **Performance analyzer** | Measures DAX query duration and visual render latency, with `Copy query` export |

---

## 2. Power Query Editor (`Transform data`)

| Tool | Ribbon Path | Purpose |
|---|---|---|
| **Unpivot Columns / Unpivot Other Columns** | `Transform > Any Column` | Reshapes wide cross-tab sheets (`Jan, Feb, Mar`) into normalized `Attribute`/`Value` rows ready for Star Schema modeling |
| **Merge Queries** | `Home > Combine` | Equivalent to `SQL JOIN` (`Left` / `Right` / `Inner` / `Full` / `Anti`) — joins lookup columns via shared keys |
| **Append Queries** | `Home > Combine` | Equivalent to `SQL UNION` — stacks multiple tables or monthly files with identical columns vertically |
| **Split Column** | `Home/Transform > Split Column` | Splits text columns by delimiter, character count, or case transition |
| **Group By** | `Home/Transform > Group By` | Summarizes and aggregates rows (`Sum`, `Count`, `Min`, `Max`, `All Rows`) |
| **Data Types** | `Transform > Data Type` (or header icon) | Enforces explicit types (`Whole Number`, `Fixed Decimal`, `Date`, `Text`) to compress RAM usage and avoid calculation errors |

---

## 3. Model View & Star Schema

```mermaid
flowchart TB
  D1["DimDate (Date Key, Year, Quarter, Month)"] -->|"1 : *  (Single ->)"| F["FactSales (DateKey, ProductKey, CustomerKey, Qty, Revenue, Cost)"]
  D2["DimProduct (ProductKey, Category, Subcategory)"] -->|"1 : *  (Single ->)"| F
  D3["DimCustomer (CustomerKey, Region, Segment)"] -->|"1 : *  (Single ->)"| F
  M["_Measures (Empty table for DAX measures)"] -.->|"Organized KPIs"| F
```

- **Star Schema:** Microsoft recommends separating **Dimension tables** (descriptive attributes for filtering and grouping) from **Fact tables** (events and numeric measures).
- **Cardinality:** Standardize on **`One-to-many (1:*)`** from dimension (unique key) to fact (repeating keys). Avoid `Many-to-many (*:*)` unless strictly necessary.
- **Cross-filter direction:** Default to **`Single`** direction from dimension to fact; avoid `Both` to prevent ambiguity and query slowdowns.
- **Date Table:** Build a continuous, gap-free calendar table and flag it with **`Mark as date table`** so Time Intelligence functions work reliably.

---

## 4. Interactive UX Panes, Field Parameters & Visual Calculations

1. **Bookmarks + Selection + Buttons:**
   - Bookmarks snapshot page state (filters, sorting, and **visual visibility**).
   - When configuring bookmarks for a collapsible Slicer Drawer, uncheck **`Data`** so toggling the drawer never resets user filters, and enable **`Display`** and **`Selected visuals`**.
   - Wire buttons with **`Action > Type: Bookmark`** or use a **`Bookmark Navigator`**.
2. **Field Parameters:**
   - Path: **`Modeling > New parameter > Fields`**.
   - Generates a DAX table using `NAMEOF()` so users can switch **measures** (`Sales` / `Profit` / `Margin`) or **dimensions** (`Region` / `Product` / `Month`) inside one visual via a slicer.
   - Requires **explicit measures** rather than implicit column aggregations.
3. **Visual Calculations:**
   - Authored directly on a Matrix or Chart and computed strictly over **visible aggregated visual data**.
   - Ideal for running totals (`RUNNINGSUM`), moving averages (`MOVINGAVERAGE`), and variance comparisons without complicating model filter context.

---

## 5. Core DAX Functions Cookbook

| Function | Syntax & Pattern | Verified Microsoft Learn |
|---|---|---|
| **`CALCULATE`** | Modifies filter context and triggers context transition: `CALCULATE([Total Sales], DimProduct[Category] = "Bikes")` | https://learn.microsoft.com/en-us/dax/calculate-function-dax |
| **`SUMX`** | Row-by-row iterator sum: `SUMX(FactSales, FactSales[Quantity] * FactSales[UnitPrice])` | https://learn.microsoft.com/en-us/dax/sumx-function-dax |
| **`AVERAGEX`** | Row-by-row iterator average: `AVERAGEX(VALUES(DimDate[Month]), [Total Sales])` | https://learn.microsoft.com/en-us/dax/averagex-function-dax |
| **`SWITCH(TRUE())`** | Clean replacement for nested `IF`: `SWITCH(TRUE(), [Margin] >= 0.3, "High", [Margin] >= 0.15, "Med", "Low")` | https://learn.microsoft.com/en-us/dax/switch-function-dax |
| **`LOOKUPVALUE`** | Multi-condition lookup (when no relationship exists): `LOOKUPVALUE(T[Val], T[Key], [Key], "N/A")` — prefer `RELATED` when joined | https://learn.microsoft.com/en-us/dax/lookupvalue-function-dax |
| **`VAR / RETURN`** | Stores intermediate results evaluated once for readability and speed | https://learn.microsoft.com/en-us/dax/var-dax |
| **`SAMEPERIODLASTYEAR`** | Prior-year shift inside `CALCULATE` | https://learn.microsoft.com/en-us/dax/sameperiodlastyear-function-dax |
| **`TOTALYTD`** | Cumulative year-to-date metric: `TOTALYTD([Total Sales], DimDate[Date])` | https://learn.microsoft.com/en-us/dax/totalytd-function-dax |
| **`DATESINPERIOD`** | Rolling window (example: last 3 months): `DATESINPERIOD(DimDate[Date], MAX(DimDate[Date]), -3, MONTH)` | https://learn.microsoft.com/en-us/dax/datesinperiod-function-dax |

### Combined Example Using `VAR/RETURN`, `CALCULATE`, and `SAMEPERIODLASTYEAR`
```dax
Sales YoY % =
VAR CurrentSales = [Total Sales]
VAR PriorYearSales =
    CALCULATE(
        [Total Sales],
        SAMEPERIODLASTYEAR('DimDate'[Date])
    )
RETURN
    DIVIDE(CurrentSales - PriorYearSales, PriorYearSales, BLANK())
```

---

## 6. AI Visuals

- **Key Influencers:**
  - Automatically detects drivers raising or lowering a target metric (such as churn or revenue growth) and ranks **`Top Segments`**.
  - https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-influencers
- **Decomposition Tree:**
  - Interactive root-cause analysis visual breaking a metric down across dimensions in any order, with AI **`High value / Low value`** split recommendations.
  - https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-decomposition-tree

---

## 7. Professional Project Workflows (PBIP & TMDL)

- **Power BI Projects (`.pbip`):** Saves model and report definitions as human-readable text files ready for **`Git`** version control, pull requests, and AI agent collaboration.
- **TMDL View:** Structured **Tabular Model Definition Language** text editor for bulk-creating and refactoring measures, tables, and relationships efficiently.

---

## 8. Verified Official References (HTTP 200)

- Star Schema Guidance (EN): https://learn.microsoft.com/en-us/power-bi/guidance/star-schema
- Star Schema Guidance (Arabic Edition): https://learn.microsoft.com/ar-sa/power-bi/guidance/star-schema
- Date Tables Guidance: https://learn.microsoft.com/en-us/power-bi/guidance/model-date-tables
- Set & Use Date Tables in Desktop: https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-date-tables
- Model View in Power BI Desktop: https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-modeling-view
- Relationship View: https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-relationship-view
- Create and Manage Relationships: https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-create-and-manage-relationships
- Tutorial: Create Measures: https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-measures
- DAX Function Reference: https://learn.microsoft.com/en-us/dax/dax-function-reference
- Use Variables to Improve DAX Formulas: https://learn.microsoft.com/en-us/power-bi/guidance/dax-variables
- Field Parameters: https://learn.microsoft.com/en-us/power-bi/create-reports/power-bi-field-parameters
- Visual Calculations Overview: https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-visual-calculations-overview
- Bookmarks in Power BI: https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-bookmarks
- Buttons in Power BI: https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-buttons
- Slicers in Power BI: https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-slicers
- Optimize Ribbon: https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-optimize-ribbon
- Performance Analyzer: https://learn.microsoft.com/en-us/power-bi/create-reports/performance-analyzer
- Grouping and Binning: https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-grouping-and-binning
- Power Query UI: https://learn.microsoft.com/en-us/power-query/power-query-ui
- Unpivot Columns: https://learn.microsoft.com/en-us/power-query/unpivot-column
- Merge Queries Overview: https://learn.microsoft.com/en-us/power-query/merge-queries-overview
- Append Queries: https://learn.microsoft.com/en-us/power-query/append-queries
- Split Columns by Delimiter: https://learn.microsoft.com/en-us/power-query/split-columns-delimiter
- Group By: https://learn.microsoft.com/en-us/power-query/group-by
- TMDL View: https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-tmdl-view
- Power BI Projects (PBIP): https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-overview
