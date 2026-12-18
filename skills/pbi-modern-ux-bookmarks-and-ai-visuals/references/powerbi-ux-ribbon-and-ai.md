# Power BI UX/UI, EN+AR Ribbon, Bookmarks, AI Visuals & Performance Guide

Comprehensive bilingual reference aligned with verified Microsoft Learn docs (`learn.microsoft.com`, HTTP 200).

---

## 1. Main Power BI Desktop Ribbon Tabs (EN + AR)

### 1.1 `Home` | `الشريط الرئيسي`
| Button (EN) | الزر (AR) | Function |
| :--- | :--- | :--- |
| **Get data** | الحصول على البيانات | Connect to Excel, CSV, Folder, SQL Server, Web, cloud sources |
| **Transform data** | تحويل البيانات | Opens Power Query Editor |
| **Refresh** | تحديث | Reloads data & replays ETL |
| **New visual / Text box** | عنصر مرئي جديد / مربع نص | Adds charts, KPIs, or AppSource visuals |
| **New measure / Quick measure** | مقياس جديد / مقياس سريع | Creates DAX measures (target `_Measures`) |
| **Publish** | نشر | Uploads report & semantic model to Power BI Service |

### 1.2 `Insert` | `إدراج`
- **New page (`صفحة جديدة`)** (Blank / Duplicate)
- **AI Visuals:** **Key influencers (`العوامل المؤثرة الرئيسية`)**, **Decomposition tree (`شجرة التحليل`)**, Q&A (`الأسئلة والأجوبة`), Narrative (`السرد الذكي`)
- **Elements:** Text box (`مربع نص`), **Buttons (`أزرار` — Back, Blank, Bookmark Navigator, Page Navigator, Apply all slicers, Clear all slicers)**, Shapes (`أشكال`), Image (`صورة`)

### 1.3 `Modeling` | `النمذجة`
- `Manage relationships` (`إدارة العلاقات`) · `New measure` / `New column` / `New table` · **`New parameter > Fields` (`معلمات الحقول`)** / Numeric range · `Manage roles` / `View as` (RLS)

### 1.4 `View` | `عرض`
- `Themes` (`النسق`) · `Page view` (`Fit to page` / `Fit to width` / `Actual size`) · `Mobile layout` (`تخطيط الهاتف المحمول`) · **Show panes:** `Filters` (`عوامل التصفية`), **`Bookmarks` (`الإشارات المرجعية`)**, **`Selection` (`التحديد`)**, **`Performance analyzer` (`محلل الأداء`)**, `Sync slicers` (`مزامنة مقسمات طرق العرض`)

### 1.5 `Optimize` | `تحسين` *(Crucial for Large Models & DirectQuery)*
| Button (EN) | الزر (AR) | Expected Result |
| :--- | :--- | :--- |
| **Pause visuals** | إيقاف العناصر المرئية مؤقتاً | Halts query sends while rearranging multiple visuals |
| **Refresh visuals** | تحديث العناصر المرئية | Runs one refresh without unpausing |
| **Optimization presets** | إعدادات التحسين المسبقة | Toggles `Interactivity` vs. `Query reduction` |
| **Apply all slicers / Clear all slicers** | تطبيق / مسح كافة مقسمات طرق العرض | Batch-execute or reset multiple slicers in one query |
| **Performance analyzer** | محلل الأداء | Measures DAX & visual render timings (ms) |

---

## 2. Custom Backgrounds: PowerPoint (`1280×720`) & Figma (`SVG`)

Combining layout cards into **one flat background image** eliminates dozens of native shape objects and speeds up page rendering:

- **PowerPoint PNG:** Set slide to `1280 × 720 px` → screenshot Power BI at **`Actual size`** → draw rounded cards (`corner radius: 17`), subtle shadows, header bar around visuals → hide screenshot in Selection Pane → export PNG → load in `Canvas background` (**`Image fit: Fit`**, `Transparency: 0%`).
- **Figma SVG:** Get stakeholder sign-off on grouped Figma frames → export **`SVG`** → set as `Canvas background`. Note: Power BI fonts use **points (`pt`)**, not Figma **pixels (`px`)**. **NEVER** bake text/titles into the SVG (breaks screen-reader accessibility).

---

## 3. Liquid Glass Menu, `Card (new)` KPIs & Visual Polish

### Liquid Glass Navigation Icons
- Customize palette first via **`View > Themes > Customize current theme`** (`Positive` / `Negative` / `Neutral`).
- Size SVG icons uniformly at **`38 × 38 px`** (`#0D0D0D` base / white at **`40%` transparency** glass overlay).
- Style Button states: **`Default` / `Hover` / `Press` / `Selected`**. Nudge visual borders with **Arrow keys** for pixel alignment.

### `Card (new)` All-in-One KPI Recipe
1. Main measure → **Callout value** (`20–40 pt` Semibold; **`Show blank as: 0`**).
2. `vs LM` & `vs LY` → **Reference labels** (`Arrangement: Row`, `Style: Tabular`, inner background OFF, light gray `Divider`).
3. Bind `[Variance Color]` `SWITCH(TRUE())` hex measure via **`fx`**.
4. `Padding: 5 px` all sides, top **`Accent bar`**, subtle **`Shadow`**, turn OFF `Header icons` & `Visual border`.

### Decluttering, Matrix & Visual Variety
- Rename `"Sum of Revenue"` → `"Revenue"`; **`Data labels: ON`**, redundant **`X/Y value axis: OFF`**; 5 stepped shades of 1 brand color (`~25%` darker steps).
- **Small Multiples:** Split a single chart across categories into compact synchronized mini-charts.
- **TreeMap:** Clean hierarchical part-to-whole snapshot paired with a detailed Matrix.
- **Matrix Conditional Formatting:** Right-click value → **`Data bars`** (Positive Green / Negative Red; check **`Show bar only`** if text overlaps) + **`Icons`** (up/down triangles). *Stubborn gridlines fix:* toggle one border ON then OFF; set padding **`5`**.
- **Visual Interactions (`Format > Edit interactions`):** Explicitly pick `Filter`, `Highlight`, or `None` between visuals so KPI cards don't distort awkwardly.

---

## 4. Pop-Out Slicer Panel & Visual Switcher (`Bookmarks` + `Selection`)

1. Open **`View > Selection`** and **`View > Bookmarks`**.
2. Build slicers inside a white rounded panel over a full-screen **`75%` transparent dark backdrop**, plus an **`X`** close button.
3. **Group** all elements (`Right-click > Group`) → rename **`Slicer Panel`**.
4. **`Slicer Panel Open` Bookmark:** Visible + selected in Selection Pane → `Bookmarks > Add` → click **`...`**:
   - **UNCHECK `Data`** *(critical so filters are never wiped!)*
   - **UNCHECK `Current Page`** *(prevents forced page jumps)*
   - **CHECK `Display`**
   - Choose **`Selected visuals`** → click **`Update`**.
5. **`Slicer Panel Closed` Bookmark:** Hide `Slicer Panel` (keep selected) → `Add` → repeat exact same **`...`** settings → **`Update`**.
6. Wire Buttons: Filter icon → `Action > Type: Bookmark > Slicer Panel Open`; `X` button → `Slicer Panel Closed`.
7. Test in Desktop with **`Ctrl + Click`**. *(Caveat: `Selected visuals` ignores page-level Filter Pane filters — keep user filters inside the canvas panel.)*

---

## 5. AI Visuals: Key Influencers & Decomposition Tree

| Visual | `Analyze` Field | `Explain by` Fields | Key Tips & Hard Limits |
| :--- | :--- | :--- | :--- |
| **Key Influencers** (`العوامل المؤثرة الرئيسية`) | **Categorical column** (e.g., `Rating: High/Low`, `Churn: Yes/No`) | Related dimension columns (`Country`, `Role`, `Tenure`) | Enable **`Only show values that are influencers`**; inspect **`Top segments`**. Low-count segments are hidden automatically (statistical weight filter). |
| **Decomposition Tree** (`شجرة التحليل`) | **Measure** (e.g., `[Net Sales]`, `[Profit]`) | Dimensions (`Category`, `Subcategory`, `Region`, `City`) | Click **`+`** for manual split or AI **`High value / Low value`**. Add 1 `Explain by` column to a Details page's **Drill-through** well. **Limits:** max `50` levels, `5,000` points. **AI splits unsupported** on Report Server, Azure AS, or Publish to Web. |

*(AI-assisted DAX tip: when pairing an AI assistant side-by-side to draft measures, always verify every column name, Filter Context, and Time Intelligence formula before publishing.)*

---

## 6. Performance Auditing Checklist

1. **`Optimize > Performance analyzer`** → `Start recording` → `Refresh visuals` → flag visuals **`> 1–2 s`** → `Copy query`.
2. **DAX Studio:** Paste query → enable **`Server Timings`** → **`Clear Cache and Run`** (Formula Engine vs. Storage Engine).
3. **VertiPaq Analyzer** *(inside DAX Studio)*: Sort by **Cardinality** & **Size** → trim high-cardinality Fact columns & leftover `Auto date/time` bloat.
4. **Tabular Editor BPA:** Launch `External Tools > Tabular Editor` → press **`F10`** (`Tools > Best Practice Analyzer`) to detect & auto-fix model issues.

---

## 7. Official Microsoft Learn Links (Verified HTTP 200)

- Optimize Ribbon: https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-optimize-ribbon
- Bookmarks: https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-bookmarks
- Buttons: https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-buttons
- Slicers: https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-slicers
- Performance Analyzer: https://learn.microsoft.com/en-us/power-bi/create-reports/performance-analyzer
- Grouping and Binning: https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-grouping-and-binning
- Key Influencers Visual: https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-influencers
- Decomposition Tree Visual: https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-decomposition-tree
