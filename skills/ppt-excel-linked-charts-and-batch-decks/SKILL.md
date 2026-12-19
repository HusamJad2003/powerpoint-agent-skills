---
name: ppt-excel-linked-charts-and-batch-decks
description: >-
  Connects Excel workbooks cleanly to PowerPoint for live-updating linked charts,
  highlighted Top-N helper series animated By Series, data-driven Bar Gantt and
  Milestone Line timelines, Full-HD animated Pie-chart speedometers with
  scrolling digit strips, equal-slice Pie spinning wheels (Value From Cells),
  Copilot @PowerPoint cloud-workbook interactive slides, and python-pptx + pandas
  bulk generation of 140+ formatted chart slides in ~3 seconds using a PPT Debug
  placeholder-index inspector. Strictly PowerPoint chart integration — no
  standalone Excel spreadsheet tutorials. Use when linking Excel charts to
  PowerPoint, automating batch chart decks, or refreshing recurring KPI slides.
---

# PowerPoint Excel-Linked Charts & Batch Chart Automation

Keep recurring business, board, and survey decks **100% synced and refreshable** by pairing **live-linked Excel chart objects** with **PowerPoint-native animations** and **`python-pptx` + `pandas` batch generators**. *(Scope: strictly PowerPoint chart integration — not standalone Excel spreadsheet modeling.)*

## When to Use This Skill
- Pasting **live-linked Excel charts** into PowerPoint (`Keep Source Formatting & Link Data` / `Use Destination Theme & Link Data`) so updates flow automatically.
- Animating a **neutral-gray base series + Top-3 accent helper series** sequentially with **`By Series`**.
- Building maintainable **data-driven Bar Gantt Timelines** and **Milestone Line Charts** inside PowerPoint's linked chart sheet.
- Constructing the **Full HD (`67.73 × 38.10 cm`) animated Speedometer Gauge** with **scrolling tens/ones digit strips**.
- Using **Microsoft Copilot `@PowerPoint` + `/` cloud Excel attachment** or **`@create interactive slide`** for instant filterable financial slides.
- Generating **140+ pre-formatted chart slides in ~3 seconds** from `data.xlsx` into a custom `Slide Master` template via **`python-pptx` + `pandas` + `PPT Debug`**.

## Progressive Disclosure Reference
- [Linked Excel Charts, Data-Driven Timelines, Speedometer & Batch `python-pptx` Pipelines](./references/linked-charts-and-batch-automation.md) — Exact paste options, Top-3 highlight series setup, `Horizontal Bar` Gantt & `Line with Markers` alternating `+/-` labels, full Speedometer + scrolling digit recipe, `PPT Debug` index-discovery Python script, and `data.xlsx` 6-column batch generator blueprint.

## Universal Language & Script Execution
- **Mirrors User Language:** Localize chart titles, category labels, callouts, axis units, and Action Titles in any language (LTR, RTL, CJK, Indic, BiDi).
- **RTL Linked Charts:** Verify whether chronological categories progress right-to-left (`Format Axis > Categories in reverse order` when requested); isolate tickers (`YoY +14.2%`, `Q4`) from Arabic/Hebrew prose.
- **Locale-Aware Refresh Safety:** Lock matching regional decimal/thousands separators and currency formats between the linked workbook and PowerPoint chart labels so refreshing never flips `.` / `,` unexpectedly.

## Mandatory Interactive Discovery Interview (Ask Before Building)
Before linking charts or authoring a batch chart-deck script, ask these **5–6 compact questions** in the user's language:
1. **Integration mode:** Live-linked Excel chart paste (`1–10` slides), data-driven Gantt / Milestone timeline, animated Speedometer gauge, Copilot `@create interactive slide`, or **bulk `python-pptx` generator (`20–200+` slides)**? *(Default: live-linked Excel chart paste for `< 15` slides; `python-pptx` batch for `20+` slides)*
2. **Data source & refresh cadence:** Local/OneDrive `.xlsx` workbook, embedded PowerPoint datasheet, or structured `data.xlsx` survey export? Monthly/quarterly refresh? *(Default: OneDrive/SharePoint cloud path for shared teams; embedded datasheet for portable email decks)*
3. **Chart storytelling style:** Neutral gray context + Top-N accent highlight (`By Series`), clean Gantt/Milestone timeline, or dashboard grid? *(Default: Gray baseline + 1 brand accent highlight)*
4. **Template & brand tokens:** Custom `Slide Master` `.pptx` template ready (layout names + brand HEX)? *(Default: `Use Destination Theme & Link Data` on clean `16:9` master)*
5. **Language, locale & units:** Target language, LTR/RTL reading order, currency/unit/decimal format? *(Default: prompt language + consistent Western numerals)*
6. **Delivery & portability:** Stay linked internally (shared drive) OR break links / embed before emailing externally? *(Default: break external file links or embed datasheet for client email copies!)*

- **Fast-Track Rule:** On **`"use recommended defaults"`**, echo choices in 4 lines and proceed immediately.
- **Pre-Build Confirmation Brief:** Confirm linking vs. embedding mode, chart types, series colors, template indices (if batch Python), animation sequence, and external-sharing link-break step.

## Quick Method Selector
| Scenario | Best PowerPoint-Excel Method | Refreshable? | Portable via Email? |
| :--- | :--- | :---: | :---: |
| **Live quarterly deck (shared team drive)** | `Keep Source Formatting` or `Use Destination Theme & Link Data` | **Yes** | Only if link path accessible (embed copy to email!) |
| **Spotlight Top-3 performers live** | Base Gray Series + `LARGE`/`IF` Helper Series → `By Series` | **Yes** | Yes (if embedded) |
| **Changing project schedule** | Linked **`Horizontal Bar` Gantt** or **`Line with Markers` Milestone** | **Yes** | Yes |
| **180° KPI Speedometer + Rolling Digits** | `Pie` (`90°` first slice) + `Donut-Subtract` mask + Counterweight Needle + `Motion Path` digit strips | Semi (datasheet + angle) | Yes |
| **Zero-code interactive financial slide** | Copilot **`@create interactive slide`** + cloud `.xlsx` | Prompt re-run | **Yes** (works in any PPT viewer!) |
| **140+ standardized survey/KPI slides** | **`python-pptx` + `pandas`** mapped via **`PPT Debug`** placeholder indices | **Re-run in `~3 s`!** | **Yes** (native `.pptx` charts!) |

## Craft & Verification Gate
- **Anti-AI-Slop Standard:** Ban broken dead external file paths handed to clients, flat pasted chart screenshots when live animation or refresh is needed, `By Element` 20-click bar torture, hardcoded uninspected placeholder indices in Python, and rainbow default Excel chart palettes.
- **Post-Build Verification Checklist:**
  1. Test **`File > Info > Edit Links to Files`** (check update status) — or verify embedded datasheet opens via `Chart Design > Edit Data`.
  2. Never paste as a static **Picture** when `By Series` animation or future data refresh is required.
  3. Confirm every chart keeps **neutral gray context + 1 focal accent series** (`Overlap: 100%` for Top-N helper overlay!).
  4. For `python-pptx` batch builds, **always run `PPT Debug` first** to log real `layout_idx` and `placeholder_idx` integers — never guess!
  5. Test slide 1, middle, and final slide visually (zero truncated axis labels, zero missing `data.xlsx` source columns).
- **Multi-Skill Handoff:** Combine with executive Action Titles in [`ppt-consulting-slides-and-scqa`](../ppt-consulting-slides-and-scqa/SKILL.md), KPI rings/liquid tubes in [`ppt-data-charts-and-infographics`](../ppt-data-charts-and-infographics/SKILL.md), or advanced OOXML/Morph/RTL scripting in [`ppt-python-ooxml-and-vba-automation`](../ppt-python-ooxml-and-vba-automation/SKILL.md).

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
