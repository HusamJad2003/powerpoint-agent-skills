---
name: ppt-excel-linked-charts-and-batch-decks
description: PowerPoint-Excel linked charts, Top-N overlays, Gantt, speedometers, python-pptx batch decks.
---

# Excel-Linked Charts & Batch Chart Decks

Strictly **PowerPoint-Excel chart integration** — live links, Top-N overlays, Gantt/Milestone timelines, speedometers, and **140+ slide Python batch decks**.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md)

## When to Use
- Live-linked Excel charts (`1–15` slides, `Use Destination Theme & Link Data`), Bar Gantt/Milestone timelines, Pie speedometers, or `Value From Cells` wheels.
- Copilot `@create interactive slide` on cloud workbooks, or `python-pptx` + `pandas` bulk generation (`140+` slides in `~3 s`). *(No standalone Excel spreadsheet tutorials.)*

## Core Rules & Guards
- **PPT Debug first:** Never guess Python placeholder indices — run `PPT Debug` to log real `layout_idx`/`placeholder_idx` integers first.
- **Visual & link hygiene:** Neutral gray + 1 accent (`Overlap: 100%` Top-N helper overlay); never paste static Pictures when refreshing or animating `By Series`; **break external links / embed** before emailing clients externally.
- **RTL & locale:** `Categories in reverse order` when requested; match workbook decimal/currency locale to PowerPoint labels; isolate tickers (`YoY +14.2%`, `Q4`).
- **Verify:** `File > Info > Edit Links to Files`, plus first/middle/last slide visual inspection.

## Full Reference
- [linked-charts-and-batch-automation.md](./references/linked-charts-and-batch-automation.md) — Linking, Gantt, speedometer, `PPT Debug`, batch code & archived skill guide.
- [google-slides-parity-and-api.md](./references/google-slides-parity-and-api.md) — Google Slides API `batchUpdate`, linked Sheets charts, RTL shaping & [`SlidesFromSheets.gs`](../../templates/google_slides_bridge/SlidesFromSheets.gs).

## Connected Sibling Repositories
- **Excel (`28` skills):** [`excel-agent-skills`](https://github.com/HusamJad2003/excel-agent-skills) — source KPI workbooks, charts, GL tie-outs & Google Sheets (`Code.gs`).
- **Access & SharePoint (`12` skills):** [`access-agent-skills`](https://github.com/HusamJad2003/access-agent-skills) — multi-user DBs, `modPowerPointExportBridge.bas` (`{{TOKEN}}` deck updates) & SharePoint Lists.
