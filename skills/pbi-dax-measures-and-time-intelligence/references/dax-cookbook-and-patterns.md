# Complete DAX Cookbook, Time Intelligence & Dynamic Parameters

Copy-paste-ready DAX patterns verified against official Microsoft Learn documentation (`learn.microsoft.com`, HTTP 200).

---

## 1. Base Aggregations & Safe Division

```dax
Total Units = SUM( FactSales[Quantity] )

Total Orders = DISTINCTCOUNT( FactSales[OrderID] )

Average Price = AVERAGE( DimProduct[UnitPrice] )

Avg Ticket = DIVIDE( [Net Sales], [Total Orders], 0 )   -- Avoid raw '/'
```

*(Quick inspection trick: use **`Quick measure` / `مقياس سريع`** as a learning aid, then read the generated DAX in the formula bar to understand `KEEPFILTERS`, `AVERAGEX`, and `CALCULATE`.)*

---

## 2. Iterators: `SUMX` & `AVERAGEX` (Row-by-Row Math in Memory)

Bypass physical calculated columns by multiplying and aggregating in memory:

```dax
-- Correct: multiplies each transaction row, then sums
Net Sales =
SUMX(
    FactSales,
    FactSales[Quantity]
        * RELATED( DimProduct[UnitPrice] )
        * ( 1 - FactSales[Discount] )
)

-- Average monthly sales without materializing a summary table
Avg Monthly Sales =
AVERAGEX(
    VALUES( DimDate[Month Name] ),
    [Net Sales]
)

-- Average order value (granular per distinct order)
Avg Order Value =
AVERAGEX(
    VALUES( FactSales[OrderID] ),
    [Net Sales]
)
```

> **Common Mistake:** Writing `SUM( FactSales[Qty] ) * SUM( FactSales[Price] )` multiplies column *grand totals* instead of each row — always use **`SUMX`**.

---

## 3. Filter Context Modification: `CALCULATE`, `ALL`, `USERELATIONSHIP`

```dax
-- Override or apply explicit filter
North Bikes Sales =
CALCULATE(
    [Net Sales],
    DimStore[Region] = "North",
    DimProduct[Category] = "Bikes"
)

-- Denominator ignoring region filter for % of Total
All Regions Sales =
CALCULATE( [Net Sales], ALL( DimStore[Region] ) )

% of Total Sales =
DIVIDE( [Net Sales], [All Regions Sales] )

-- Activate an inactive role-playing relationship (Ship Date instead of Order Date)
Shipped Sales =
CALCULATE(
    [Net Sales],
    USERELATIONSHIP( FactSales[ShipDateKey], DimDate[Date] )
)
```

---

## 4. Branching & Dynamic Colors: `IF` & `SWITCH(TRUE(), ...)`

Replace fragile nested `IF` chains with flat, readable `SWITCH(TRUE(), ...)`:

```dax
-- Dynamic KPI tiering: order '<' smallest -> largest (stops at FIRST TRUE match!)
Sales Tier =
SWITCH(
    TRUE(),
    [Net Sales] < 2000000, "Poor",
    [Net Sales] < 5000000, "Average",
    [Net Sales] < 8000000, "Excellent",
    "Amazing"
)

-- Descending '>' example (largest -> smallest)
Margin Band =
SWITCH(
    TRUE(),
    [Margin %] >= 0.30, "High",
    [Margin %] >= 0.15, "Medium",
    "Low"
)

-- Conditional color hex measure for KPI Reference Labels / Data Bars (fx)
Variance Color =
SWITCH(
    TRUE(),
    [MoM %] > 0, "#10B981",   -- Green
    [MoM %] < 0, "#EF4444",   -- Red
    "#94A3B8"                 -- Neutral Gray
)
```

*(Press **`Shift + Enter`** to keep each branch on its own line in the formula bar; **`Ctrl + /`** toggles comments.)*

---

## 5. `LOOKUPVALUE` (Multi-Key Lookup Without an Active Relationship)

Prefer **`RELATED()`** when a clean `1:*` Star Schema relationship exists. Use **`LOOKUPVALUE()`** only when you need a static lookup column across unrelated keys or multiple match conditions:

```dax
Item Name =
LOOKUPVALUE(
    DimProduct[ProductName],
    DimProduct[ProductKey], FactSales[ProductKey],
    "N/A"
)
```

*(Verify that search column and result/lookup columns share identical data types — Text vs. Integer mismatches throw errors or return blanks.)*

---

## 6. Variables (`VAR / RETURN`) — Faster, Cleaner, Debuggable

Variables evaluate **once** in the current filter context and prevent redundant storage-engine calls:

```dax
Sales YoY % =
VAR CurrentSales = [Net Sales]
VAR PriorYearSales =
    CALCULATE(
        [Net Sales],
        SAMEPERIODLASTYEAR( 'DimDate'[Date] )
    )
VAR VarianceAmt = CurrentSales - PriorYearSales
RETURN
    DIVIDE( VarianceAmt, PriorYearSales, BLANK() )
```

*(Debug trick: temporarily return `PriorYearSales` or `VarianceAmt` after `RETURN` to inspect intermediate steps.)*

---

## 7. Time Intelligence Suite (`MTD`, `QTD`, `YTD`, `YoY`, `MoM`, `Rolling`)

Requires all **6 Rules**: dedicated Date table, continuous/gap-free full years, linked to Fact date key, **`Mark as date table`**, visuals/slicers use `'DimDate'[Date]`, and `Auto date/time` disabled.

```dax
Sales MTD = TOTALMTD( [Net Sales], 'DimDate'[Date] )
Sales QTD = CALCULATE( [Net Sales], DATESQTD( 'DimDate'[Date] ) )
Sales YTD = TOTALYTD( [Net Sales], 'DimDate'[Date] )

Sales PY =
CALCULATE( [Net Sales], SAMEPERIODLASTYEAR( 'DimDate'[Date] ) )

LY MTD Sales =
CALCULATE( [Sales MTD], SAMEPERIODLASTYEAR( 'DimDate'[Date] ) )

MoM Growth % =
VAR CurrentMonth = [Net Sales]
VAR PriorMonth = CALCULATE( [Net Sales], DATEADD( 'DimDate'[Date], -1, MONTH ) )
RETURN
    DIVIDE( CurrentMonth - PriorMonth, PriorMonth )

Rolling 3M Sales =
CALCULATE(
    [Net Sales],
    DATESINPERIOD( 'DimDate'[Date], MAX( 'DimDate'[Date] ), -3, MONTH )
)
```

### Calculation Groups (Prevent Measure Sprawl)
In Power BI Desktop **Model View**, add a **Calculation Group** with items (`Current`, `MTD`, `QTD`, `YTD`, `PY`) calling **`SELECTEDMEASURE()`** — 1 group multiplies across 10+ base KPIs without creating 50 separate measures.

---

## 8. Field Parameters (`معلمات الحقول` — Dynamic Metric/Axis Switcher)

1. Navigate to **`Modeling > New parameter > Fields` (`النمذجة > معلمة جديدة > الحقول`)**.
2. Power BI auto-generates a DAX table using **`NAMEOF()`**:
   ```dax
   Select Metric = {
       ("Net Sales", NAMEOF('_Measures'[Net Sales]), 0),
       ("Total Units", NAMEOF('_Measures'[Total Units]), 1),
       ("Total Orders", NAMEOF('_Measures'[Total Orders]), 2)
   }
   ```
3. Style the auto-created slicer as **`Tile`** + **`Single Select`**.
4. Drag `Select Metric` onto your chart's **Values / Y-axis** well.
   - *Rule:* Include **Explicit Measures only** (never raw unaggregated columns).

---

## 9. Visual Calculations (`الحسابات المرئية` — Zero Model Bloat)

Select any Matrix/Chart → click **`New calculation`** (or visual header option) to compute directly over aggregated visible cells:

```dax
Running Sales = RUNNINGSUM( [Net Sales] )
MoM Delta = [Net Sales] - PREVIOUS( [Net Sales] )
Moving Avg 3 = MOVINGAVERAGE( [Net Sales], 3 )
Pct of Rows = DIVIDE( [Net Sales], COLLAPSEALL( [Net Sales], ROWS ) )
```

---

## 10. Official Microsoft Learn Links (Verified HTTP 200)

- Tutorial — Create Measures: https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-measures
- DAX Function Reference: https://learn.microsoft.com/en-us/dax/dax-function-reference
- `CALCULATE`: https://learn.microsoft.com/en-us/dax/calculate-function-dax
- `SUMX`: https://learn.microsoft.com/en-us/dax/sumx-function-dax
- `AVERAGEX`: https://learn.microsoft.com/en-us/dax/averagex-function-dax
- `SWITCH`: https://learn.microsoft.com/en-us/dax/switch-function-dax
- `LOOKUPVALUE`: https://learn.microsoft.com/en-us/dax/lookupvalue-function-dax
- `VAR`: https://learn.microsoft.com/en-us/dax/var-dax
- `SAMEPERIODLASTYEAR`: https://learn.microsoft.com/en-us/dax/sameperiodlastyear-function-dax
- `TOTALYTD`: https://learn.microsoft.com/en-us/dax/totalytd-function-dax
- `DATESINPERIOD`: https://learn.microsoft.com/en-us/dax/datesinperiod-function-dax
- Variables Guidance: https://learn.microsoft.com/en-us/power-bi/guidance/dax-variables
- Field Parameters: https://learn.microsoft.com/en-us/power-bi/create-reports/power-bi-field-parameters
- Visual Calculations Overview: https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-visual-calculations-overview
