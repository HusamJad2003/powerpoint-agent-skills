# Power Query ETL, Transformations & Connectivity Reference (EN + AR)

Detailed bilingual reference for **Power Query Editor** in Microsoft Power BI Desktop (`Home > Transform data` | `الشريط الرئيسي > تحويل البيانات`) and Excel (`Alt + F12`).

---

## 1. Connectivity & Storage Modes

| Storage Mode | Engine Behavior | Performance & Limits | Recommended Scenario |
| :--- | :--- | :--- | :--- |
| **Import** *(Default)* | Copies & compresses tables into local VertiPaq engine | Fastest; 100% DAX & Power Query; `1 GB` Pro / `10 GB+` Premium; requires scheduled refresh (Gateway for on-prem) | Standard analytical dashboards (up to hundreds of millions of rows in Premium) |
| **DirectQuery** | Stores schema metadata only; issues live SQL/queries on every visual click | Slower visual rendering; Table View disabled; some DAX/Time Intelligence limitations | Real-time telemetry or datasets beyond Import memory capacity |
| **Composite Model** | Combines Import summary tables with DirectQuery/Live Connect semantic models | Import summary serves ~90% of queries fast; detail queries hit source on demand | Extending an enterprise semantic model with local CSV/Excel reference tables |

---

## 2. Core Power Query Ribbon Actions (EN + AR)

| Transformation (EN) | الأداة (AR) | Exact Ribbon Path | What It Does & Expected Output |
| :--- | :--- | :--- | :--- |
| **Use First Row as Headers** | استخدام الصف الأول كرؤوس | `Home > Transform` | Promotes row 1 into typed column names |
| **Remove Other Columns** | إزالة الأعمدة الأخرى | `Right-click selected columns` | Drops unselected columns in one step (preserves only keepers) |
| **Remove Blank Rows / Duplicates** | إزالة الصفوف الفارغة / التكرارات | `Home > Reduce Rows > Remove Rows` | Cleans empty separator rows and repeated keys |
| **Data Type** | نوع البيانات | `Transform > Data Type` / header icon | Enforces `Whole Number`, `Fixed Decimal`, `Date`, `Date/Time`, `Text`, `True/False` |
| **Clean** | تنظيف | `Transform > Format > Clean` | Strips hidden/non-printable characters & line breaks |
| **Trim** | اقتطاع | `Transform > Format > Trim` | Removes leading and trailing whitespace causing failed joins |
| **Unpivot Columns / Unpivot Other Columns** | إلغاء تبديل الأعمدة / الأخرى | `Transform > Any Column` | Converts wide cross-tab columns (`Jan`, `Feb`, `Mar`) into normalized `(Attribute, Value)` rows |
| **Split Column** | تقسيم العمود | `Home/Transform > Split Column > By Delimiter` | Breaks combined strings (e.g., `Jan Sales` or `Year-Code`) by delimiter, length, or case |
| **Group By** | تجميع حسب | `Home/Transform > Group By` | Aggregates rows upstream (`Sum`, `Count`, `Min`, `Max`, `All Rows`) before loading |
| **Conditional Column** | عمود شرطي | `Add Column > General` | Creates rule-based `IF / ELSE IF / ELSE` columns without writing M code |
| **Custom Column** | عمود مخصص | `Add Column > General` | Evaluates custom M expressions (e.g., `[Quantity] * [Price] * (1 - [Discount])`) |
| **Merge Queries (as New)** | دمج الاستعلامات (كجديد) | `Home > Combine > Merge Queries` | `SQL JOIN` (`Left Outer`, `Right`, `Inner`, `Full`, `Left/Right Anti`) joining columns horizontally |
| **Append Queries (as New)** | إلحاق الاستعلامات (كجديد) | `Home > Combine > Append Queries` | `SQL UNION` stacking tables with matching column names vertically |
| **Close & Apply** | إغلاق وتطبيق | `Home > Close` | Executes steps, loads enabled tables to VertiPaq, and exits editor |

---

## 3. Folder Combine Recipe (Automated Monthly CSV/Excel Ingestion)

1. `Home > Get data > More... > Folder` (`الحصول على البيانات > مجلد`) → select target folder → click **`Transform Data`**.
2. Filter **`Extension`** column to keep only `.csv` (or `.xlsx`), excluding `.txt` or lock files (`~$`).
3. Extract metadata from filenames **before** combining (e.g., `Split Column > By Delimiter` on `.` or `-` to capture `Year`/`Region`).
4. Click the **Combine Files** (double downward arrows) icon on the `Content` column.
5. Remove unused columns, clean headers, run `Clean` + `Trim`, and confirm data types.
6. Verify **Query Dependencies**: right-click helper/sample queries generated automatically and ensure **`Enable Load`** stays **unchecked**.
7. *Next month:* drop the new file (matching headers!) into the folder and click **`Refresh`**.

---

## 4. `Transform` vs. `Add Column` & `Reference` vs. `Duplicate`

| Pair | Difference | Best Practice |
| :--- | :--- | :--- |
| **`Transform` tab** vs. **`Add Column` tab** | `Transform` edits the selected column *in place*; `Add Column` creates a *new* column | Use `Transform` to clean text/types so you don't duplicate columns unnecessarily |
| **`Reference`** vs. **`Duplicate`** | `Reference` creates a 1-step pointer (`Source = BaseQuery`); `Duplicate` copies every transformation step | Prefer **`Reference`** when branching staging into Fact & Dimension tables so edits to cleaning steps cascade automatically |

---

## 5. Productivity, M-Code & Troubleshooting

- **Inspect M-Code:** Enable **`View > Formula Bar`** and open **`Home > Advanced Editor`** (`let ... in` structure).
- **Discover All M Functions:** Create a **Blank Query**, type **`= #shared`** in the formula bar, and press `Enter` to browse all ~900 built-in M functions.
- **Rename Steps Clearly:** Press **`F2`** on each step inside `Applied Steps` (no cryptic `Changed Type1`, `Removed Columns3`).
- **Fix Moved Local/Network Files:** Click **`Applied Steps > Source > gear icon > Browse`** to repoint the path without rebuilding steps.
- **Excel Large-Data Tip (`>1M` rows):** When using Power Query in Excel, choose **`Close & Load To... > Only Create Connection`** + check **`Add this data to the Data Model`** (Power Pivot) instead of dumping rows onto a worksheet (`1,048,576` row limit).
- **Column Profiling:** Toggle `View > Column quality / Column distribution / Column profile` (switch bottom status bar from *"top 1000 rows"* to *"entire data set"* for full profiling).

---

## 6. Official Microsoft Learn Links (Verified HTTP 200)

- Power Query UI: https://learn.microsoft.com/en-us/power-query/power-query-ui
- Unpivot Columns: https://learn.microsoft.com/en-us/power-query/unpivot-column
- Merge Queries Overview: https://learn.microsoft.com/en-us/power-query/merge-queries-overview
- Append Queries: https://learn.microsoft.com/en-us/power-query/append-queries
- Split Columns by Delimiter: https://learn.microsoft.com/en-us/power-query/split-columns-delimiter
- Group By: https://learn.microsoft.com/en-us/power-query/group-by
