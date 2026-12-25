# Linked Excel Charts, Data-Driven Timelines, Speedometer & Batch `python-pptx` Pipelines

> Pure **PowerPoint ↔ Excel chart integration** recipes — zero standalone Excel spreadsheet tutorials.

---

## 1. Live Linked Highlighted Chart (`Top-3` Helper Series + `By Series`)

Keeps quarterly numbers refreshable **and** lets you narrate baseline context before spotlighting winning bars (*Leila Gharani*).

1. **Source Chart Setup (before pasting into PowerPoint):**
   - Format the primary series in neutral **Gray** (`#CBD5E1` or `#94A3B8`).
   - Add a **2nd helper series** isolating only Top-3 values (e.g., formula returning the value when `>= LARGE(range, 3)`, otherwise blank/`NA()`), colored in your **Brand Accent** (`#0EA5E9` / `#D8256A`).
   - Set **`Series Overlap = 100%`** so highlighted bars sit flush directly over matching gray bars.
2. **Paste Linked into PowerPoint:**
   - Copy chart (`Ctrl+C`) → in PowerPoint click **`Home > Paste` dropdown**:
     - **`Use Destination Theme & Link Data`** *(recommended — auto-matches Slide Master palette!)*, **OR**
     - **`Keep Source Formatting & Link Data`**.
   - *(Note: On shared decks, manage/update/break links via **`File > Info > Edit Links to Files`**.)*
3. **Animate Sequentially:**
   - Apply **`Animations > Wipe`** or **`Fade`** (`Appear` for strict consulting decks).
   - Open **`Animation Pane`** → **`Effect Options > Sequence > By Series`**.
   - Set **Chart Frame / Axes** to **`With Previous`**, gray baseline series to **`After Previous`**, and highlighted Top-3 accent series to **`On Click`**.
- **Expected Result:** Empty axes appear first → gray context bars land → on your cue, the Top-3 winning bars animate sharply on top.

---

## 2. Maintainable Data-Driven Timelines (PowerPoint Linked Charts)

Better than fragile manual rectangles whenever project dates shift frequently (*storytelling with data*).

### Method A: Bar-Chart Gantt Timeline
1. `Insert > Chart > Bar > Stacked Bar` (or `Horizontal Bar`).
2. Inside the linked chart sheet, create **`Task`**, **`Start Date`**, and **`Duration`** (or `End Date`) columns — insert **blank spacer rows** to visually group workstreams.
3. Make the `Start Date` bar series **`No Fill` / `No Outline`**, tighten **`Gap Width`** (e.g., `40%–60%`), reverse category order (`Format Axis > Categories in reverse order`) so Phase 1 sits at the top.

### Method B: Milestone Line Chart (Auto-Staggered Labels!)
1. `Insert > Chart > Line with Markers`.
2. Inside the linked chart sheet, add 4 columns:
   - **`Labels`** (milestone description)
   - **`Distance from Line`** (**alternate `+` and `-` values**, e.g., `+2, -2, +3, -3`, to automatically stagger labels cleanly above and below the baseline!)
   - **`Baseline`** (`0` across all points)
   - **`Baseline Label`** (year/quarter text)
3. Delete the chart legend, format the `Baseline` line clean/flat, add `Data Labels` pulling from `Labels` (`Value From Cells`), and hide numeric helper values.

---

## 3. Full HD Animated Speedometer Gauge + Scrolling Digit Strips

Builds a `75%` live-animated `180°` speedometer with counterweighted needle, scrolling numeric readout (`7` + `5`), clickable reveal button, and delayed insight bubble (*One Skill PPT*).

### Exact Specs
- **Slide Size:** **`67.73 cm × 38.10 cm`** (Full HD widescreen precision).
- **Headline / Digits Font:** **`Montserrat ExtraBold` (`125 pt`)** & **`Montserrat SemiBold` (`88 pt`)**.

### Step-by-Step Build
1. **Pie Chart Arc:** `Insert > Chart > Pie` → visible target row = `75`, remaining row = `25` (plus `100` invisible bottom half = `200` total, or bottom-mask method). Set **`Format Data Series > Angle of first slice: 90°`**. Apply **`Animations > Emphasis > Spin`** (**`180°`**, **`Smooth End: 1.00 s`**).
2. **Bottom Half Mask (`chart cover`):** Draw a `Donut` shape + top-half `Rectangle` → **`Merge Shapes > Subtract`** → solid slide-background fill (`No Outline`), placed over the lower half to expose a clean `180°` speedometer arch.
3. **Counterweighted Needle Assembly:** Group `[Pointer Arrow + Center Small Circle + Invisible Centered Large Circle (No Fill, No Line)]` (**`Ctrl+G`**) so the pivot sits **dead center**. Rotate to starting `0%` angle with **`Alt + Left Arrow`**.
   - Copy the chart's `Spin` via **`Animation Painter`** (`Alt+Shift+C`).
   - Change to **`Start: With Previous`**, **`Smooth Start: 0.75 s`**, **`Custom Angle = 180° × Target %`** (`75%` → **`135°`**).
4. **Scrolling Digit Strips (`7` and `5`):**
   - Column 1 (`tens`): vertical text box `1` through `9` (`88 pt Montserrat SemiBold`).
   - Column 2 (`ones`): vertical text box `0` through `9` + `0`.
   - Apply **`Animations > Motion Paths > Lines > Up`** (`1.00 s`, **`Smooth End: 1.00 s`**, `With Previous`), pulling red endpoint until **`7`** and **`5`** land dead-on inside the center readout window.
   - Mask overflow above and below the readout window using background-matching **`No Outline`** rectangles.
5. **Interactive Button & Delayed Bubble:**
   - Stack `premium color` over `premium` button shape → apply **`Shape > Out`** (`1.00 s`, `Trigger: On click of premium`).
   - Add **`Basic Zoom`** (`With Previous`, **`Delay: 1.30 s`**, `Duration: 0.50 s`) on the commentary callout bubble.

---

## 4. Equal-Slice Pie Chart Labels (`Value From Cells`)

Whenever using a linked Pie Chart for equal-slice visuals (e.g., 10–12 segment wheels or category rings):
- Right-click slice → **`Add Data Labels > Format Data Labels`**:
  - Check **`Value From Cells`** → select the label range.
  - **Uncheck `Value`** *(prevents printing `20` or `1` beside every name!)*.

---

## 5. Copilot `@PowerPoint` & `@create interactive slide` (Zero-Code Cloud Excel)

1. Save your multi-tab `.xlsx` workbook (e.g., `FY26 report`) to **OneDrive / SharePoint** *(local-only offline files fail!)*.
2. **Full Deck Generation:** On `microsoft365.com` → Copilot → type **`@PowerPoint`** + **`/`** to attach the workbook → answer audience/focus/length prompts → select theme (e.g., `Horizon`).
3. **Interactive Filterable Chart Slide:** Open PowerPoint Copilot (`... > Manage plugins and skills` → verify **`create interactive slide`** is enabled) → type **`@`** → choose **`create interactive slide`** → click `+` to attach cloud Excel → select **`Clean and minimal`** or **`Chart with Key Takeaways`** → **`Confirm`**.
   - Generated interactive slides remain **clickable and filterable for viewers on any PowerPoint version**!

---

## 6. Bulk `140+` Chart Slide Generation in `~3 Seconds` (`python-pptx` + `pandas` — Blank-Canvas Default)

When producing dozens/hundreds of standardized survey or KPI chart slides (*Analythical by Stephen Tracy*), **default to a blank 16:9 programmatic canvas (`Presentation()` + `ooxml_primitives.py` Brand DNA tokens)**. Load an existing `.pptx` file and run `PPT Debug` **ONLY** when the user explicitly supplies an existing deck to populate (`--allow-edit-existing`).

### Step 1: Structure `data.xlsx` (Recommended 5 Columns)
| `Question ID` | `Slide Title` | `Chart Type` | `Category` | `Value` |
| :--- | :--- | :--- | :--- | ---: |
| `Q01` | `NPS jumped 14 pts in Q4` | `COLUMN_CLUSTERED` | `EMEA` | `68` |

### Step 2 (Default): Blank-Canvas Batch Generate Native Editable Charts (`ooxml_primitives.py`)
```python
import pandas as pd
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE
from pptx.util import Inches, Pt
# Import Brand DNA / native chart helpers from scripts/pptx_toolkit/ooxml_primitives.py

CHART_MAP = {
    "COLUMN_CLUSTERED": XL_CHART_TYPE.COLUMN_CLUSTERED,
    "BAR_CLUSTERED": XL_CHART_TYPE.BAR_CLUSTERED,
    "LINE_MARKERS": XL_CHART_TYPE.LINE_MARKERS,
}

df = pd.read_excel("data.xlsx")
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank_layout = prs.slide_layouts[6]  # Blank 16:9 canvas — zero template cloning

for qid, grp in df.groupby("Question ID", sort=False):
    chart_key = str(grp["Chart Type"].iloc[0]).strip()
    title_text = str(grp["Slide Title"].iloc[0])

    slide = prs.slides.add_slide(blank_layout)
    tb = slide.shapes.add_textbox(Inches(0.75), Inches(0.45), Inches(11.8), Inches(0.75))
    tf = tb.text_frame
    tf.text = title_text
    tf.paragraphs[0].font.size = Pt(24)
    tf.paragraphs[0].font.bold = True

    data = CategoryChartData()
    data.categories = grp["Category"].astype(str).tolist()
    data.add_series("Score", grp["Value"].tolist())

    slide.shapes.add_chart(
        CHART_MAP[chart_key],
        Inches(0.9), Inches(1.6), Inches(11.5), Inches(5.1), data
    )

prs.save("output_presentation.pptx")
```

### Step 3 (Opt-In Only): `PPT Debug` Placeholder-Index Inspector for User-Supplied Existing Decks
*Use this ONLY when the user explicitly provides an existing `.pptx` file to populate (`--allow-edit-existing`):*
```python
from pptx import Presentation

prs = Presentation("user_supplied_deck.pptx")  # User-supplied file ONLY
for layout_idx, layout in enumerate(prs.slide_layouts):
    print(f"=== Layout [{layout_idx}]: {layout.name} ===")
    for ph in layout.placeholders:
        print(f"   placeholder idx={ph.placeholder_format.idx} | "
              f"type={ph.placeholder_format.type} | name='{ph.name}'")
```
*(Run in VS Code/terminal — PowerPoint's UI never displays these zero-based integers!)*
- **Caveat:** Do **not** mix batch `python-pptx` generation with bespoke narrative slides — reserve batch loops for standardized recurring appendix/survey sections, and synthesize bespoke executive cover/summary slides via `idea_bank.py --synthesize` → `blueprint.json` + `ooxml_primitives.py`.
- **Note on Grouped Shapes:** `python-pptx` does **not** expose text inside grouped shapes (`shape.has_text_frame` skips `GroupShape` children) unless you recursively inspect `group.shapes`.

---

<!-- ARCHIVED_FULL_SKILL_DETAILS_V7 -->
## Quick Reference Appendix (Archived Verbatim from `SKILL.md`)

# PowerPoint Excel-Linked Charts & Batch Chart Automation

Keep recurring business, board, and survey decks **100% synced and refreshable** by pairing **live-linked Excel chart objects** with **PowerPoint-native animations** and **`python-pptx` + `pandas` batch generators**. *(Scope: strictly PowerPoint chart integration — not standalone Excel spreadsheet modeling.)*

---

## When to Use This Skill
- Pasting **live-linked Excel charts** into PowerPoint (`Keep Source Formatting & Link Data` / `Use Destination Theme & Link Data`) so updates flow automatically.
- Animating a **neutral-gray base series + Top-3 accent helper series** sequentially with **`By Series`**.
- Building maintainable **data-driven Bar Gantt Timelines** and **Milestone Line Charts** inside PowerPoint's linked chart sheet.
- Constructing the **Full HD (`67.73 × 38.10 cm`) animated Speedometer Gauge** with **scrolling tens/ones digit strips**.
- Using **Microsoft Copilot `@PowerPoint` + `/` cloud Excel attachment** or **`@create interactive slide`** for instant filterable financial slides.
- Generating **140+ native chart slides in ~3 seconds** from `data.xlsx` onto a blank 16:9 canvas via **`Presentation()` + `ooxml_primitives.py` + `pandas`** (using `PPT Debug` only when populating a user-supplied existing `.pptx` file).

---

## Progressive Disclosure Reference
- [Linked Excel Charts, Data-Driven Timelines, Speedometer & Batch `python-pptx` Pipelines](./linked-charts-and-batch-automation.md) — Exact paste options, Top-3 highlight series setup, `Horizontal Bar` Gantt & `Line with Markers` alternating `+/-` labels, full Speedometer + scrolling digit recipe, `PPT Debug` index-discovery Python script, and `data.xlsx` 6-column batch generator blueprint.

---

## Quick Method Selector
| Scenario | Best PowerPoint-Excel Method | Refreshable? | Portable via Email? |
| :--- | :--- | :---: | :---: |
| **Live quarterly deck (shared team drive)** | `Keep Source Formatting` or `Use Destination Theme & Link Data` | **Yes** | Only if link path accessible (embed copy to email!) |
| **Spotlight Top-3 performers live** | Base Gray Series + `LARGE`/`IF` Helper Series → `By Series` | **Yes** | Yes (if embedded) |
| **Changing project schedule** | Linked **`Horizontal Bar` Gantt** or **`Line with Markers` Milestone** | **Yes** | Yes |
| **180° KPI Speedometer + Rolling Digits** | `Pie` (`90°` first slice) + `Donut-Subtract` mask + Counterweight Needle + `Motion Path` digit strips | Semi (datasheet + angle) | Yes |
| **Zero-code interactive financial slide** | Copilot **`@create interactive slide`** + cloud `.xlsx` | Prompt re-run | **Yes** (works in any PPT viewer!) |
| **140+ standardized survey/KPI slides** | **`python-pptx` + `pandas`** mapped via **`PPT Debug`** placeholder indices | **Re-run in `~3 s`!** | **Yes** (native `.pptx` charts!) |

---

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** paste live-refresh charts using **`Use Destination Theme & Link Data`** (or `Keep Source Formatting & Link Data`) — never as a static picture.
- **ALWAYS** overlap a Top-N highlight helper series at **`100%` overlap** over a neutral gray baseline series and animate **`By Series`**.
- **ALWAYS** run **`PPT Debug`** to print exact hidden `layout` and `placeholder` indices before running a `python-pptx` batch generator.
- **ALWAYS** keep cloud Excel files saved on **OneDrive / SharePoint** before attaching them to Microsoft Copilot (`@PowerPoint` or `@create interactive slide`).
- **ALWAYS** create a portable embedded/broken-link copy before emailing a linked deck to external clients.

### NEVER DO
- **NEVER** flatten a live linked chart into a static PNG/Picture if you need `By Series` animations or quarterly updates.
- **NEVER** use bulk `python-pptx` generation for bespoke executive storytelling decks (use it for repetitive standardized chart/KPI series!).
- **NEVER** try attaching a local-only offline Excel file to Copilot `@create interactive slide` (cloud storage required).
- **NEVER** leave **`Value`** checked alongside **`Value From Cells`** on Pie-chart labels (prints duplicated numbers next to every label).
- **NEVER** hardcode unverified `layout` / `placeholder` indices in `python-pptx` — PowerPoint's UI hides them!

---

## Protocol & Verification Gate

Follow [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) for multilingual execution, 2-round intake (Fast-Track skip + Pre-Build Brief), and Anti-AI-Slop rules.

- **Intake focus:** Confirm (1) live link (`1–10` slides), Gantt/Milestone, Speedometer, Copilot `@create`, or `python-pptx` blank-canvas batch (`20–200+`), (2) local/OneDrive `.xlsx`, embedded datasheet, or `data.xlsx`, (3) Gray+Top-N highlight (`Overlap: 100%`), (4) Brand DNA tokens (or user-supplied existing `.pptx` for `--allow-edit-existing` population only), (5) language/RTL (`Categories in reverse order`) + matching Excel decimal/currency locale, (6) stay linked internally vs. break/embed externally.
- **Verify:** Check `File > Info > Edit Links to Files` or `Chart Design > Edit Data` (never paste as static Picture when animating/refreshing); run **`PPT Debug`** first for real `layout_idx`/`placeholder_idx` in Python; inspect first/middle/last slides for truncation and missing `data.xlsx` columns. Pair with [`ppt-consulting-slides-and-scqa`](../../ppt-consulting-slides-and-scqa/SKILL.md), [`ppt-data-charts-and-infographics`](../../ppt-data-charts-and-infographics/SKILL.md), or [`ppt-python-ooxml-and-vba-automation`](../../ppt-python-ooxml-and-vba-automation/SKILL.md).
