# Excel Shortcuts, Printing Mastery, Macros, Office Scripts & MegaStat

Complete practical reference covering 20+ pro Excel shortcuts, 1-page printing and Print Area configuration, no-code Macro Recorder data entry forms (`.xlsm`), TypeScript Office Scripts automation, and MegaStat statistical add-in installation & core modules.

---

## 1. 22 Essential Pro Excel Shortcuts (اختصارات إكسل الاحترافية)

### Data, Tables & Power Query
| Shortcut | Action | Expected Outcome |
| :--- | :--- | :--- |
| **`Ctrl + T`** | Convert range to official Excel Table | Auto-expanding table with filter headers & structured formulas |
| **`Ctrl + Shift + L`** | Toggle AutoFilter on headers | Adds/removes filter dropdowns instantly |
| **`Alt + Down Arrow`** | Open dropdown list / filter menu | Keyboard-only selection inside validation lists or filters |
| **`Alt + F12`** | Launch Power Query Editor | Opens ETL transformation workspace |
| **`Alt + N + V + T`** | Insert PivotTable | Opens Create PivotTable dialog cleanly |

### Navigation & Selection
| Shortcut | Action | Expected Outcome |
| :--- | :--- | :--- |
| **`Ctrl + Shift + Arrow`** | Select contiguous data block | Highlights to last populated row/column in milliseconds |
| **`Ctrl + A`** | Select current contiguous table | Selects whole dataset cleanly (press twice for full sheet) |
| **`Ctrl + PageUp / PageDown`** | Switch worksheet tabs | Fast left/right tab navigation without mouse |
| **`F2`** | Edit active cell / rename query step | Opens inline formula editor |
| **`Ctrl + Enter`** | Fill selection with same formula/value | Populates dozens of cells simultaneously |

### Formulas, Dates & Formatting
| Shortcut | Action | Expected Outcome |
| :--- | :--- | :--- |
| **`Alt + =`** | AutoSum | Inserts `=SUM(...)` covering adjacent numbers |
| **`F4`** | Cycle absolute references (`$A$1`) | Locks/unlocks row & column anchors inside formulas |
| **`Ctrl + ~`** | Toggle Show Formulas view | Audits every formula across the sheet at once |
| **`Ctrl + 1`** | Format Cells / Chart Element dialog | Opens full number, border, fill & protection controls |
| **`Ctrl + ;` / `Ctrl + Shift + :`** | Insert static today's date / current time | Fast timestamping without volatile `TODAY()` |
| **`Alt + E + S + V`** *(or `Ctrl + Shift + V`)* | Paste Values only | Strips formulas & formatting cleanly |

### Charts, View & Printing
| Shortcut | Action | Expected Outcome |
| :--- | :--- | :--- |
| **`Alt + F1`** | Insert instant embedded chart | Creates chart immediately from selected data |
| **`Alt + W + V + G`** | Toggle worksheet Gridlines | Instant clean white canvas for dashboards |
| **`Alt + H + O + U + C`** | Hide selected column(s) | Conceals helper columns without deleting formulas |
| **`Ctrl + K`** | Insert Hyperlink | Connects sidebar nav buttons (`Place in This Document`) |
| **`Ctrl + P`** | Open Print Preview | Verifies page breaks before PDF export or printing |
| **`Shift + F11`** | Insert new worksheet | Adds clean sheet tab instantly |

---

## 2. 1-Page Pro Printing Mastery & Print Area Setup (مهارات الطباعة الاحترافية)

Stop wide tables and dashboards from spilling awkwardly across 6 disjointed pages:

| Printing Goal | English UI Path / Shortcut | Arabic UI Path / Shortcut | Expected Printed / PDF Outcome |
| :--- | :--- | :--- | :--- |
| **Inspect before printing** | `Ctrl + P` (`File > Print`) | `Ctrl + P` (`ملف > طباعة`) | Shows exact page count, margins & cut-off risk |
| **Lock exact print region** | Select cells → `Page Layout > Print Area > Set Print Area` | `تخطيط الصفحة > ناحية الطباعة > تعيين ناحية الطباعة` | Excludes scratch notes, staging rows & helper columns |
| **1-page executive dashboard PDF** | `Orientation: Landscape` + Scaling: **`Fit Sheet on One Page`** | `الاتجاه: أفقي` + `تغيير الحجم: احتواء الورقة على صفحة واحدة` | Single crisp full-width executive PDF |
| **Wide multi-row table** | `Orientation: Landscape` + Scaling: **`Fit All Columns on One Page`** | `الاتجاه: أفقي` + `احتواء كافة الأعمدة على صفحة واحدة` | All columns stay locked horizontally; rows paginate vertically |
| **Repeat header rows on every page** | `Page Layout > Print Titles > Rows to repeat at top` | `تخطيط الصفحة > عناوين الطباعة > الصفوف المكررة في الأعلى` | Column headers repeat automatically at the top of pages 2..N |
| **Manual page breaks** | `View > Page Break Preview` (drag blue lines) | `عرض > معاينة فواصل الصفحات` | Breaks occur logically between groups/sections |
| **Print entire workbook** | `Ctrl + P` → Settings → **`Print Entire Workbook`** | `طباعة المصنف بأكمله` | Combined multi-tab PDF packet |
| **Print specific chosen tabs** | `Ctrl + Click` tab names → **`Print Active Sheets`** → **Right-click > `Ungroup Sheets`!** | `تحديد الأوراق` → `طباعة الأوراق النشطة` → **`فك تجميع الأوراق`** | Exports only selected tabs *(ungrouping prevents silent overwrites!)* |

> **Warning Check:** Always verify **`[Group]`** is **no longer visible** in Excel's top title bar after printing selected tabs. Editing *any* cell while tabs remain grouped overwrites the exact same cell on every grouped tab silently.

---

## 3. No-Code Macro Recorder Data Entry Form (`.xlsm`)

Creates a locked, app-like data entry screen that transfers new records to a separate Database sheet — zero VBA coding required:

1. **Enable `Developer` Tab:** Right-click Ribbon → `Customize the Ribbon` (`تخصيص الشريط`) → tick **`Developer`** (`المطور`) → `OK`.
2. **Design `Form` Sheet:**
   - Hide gridlines (**`Alt + W + V + G`**).
   - Add dark-blue banner header (`18 pt` white bold text), logo, and bordered light-gray input cells (`12 pt`).
   - Add **Dropdown Lists** (`Data > Data Validation > Allow: List` \| `البيانات > التحقق من صحة البيانات`).
   - Add **Option Buttons** (`Developer > Insert > Form Controls > Option Button`) for binary choices (e.g., Yes/No, Department).
3. **Prepare `Database` Sheet:**
   - Row 1: exact headers matching every form field.
   - Row 2 (Staging Row): live links back to the form inputs (e.g., `=Form!B5`, `=Form!B7`).
   - Row 3+: submitted historical records (append stack).
4. **Record Transfer Macro (No Code):**
   - Go to `View > Macros > Record Macro` (`عرض > وحدات الماكرو > تسجيل ماكرو`) → name it `SubmitRecord` → Store in `This Workbook`.
   - Switch to `Database` → copy Staging Row (`Row 2`) → right-click `Row 3` → **`Insert Copied Cells`** or insert a blank row then **`Paste Special > Values`** *(mandatory! Never paste formulas!)*.
   - Format date cells explicitly (`Short Date`).
   - Return to `Form`, clear **only** the input cells, select the first input cell, and click **`Stop Recording`** (`إيقاف التسجيل`).
5. **Attach Button & Protect:**
   - Insert button: `Developer > Insert > Form Controls > Button` (`زر`) → assign `SubmitRecord` → label **`Submit / ترحيل`**.
   - Select **only** the Form input cells → press **`Ctrl + 1 > Protection`** → uncheck **`Locked`**.
   - Enable `Review > Protect Sheet` (stops staff from clicking formulas) & `Review > Protect Workbook` with a password.
   - Optional kiosk polish: `View >` uncheck **`Formula Bar`** & **`Headings`**.
6. **Mandatory Save Format:** **`File > Save As > Excel Macro-Enabled Workbook (.xlsm)`**. Saving as `.xlsx` destroys the macro permanently.

---

## 4. Modern Automation With Office Scripts (`Automate` Tab)

**Office Scripts** is Microsoft's modern, cloud-safe alternative to VBA/Macro Recorder for **Microsoft 365** (Excel on the Web & Desktop):

| Feature | Macro Recorder / VBA (`.xlsm`) | Office Scripts (`.osts` / TypeScript) |
| :--- | :--- | :--- |
| **Runs in Excel Web?** | No (Desktop only) | **Yes** (Web + Desktop) |
| **Security Warnings** | Frequent blocked-macro banners | **Sandboxed & IT-friendly** |
| **Cloud Scheduling** | Requires local PC open | **Native Power Automate integration** |
| **Language** | VBA | **TypeScript** (`ExcelScript.Workbook`) |

### Recording & Running Your First Office Script
1. Open Excel (Microsoft 365 Web or Desktop) → click **`Automate`** (`أتمتة`) tab.
2. Click **`Record Actions`** (`تسجيل الإجراءات`) — a side pane tracks every formatting, filter, or formula step.
3. Clean headers, apply brand colors, auto-fit columns, or add summary formulas → click **`Stop`**.
4. Rename and click **`Save script`**. Review the clean generated TypeScript (`function main(workbook: ExcelScript.Workbook)`):
   ```typescript
   function main(workbook: ExcelScript.Workbook) {
     const sheet = workbook.getActiveWorksheet();
     const used = sheet.getUsedRange();
     used.getFormat().autofitColumns();
     sheet.getRange("A1:F1").getFormat().getFont().setBold(true);
   }
   ```
5. Click **`Run`** to replay identically on any new monthly sheet, or **`Share`** so teammates can run it with one click (zero `.xlsm` security prompts).

---

## 5. MegaStat Statistical Add-in Setup & Usage (إضافة الميقاستات — إحصاء 110)

Widely used in university statistics (*STAT 110 / إحصاء 110*) and business analytics to compute descriptive stats, distributions, and hypothesis tests directly inside Excel.

### Installation & Activation (EN + AR UI Paths)
1. Download the official **`MegaStat.xlam`** add-in file (from your authorized textbook/university portal) into a **permanent folder** (e.g., `Documents\ExcelAddIns\`). Do **not** launch it straight from a ZIP archive or temporary Downloads folder.
2. **Unblock Windows Security Flag:** Right-click `MegaStat.xlam` → **`Properties`** (`خصائص`) → check **`Unblock`** (`إلغاء الحظر`) → click **`OK`**.
3. Open Excel → **`File > Options > Add-ins`** (`ملف > خيارات > الوظائف الإضافية`).
4. At bottom: **`Manage: Excel Add-ins`** (`إدارة: وظائف Excel الإضافية`) → click **`Go...`** (`انتقال...`).
5. Click **`Browse...`** (`استعراض...`) → select `MegaStat.xlam` → confirm its checkbox is **ticked** → click **`OK`**.
6. **Verify:** Open the **`Add-ins`** (`الوظائف الإضافية`) tab on the Ribbon — **`MegaStat`** appears in the toolbar.

### Core Statistical Modules
| Module Path | Outputs Generated |
| :--- | :--- |
| **`Add-ins > MegaStat > Descriptive Statistics`** | Mean, Median, Mode, Variance, Std Dev, Skewness, Quartiles, Boxplot, Stem-and-Leaf |
| **`Add-ins > MegaStat > Frequency Distributions`** | Quantitative/Qualitative bins, Relative %, Histograms, Ogives |
| **`Add-ins > MegaStat > Probability`** | Normal, *t*, Binomial, Poisson probabilities & inverse lookups |
| **`Add-ins > MegaStat > Confidence Intervals / Sample Size`** | Mean & proportion CIs, required sample-size calculator |
| **`Add-ins > MegaStat > Hypothesis Tests`** | One/Two-Sample *t*-test, *z*-test, Paired *t*, Chi-Square, One-Way/Two-Way ANOVA |
| **`Add-ins > MegaStat > Correlation / Regression`** | Pearson *r*, scatter plot, regression table, *R²*, residual checks |

### Common MegaStat Errors & Fixes
| Symptom | Root Cause | Fix |
| :--- | :--- | :--- |
| `MegaStat` tab disappears after restart | File was moved, deleted, or run from Downloads/ZIP | Move `.xlam` to permanent folder, re-enable via `File > Options > Add-ins > Go...` |
| *"Security Risk — Microsoft has blocked macros"* | Windows Mark-of-the-Web on downloaded `.xlam` | Close Excel → Right-click `MegaStat.xlam` → `Properties` → check **`Unblock`** (or add folder under `Trust Center > Trusted Locations`) |
| `Error: Invalid Input Range` | Text header mixed into numeric selection without label box checked | Select clean numeric column + header, verify `Input Range` has no merged cells |
