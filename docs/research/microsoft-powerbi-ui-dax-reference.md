# مرجع واجهة Microsoft Power BI Desktop ولغة DAX (عربي + إنجليزي)
# Microsoft Power BI Desktop UI, Power Query, Star Schema & DAX Reference (EN + AR)

> **نوع المستند / Document Type:** مرجع تقني موثّق (عربي + إنجليزي) | Verified Official Microsoft Learn Reference  
> **تاريخ التحقق / Verified:** تم فحص جميع روابط `learn.microsoft.com` المذكورة بالأسفل (HTTP 200).  
> **النطاق / Scope:** علامات التبويب الخمس الرئيسية، محرر Power Query، عرض النموذج ومخطط النجمة، الإشارات المرجعية والأزرار، معلمات الحقول، الحسابات المرئية، دوال DAX الأساسية، المرئيات بالذكاء الاصطناعي، ومشاريع PBIP/TMDL.

---

## 1. علامات تبويب الشريط في Power BI Desktop / Main Ribbon Tabs

### 1.1 Home | الشريط الرئيسي
| الزر (EN) | الزر (AR) | الوظيفة / Function |
|---|---|---|
| Get data / Excel workbook / SQL Server | الحصول على البيانات | الاتصال بمصادر البيانات السحابية والمحلية |
| **Transform data** | **تحويل البيانات** | فتح **محرر Power Query (`Power Query Editor`)** لتنظيف البيانات |
| Refresh | تحديث | إعادة جلب البيانات من المصادر وتحديث النموذج |
| New visual / Text box / More visuals | عنصر مرئي جديد / مربع نص | إضافة مرئيات أو نصوص أو استيراد مرئيات من AppSource |
| **New measure / Quick measure** | **مقياس جديد / مقياس سريع** | إنشاء مقاييس DAX داخل جدول المقاييس (`_Measures`) |
| Publish | نشر | رفع التقرير إلى Power BI Service |

### 1.2 Insert | إدراج
- **New page (`صفحة جديدة`)** (Blank / Duplicate)
- **Visuals & AI:** Q&A (`الأسئلة والأجوبة`), **Key influencers (`العوامل المؤثرة الرئيسية`)**, **Decomposition tree (`شجرة التحليل`)**, Narrative (`السرد الذكي`)
- **Elements:** Text box (`مربع نص`), **Buttons (`أزرار` — Back, Blank, Bookmark Navigator, Page Navigator, Apply all slicers, Clear all slicers)**, Shapes (`أشكال`), Image (`صورة`)

### 1.3 Modeling | النمذجة
- **Relationships:** Manage relationships (`إدارة العلاقات`)
- **Calculations:** New measure (`مقياس جديد`), New column (`عمود جديد`), New table (`جدول جديد`), **New parameter > Fields (`معلمات الحقول` — Field Parameters)** / Numeric range
- **Security:** Manage roles (`إدارة الأدوار` — RLS), View as (`عرض كـ`)
- **Q&A / Linguistics:** Language, Q&A setup

### 1.4 View | عرض
- **Themes (`النسق`)** (JSON themes & dark/light customization)
- **Page view (`طريقة عرض الصفحة`):** Fit to page / Fit to width / Actual size
- **Mobile layout (`تخطيط الهاتف المحمول`)**
- **Show panes (`إظهار الأجزاء`):** Filters (`عوامل التصفية`), **Bookmarks (`الإشارات المرجعية`)**, **Selection (`التحديد`)**, **Performance analyzer (`محلل الأداء`)**, Sync slicers (`مزامنة مقسمات طرق العرض`)

### 1.5 Optimize | تحسين
*(موصى به جداً للنماذج الكبيرة واتصالات DirectQuery)*
| الزر (EN) | الزر (AR) | الوظيفة / Function |
|---|---|---|
| **Pause visuals** | **إيقاف العناصر المرئية مؤقتاً** | يوقف إرسال استعلامات البيانات أثناء إجراء تعديلات متعددة على الصفحة لتجنب البطء |
| **Refresh visuals** | **تحديث العناصر المرئية** | تحديث لمرة واحدة للعناصر المعلّقة دون إلغاء الإيقاف المؤقت |
| **Optimization presets** | **إعدادات التحسين المسبقة** | التبديل السريع بين وضع `Interactivity` (تفاعلي) و`Query reduction` (تقليل الاستعلامات) |
| **Apply all slicers** / **Clear all slicers** | **تطبيق كافة مقسمات طرق العرض / مسح الكل** | إضافة أزرار تسمح باختيار عدة فلاتر ثم تنفيذ الاستعلام دفعة واحدة |
| **Performance analyzer** | **محلل الأداء** | قياس زمن استعلام DAX وعرض كل مرئي ونسخ استعلام DAX لفحصه |

---

## 2. محرر Power Query (`Transform data` | `تحويل البيانات`)

| الأداة (EN) | الأداة (AR) | المسار / Ribbon Path | الغرض والتأثير / Purpose |
|---|---|---|---|
| **Unpivot Columns / Unpivot Other Columns** | **إلغاء تبديل الأعمدة / الأخرى** | `Transform > Any Column` | تحويل الجدول العريض (مثل أعمدة شهور `Jan, Feb, Mar`) إلى جدول طولي معياري (`Attribute`, `Value`) مناسب لمخطط النجمة |
| **Merge Queries** | **دمج الاستعلامات** | `Home > Combine` | يشبه `SQL JOIN` (Left/Right/Inner/Full/Anti) — يضمّ أعمدة جدول إلى آخر وفق مفتاح مشترك |
| **Append Queries** | **إلحاق الاستعلامات** | `Home > Combine` | يشبه `SQL UNION` — يكدّس صفوف جداول متعددة متطابقة الأعمدة عمودياً في جدول واحد |
| **Split Column** | **تقسيم العمود** | `Home/Transform > Split Column` | تقسيم عمود نصي حسب محدّد (Delimiter)، عدد أحرف، أو تغيّر الحالة |
| **Group By** | **تجميع حسب** | `Home/Transform > Group By` | تلخيص الصفوف وتجميعها (Sum, Count, Min, Max, All Rows) |
| **Data Types** | **أنواع البيانات** | `Transform > Data Type` (أو أيقونة الرأس) | تعيين الأنواع الدقيقة (`Whole Number`, `Fixed Decimal`, `Date`, `Text`) لتقليل الحجم ومنع أخطاء الحسابات |

---

## 3. عرض النموذج ومخطط النجمة / Model View & Star Schema

```mermaid
flowchart TB
  D1["DimDate (Date Key, Year, Quarter, Month)"] -->|"1 : *  (Single ->)"| F["FactSales (DateKey, ProductKey, CustomerKey, Qty, Revenue, Cost)"]
  D2["DimProduct (ProductKey, Category, Subcategory)"] -->|"1 : *  (Single ->)"| F
  D3["DimCustomer (CustomerKey, Region, Segment)"] -->|"1 : *  (Single ->)"| F
  M["_Measures (Empty table for DAX measures)"] -.->|"Organized KPIs"| F
```

- **Star Schema (`مخطط النجمة`):** توصي Microsoft بتقسيم الجداول إلى **جداول أبعاد (Dimensions)** للوصف والتصفية والتجميع، و**جداول حقائق (Facts)** للأحداث والقياسات الرقمية.
- **Cardinality (`العلاقة العددية`):** المعيار الذهبي هو **`One-to-many (1:*)`** من البُعد (مفتاح فريد) إلى الحقيقة (مفاتيح مكررة). تجنّب `Many-to-many (*:*)` إلا عند الضرورة القصوى.
- **Cross-filter direction (`اتجاه التصفية المتقاطعة`):** اجعلها دائماً **`Single` (أحادي الاتجاه)** من البُعد نحو الحقيقة؛ تجنّب `Both` (ثنائي) لمنع الغموض وتدهور الأداء.
- **Date Table (`جدول التاريخ`):** أنشئ جدول تواريخ مستمراً بلا فجوات ووسِمه عبر **`Mark as date table`** لتعمل دوال الذكاء الزمني (`Time Intelligence`) بشكل سليم.

---

## 4. الأجزاء التفاعلية، معلمات الحقول، والحسابات المرئية
## Interactive UX Panes, Field Parameters & Visual Calculations

1. **Bookmarks (`الإشارات المرجعية`) + Selection (`التحديد`) + Buttons (`الأزرار`):**
   - تُخزّن الإشارة المرجعية حالة الصفحة (الفلاتر، الفرز، **إظهار/إخفاء العناصر**).
   - عند تعديل الإشارات لبناء قائمة فلاتر جانبية (Slicer Drawer)، عطّل **`Data`** إن كنت لا تريد إعادة ضبط اختيارات المستخدم عند فتح/إغلاق القائمة، وفعّل **`Display`** و**`Selected visuals`**.
   - اربط كل زر عبر **`Action > Type: Bookmark`** أو استخدم **`Bookmark Navigator`**.
2. **Field Parameters (`معلمات الحقول`):**
   - المسار: **`Modeling > New parameter > Fields`** (`النمذجة > معلمة جديدة > الحقول`).
   - تُولّد جدول DAX يستخدم الدالة `NAMEOF()` يمكّن المستخدم من تبديل **المقياس** (Sales / Profit / Margin) أو **البُعد** (Region / Product / Month) داخل نفس المخطط باستخدام `Slicer`.
   - تتطلب مقاييس **صريحة (Explicit Measures)** وليس تجميعات ضمنية.
3. **Visual Calculations (`الحسابات المرئية`):**
   - تُكتَب مباشرة على المرئي (Matrix / Chart) وتعمل على **البيانات المجمّعة الظاهرة على الشاشة فقط**.
   - مثالية لـ: المجاميع التراكمية (`RUNNINGSUM`)، المتوسطات المتحركة (`MOVINGAVERAGE`)، والمقارنات النسبية دون تعقيد سياق النموذج.

---

## 5. مرجع دوال DAX الأساسية / Core DAX Functions Cookbook

| الدالة / Function | الصيغة والاستخدام / Syntax & Pattern | الرابط الرسمي / Verified Microsoft Learn |
|---|---|---|
| **`CALCULATE`** | تعديل سياق التصفية وتحويل سياق الصف: `CALCULATE([Total Sales], DimProduct[Category] = "Bikes")` | https://learn.microsoft.com/en-us/dax/calculate-function-dax |
| **`SUMX`** | جمع تكراري صفاً بصف: `SUMX(FactSales, FactSales[Quantity] * FactSales[UnitPrice])` | https://learn.microsoft.com/en-us/dax/sumx-function-dax |
| **`AVERAGEX`** | متوسط تكراري صفاً بصف: `AVERAGEX(VALUES(DimDate[Month]), [Total Sales])` | https://learn.microsoft.com/en-us/dax/averagex-function-dax |
| **`SWITCH(TRUE())`** | بديل نظيف لـ `IF` المتداخلة: `SWITCH(TRUE(), [Margin] >= 0.3, "High", [Margin] >= 0.15, "Med", "Low")` | https://learn.microsoft.com/en-us/dax/switch-function-dax |
| **`LOOKUPVALUE`** | بحث متعدد الشروط (عند عدم وجود علاقة): `LOOKUPVALUE(T[Val], T[Key], [Key], "N/A")` — وإن وُجدت علاقة استخدم `RELATED` | https://learn.microsoft.com/en-us/dax/lookupvalue-function-dax |
| **`VAR / RETURN`** | تقسيم الحسابات لمتغيرات تُقيَّم مرة واحدة وتُحسّن الأداء والوضوح | https://learn.microsoft.com/en-us/dax/var-dax |
| **`SAMEPERIODLASTYEAR`** | مقارنة نفس الفترة من العام السابق داخل `CALCULATE` | https://learn.microsoft.com/en-us/dax/sameperiodlastyear-function-dax |
| **`TOTALYTD`** | التراكمي منذ بداية السنة: `TOTALYTD([Total Sales], DimDate[Date])` | https://learn.microsoft.com/en-us/dax/totalytd-function-dax |
| **`DATESINPERIOD`** | نافذة زمنية متحركة (مثال آخر 3 أشهر): `DATESINPERIOD(DimDate[Date], MAX(DimDate[Date]), -3, MONTH)` | https://learn.microsoft.com/en-us/dax/datesinperiod-function-dax |

### مثال متكامل يجمع `VAR/RETURN` و`CALCULATE` و`SAMEPERIODLASTYEAR`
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

## 6. المرئيات المعتمدة على الذكاء الاصطناعي / AI Visuals

- **Key Influencers | العوامل المؤثرة الرئيسية:**
  - يحلل تلقائياً أكثر العوامل تأثيراً في ارتفاع أو انخفاض نتيجة معينة (مثل فقدان العملاء أو زيادة المبيعات) ويرتّب الشرائح المؤثرة (`Top Segments`).
  - https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-influencers
- **Decomposition Tree | شجرة التحليل:**
  - أداة استكشاف وتحليل سبب جذري (Root-Cause Analysis) تفكك المقياس عبر عدة أبعاد بأي ترتيب، مع ميزة **`High value / Low value`** لاقتراح أهم عامل تلقائياً بالذكاء الاصطناعي.
  - https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-decomposition-tree

---

## 7. سير عمل المشاريع الاحترافية (PBIP & TMDL)

- **Power BI Projects (`.pbip`):** يحفظ تعريفات النموذج والتقرير كملفات نصية صالحة للتحكم بالإصدارات (`Git`) والمراجعة التعاونية والعمل مع وكلاء الذكاء الاصطناعي.
- **TMDL View (`عرض TMDL`):** لغة **Tabular Model Definition Language** النصية المنظمة لتحرير المقاييس والجداول والعلاقات جماعياً وإعادة استخدامها بكفاءة عالية.

---

## 8. المراجع الرسمية الموثّقة (HTTP 200) / Verified Official References

- Star Schema Guidance (EN): https://learn.microsoft.com/en-us/power-bi/guidance/star-schema
- Star Schema Guidance (AR): https://learn.microsoft.com/ar-sa/power-bi/guidance/star-schema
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
