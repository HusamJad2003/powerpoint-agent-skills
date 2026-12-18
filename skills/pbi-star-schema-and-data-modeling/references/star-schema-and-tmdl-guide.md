# Star Schema, Date Tables, PBIP & TMDL Guide (EN + AR)

Complete reference for designing scalable Microsoft Power BI semantic models with clean relationships, gap-free Date tables, and code-first **TMDL / PBIP** management.

---

## 1. Star Schema Blueprint (`مخطط النجمة`)

```mermaid
erDiagram
    DIM_DATE ||--o{ FACT_SALES : "1:* Single (OrderDateKey)"
    DIM_DATE ||--o{ FACT_SALES : "Inactive (ShipDateKey)"
    DIM_PRODUCT ||--o{ FACT_SALES : "1:* Single (ProductKey)"
    DIM_CUSTOMER ||--o{ FACT_SALES : "1:* Single (CustomerKey)"
    DIM_STORE ||--o{ FACT_SALES : "1:* Single (StoreKey)"

    DIM_DATE {
        date Date PK
        int Year
        string Quarter
        int MonthNumber
        string MonthName
    }
    DIM_PRODUCT {
        int ProductKey PK
        string ProductName
        string Category
        string Subcategory
    }
    DIM_CUSTOMER {
        int CustomerKey PK
        string CustomerName
        string Segment
    }
    DIM_STORE {
        int StoreKey PK
        string StoreName
        string Region
    }
    FACT_SALES {
        int OrderID
        date OrderDateKey FK
        date ShipDateKey FK
        int ProductKey FK
        int CustomerKey FK
        int StoreKey FK
        int Quantity
        decimal UnitPrice
        decimal Discount
    }
```

### Fact vs. Dimension Quick Rules
| Table Type | Contains | Row Width | Naming Convention |
| :--- | :--- | :--- | :--- |
| **Fact Table (`جدول حقائق`)** | Transactions/events, foreign keys (`FK`), dates, numeric metrics | Narrow & tall (many rows, few columns) | `FactSales`, `Fact_Orders` |
| **Dimension Table (`جدول أبعاد`)** | Unique primary key (`PK`), descriptive text for slicers/axes/grouping | Wider & shorter (unique rows) | `DimProduct`, `Dim_Customer`, `DimDate` |
| **Junk Dimension** | Low-cardinality unrelated flags (`Promo`, `Channel`, `Status`) combined into 1 table | Small | `DimFlags`, `Dim_OrderJunk` |

---

## 2. Relationship Rules (Model View | عرض النموذج)

- **Cardinality (`العلاقة العددية`):** Golden standard is **`One-to-many (1:*)`** from Dimension (`1`, unique) to Fact (`*`, repeated).
- **Cross-filter direction (`اتجاه التصفية المتقاطعة`):** Always **`Single` (أحادي الاتجاه)** flowing `Dimension → Fact`.
- **Merge `1:1` Dimensions:** If two dimension tables share a strict `1:1` link (e.g., `Customer` + `CustomerAddress`), merge them in Power Query instead of keeping a snowflake hop.
- **Role-Playing Dimensions:** Keep 1 relationship active (`OrderDateKey`), leave secondary dates inactive (`ShipDateKey`), and invoke them inside measures:
  ```dax
  Shipped Sales =
  CALCULATE(
      [Net Sales],
      USERELATIONSHIP( FactSales[ShipDateKey], DimDate[Date] )
  )
  ```
- **Multi-Fact Models (Galaxy Schema):** Share conformed Dimensions (`DimDate`, `DimProduct`) across `FactSales` and `FactBudget` — **never** link Fact tables directly. Use **Model View Layout Tabs** (`Add related tables`) to isolate each star visually.

---

## 3. Dynamic Gap-Free DAX Date Table

Create via **`Modeling > New Table`** (`النمذجة > جدول جديد`), covering **complete calendar years** with zero missing dates:

```dax
DimDate =
VAR MinDate = DATE( YEAR( MIN( FactSales[OrderDateKey] ) ), 1, 1 )
VAR MaxDate = DATE( YEAR( MAX( FactSales[OrderDateKey] ) ), 12, 31 )
RETURN
    CALENDAR( MinDate, MaxDate )
```

Add standard reporting columns:
```dax
Year = YEAR( 'DimDate'[Date] )
Quarter = "Q" & QUARTER( 'DimDate'[Date] )
Month Number = MONTH( 'DimDate'[Date] )
Month Name = FORMAT( 'DimDate'[Date], "mmmm" )
YearMonth = FORMAT( 'DimDate'[Date], "yyyy-MM" )
Day of Week = FORMAT( 'DimDate'[Date], "ddd" )
```

Mandatory finishing steps:
1. Select **`Month Name`** → **`Column tools > Sort by column > Month Number`** (prevents alphabetical `April, August, December...`).
2. Select **`DimDate`** → **`Table tools > Mark as date table`** → choose **`'DimDate'[Date]`**.
3. Always drag `'DimDate'` columns (never Fact date columns!) into slicers, axes, and Time Intelligence DAX.

---

## 4. Model Hygiene Checklist

| Setting | Path | Target Value | Why |
| :--- | :--- | :--- | :--- |
| **Auto date/time** | `Options > Current File > Data Load` | **Unchecked** | Stops hidden `LocalDateTable` bloat (~29% RAM savings) |
| **Autodetect relationships** | `Options > Current File > Data Load` | **Unchecked** | Prevents accidental wrong links during refreshes |
| **ID Summarization** | Select ID column → `Column tools > Summarization` | **`Don't summarize`** | Prevents Power BI summing `CustomerID` or `Year` |
| **Technical Keys** | Right-click FK/PK in Model View | **Hide in report view** | Keeps report builders from filtering on raw surrogate keys |
| **`_Measures` Container** | `Modeling > New Table` → `_Measures = { 1 }` | Hide `Value` column | Pins calculator-icon measures group to top of Data pane |

---

## 5. Power BI Projects (`.pbip`) & TMDL View Workflow

- **Power BI Projects (`.pbip`):** Saves report visuals and semantic model definitions as structured, human-readable text files — enables **Git version control**, pull-request code reviews, diffs, and AI agent workflows.
- **TMDL View (`عرض TMDL` — Tabular Model Definition Language):** Open from the left rail in Power BI Desktop:
  1. **Safe Backups:** Script out a table or model before big edits; roll back cleanly with `Apply` + `Refresh`.
  2. **Bulk Refactors:** Find-and-replace table prefixes (`dim_` → `Dim_`), display folders, or format strings across dozens of measures instantly.
  3. **Cross-File Table Reuse:** Copy-paste your complete `DimDate` table via TMDL instead of DAX — **TMDL preserves `Sort by column`, descriptions, format strings, and hidden flags**.
  4. **Hidden Metadata:** Configure **Perspectives** and properties not exposed in standard Desktop UI.

---

## 6. Official Microsoft Learn Links (Verified HTTP 200)

- Star Schema Guidance (EN): https://learn.microsoft.com/en-us/power-bi/guidance/star-schema
- Star Schema Guidance (AR): https://learn.microsoft.com/ar-sa/power-bi/guidance/star-schema
- Date Tables Guidance: https://learn.microsoft.com/en-us/power-bi/guidance/model-date-tables
- Set & Use Date Tables in Desktop: https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-date-tables
- Model View in Power BI Desktop: https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-modeling-view
- Create and Manage Relationships: https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-create-and-manage-relationships
- Relationship View: https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-relationship-view
- TMDL View: https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-tmdl-view
- Power BI Projects (PBIP): https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-overview
