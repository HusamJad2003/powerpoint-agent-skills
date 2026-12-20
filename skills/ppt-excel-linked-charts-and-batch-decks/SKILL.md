---
name: ppt-excel-linked-charts-and-batch-decks
description: >-
  PowerPoint-Excel chart integration only: live-linked charts, Top-N By Series
  highlights, Gantt/Milestone timelines, Pie speedometers, Value From Cells wheels,
  Copilot workbooks, python-pptx + pandas 140-slide batch decks, PPT Debug.
---

# PowerPoint Excel-Linked Charts & Batch Chart Automation

Keep recurring business, board, and survey decks **100% synced and refreshable** by pairing **live-linked Excel chart objects** with **PowerPoint-native animations** and **`python-pptx` + `pandas` batch generators**. *(Scope: strictly PowerPoint chart integration — not standalone Excel spreadsheet modeling.)*

---

## When to Use This Skill
- Pasting **live-linked Excel charts** into PowerPoint (`Keep Source Formatting & Link Data` / `Use Destination Theme & Link Data`) so updates flow automatically.
- Animating a **neutral-gray base series + Top-3 accent helper series** sequentially with **`By Series`**.
- Building maintainable **data-driven Bar Gantt Timelines** and **Milestone Line Charts** inside PowerPoint's linked chart sheet.
- Constructing the **Full HD (`67.73 × 38.10 cm`) animated Speedometer Gauge** with **scrolling tens/ones digit strips**.
- Using **Microsoft Copilot `@PowerPoint` + `/` cloud Excel attachment** or **`@create interactive slide`** for instant filterable financial slides.
- Generating **140+ pre-formatted chart slides in ~3 seconds** from `data.xlsx` into a custom `Slide Master` template via **`python-pptx` + `pandas` + `PPT Debug`**.

---

## Progressive Disclosure Reference
- [Linked Excel Charts, Data-Driven Timelines, Speedometer & Batch `python-pptx` Pipelines](./references/linked-charts-and-batch-automation.md) — Exact paste options, Top-3 highlight series setup, `Horizontal Bar` Gantt & `Line with Markers` alternating `+/-` labels, full Speedometer + scrolling digit recipe, `PPT Debug` index-discovery Python script, and `data.xlsx` 6-column batch generator blueprint.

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

Follow [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) for multilingual execution, 2-round intake (Fast-Track skip + Pre-Build Brief), and Anti-AI-Slop rules.

- **Intake focus:** Confirm (1) live link (`1–10` slides), Gantt/Milestone, Speedometer, Copilot `@create`, or `python-pptx` batch (`20–200+`), (2) local/OneDrive `.xlsx`, embedded datasheet, or `data.xlsx`, (3) Gray+Top-N highlight (`Overlap: 100%`), (4) `Slide Master` template (`Use Destination Theme & Link Data`), (5) language/RTL (`Categories in reverse order`) + matching Excel decimal/currency locale, (6) stay linked internally vs. break/embed externally.
- **Verify:** Check `File > Info > Edit Links to Files` or `Chart Design > Edit Data` (never paste as static Picture when animating/refreshing); run **`PPT Debug`** first for real `layout_idx`/`placeholder_idx` in Python; inspect first/middle/last slides for truncation and missing `data.xlsx` columns. Pair with [`ppt-consulting-slides-and-scqa`](../ppt-consulting-slides-and-scqa/SKILL.md), [`ppt-data-charts-and-infographics`](../ppt-data-charts-and-infographics/SKILL.md), or [`ppt-python-ooxml-and-vba-automation`](../ppt-python-ooxml-and-vba-automation/SKILL.md).
