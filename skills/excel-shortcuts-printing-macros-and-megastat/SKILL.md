---
name: excel-shortcuts-printing-macros-and-megastat
description: >-
  Guides power-user Excel workflows including 20+ essential productivity
  shortcuts, 1-page professional printing and Print Area setup, no-code Macro
  Recorder data entry and transfer forms (.xlsm), modern Office Scripts
  automation (TypeScript on the Automate tab), and MegaStat statistical add-in
  (.xlam) installation, usage, and troubleshooting in Microsoft Excel.
---

# Excel Shortcuts, Print Mastery, Macros, Office Scripts & MegaStat

Operational runbook for accelerating daily spreadsheet work with pro shortcuts, delivering crisp 1-page PDF/paper printouts, automating data entry forms without writing code, modernizing workflows with Office Scripts, and running university-grade statistical analysis via MegaStat.

## Universal Language & Locale Execution
- **Any-Language Coaching & Forms:** Coach shortcuts, build data-entry forms, annotate Office Scripts, and interpret MegaStat statistical outputs natively in **any language worldwide** (LTR, RTL, or CJK).
- **Localized Shortcuts & Formula Separators:** Flag differences between **English US Excel** and regional installations — Ribbon key-tips (`Alt + ...`) vary by UI language, macOS uses `Cmd`/`Option` instead of `Ctrl`/`Alt`, and regional settings swap comma (`,`) for semicolon (`;`) separators in formulas.
- **RTL Forms, Printing & Regional Paper Size:** Enable **`Page Layout > Sheet Right-to-Left`** (`DisplayRightToLeft = True`) for RTL input forms and print sheets, keep dropdown validation lists right-aligned, and match paper size to region (**`A4`** globally vs. **`Letter`** in North America).
- **Unicode & Font Safety:** Handle non-ASCII CJK, Cyrillic, Indic, and RTL user entries cleanly using **Office Scripts (TypeScript, native UTF-8)** or Unicode-safe VBA `String` handling (never hardcode ASCII-only character assumptions or legacy codepage conversions), and select script-safe fonts so exported PDFs never show blank tofu boxes.
- **Localized Stats & Canonical Syntax:** Keep canonical English VBA/TypeScript/Excel syntax and MegaStat menu names paired with localized UI captions and plain-language insight interpretations tailored to the user's language.

## Mandatory Interactive Discovery Interview (Ask Before Building)
Before configuring print areas, recording macros, scripting Office Scripts, or running MegaStat tests, run a concise **1–2 round interview** in the user's language:
1. **Primary Goal:** Shortcut coaching, 1-page PDF/print layout, no-code `.xlsm` data-entry form, cross-platform **Office Script** (TypeScript), or **MegaStat** statistical analysis?
2. **Language, OS & Excel Locale:** UI language, **Windows vs. Mac** keyboard, script direction (`LTR` or `Sheet Right-to-Left`), and regional decimal/list separator (`.`/`,`, `,`/`;`)?
3. **Workbook & Input Schema:** Existing sheet names, exact form fields, dropdown validation lists, option buttons, expected record count, and required formulas?
4. **Print & PDF Specs:** Paper size (`A4`/`Letter`), orientation (`Landscape`/`Portrait`), `1-page` fit vs. multi-page repeated headers, specific tabs to print, and margin/header needs?
5. **Automation Environment & Security:** Is Desktop **`.xlsm` VBA** allowed by IT policy, or do **Excel on the Web / Power Automate** require **Office Scripts** (`Automate` tab)? Are Trusted Locations/Sheet Protection needed?
6. **Statistical Test Scope (if MegaStat):** Variable types, sample size, hypothesis (`H0` / `H1`), confidence level (default `95%` / `α = 0.05`), and specific procedure (Descriptive, *t*-test, Chi-Square, ANOVA, Correlation/Regression)?

- **Smart Recommended Defaults:** `Landscape` + `Set Print Area` + `A4` (or `Letter` in US/CA), **Paste Values** in transfer macros, **`.xlsm`** for Desktop macros / **Office Scripts** for cloud teams, unlocked inputs only + Sheet Protection, `α = 0.05` for MegaStat tests.
- **Fast-Track Rule:** If the user says *"use recommended defaults"* (or gives complete specs upfront), skip straight to the brief and execute.
- **Pre-Build Confirmation Brief:** Summarize *(1) chosen workflow (`.xlsm` vs. Office Script vs. Print vs. MegaStat), (2) OS/UI locale + LTR/RTL settings, (3) exact fields/ranges/tests, (4) security & protection plan, (5) output format* in 5 concise bullets before building.

## Quick Workflow Matrix

| Goal | Workflow | Reference |
| :--- | :--- | :--- |
| Work 3× faster without touching the mouse | 20+ Categorized Pro Excel Shortcuts | [shortcuts-print-macros-megastat.md](./references/shortcuts-print-macros-megastat.md) |
| Print wide sheets cleanly on 1 page / PDF | Print Area + Landscape + Fit Sheet on One Page | [shortcuts-print-macros-megastat.md](./references/shortcuts-print-macros-megastat.md) |
| Print multiple selected tabs or whole workbook | `Ctrl+Click` Tabs + `Print Active Sheets` + **Ungroup!** | [shortcuts-print-macros-megastat.md](./references/shortcuts-print-macros-megastat.md) |
| Build locked data-entry form with zero VBA | Form Controls + Staging Row + **Macro Recorder (Paste Values)** + `.xlsm` | [shortcuts-print-macros-megastat.md](./references/shortcuts-print-macros-megastat.md) |
| Cross-platform / Excel Web automation | **Office Scripts** (`Automate` tab, TypeScript) | [shortcuts-print-macros-megastat.md](./references/shortcuts-print-macros-megastat.md) |
| Academic stats (`STAT 110`) | **MegaStat** (`.xlam`) install, Unblock, core tests & fixes | [shortcuts-print-macros-megastat.md](./references/shortcuts-print-macros-megastat.md) |

## Core Procedures

### 1. Pro Printing & Print Area Setup (`Ctrl + P`)
1. Highlight the exact table/dashboard range → `Page Layout > Print Area > Set Print Area`.
2. Press **`Ctrl + P`** (`File > Print`):
   - Set **Orientation** to **`Landscape`** for wide tables/dashboards.
   - Choose **`Fit Sheet on One Page`** for executive 1-page dashboards, or **`Fit All Columns on One Page`** for tall multi-page logs.
3. For multi-page tables, repeat header rows via `Page Layout > Print Titles > Rows to repeat at top`.
4. **Printing specific tabs:** `Ctrl + Click` desired tabs → `Ctrl + P` → `Print Active Sheets` → **IMMEDIATELY Right-click a tab > `Ungroup Sheets`**.

### 2. No-Code Data Entry & Transfer Form (`.xlsm`)
1. Enable `Developer` tab (`Right-click Ribbon > Customize the Ribbon > Developer`).
2. Design **`Form`** sheet with dropdowns (`Data > Data Validation > List`), Option Buttons (`Developer > Insert > Form Controls`), and unlocked input cells (`Ctrl + 1 > Protection > uncheck Locked`).
3. On **`Database`** sheet, mirror headers and create a staging row linked live (`=Form!B5`).
4. Record transfer (`View > Macros > Record Macro`): copy staging row → insert blank row below headers → **Paste Values** (never paste formulas!) → return to `Form` → clear inputs → **Stop Recording**.
5. Insert Form Control **Button** → assign recorded macro → protect workbook (`Review > Protect Workbook`) → hide Formula Bar/Headings → **Save As `.xlsm` (Macro-Enabled Workbook)**.

### 3. Modern Automation With Office Scripts (`Automate` Tab)
- Best for Excel on the Web, cloud-shared team templates, and Power Automate scheduling where `.xlsm` VBA macros are blocked.
- Click **`Automate > Record Actions`** → perform formatting/filtering steps → **`Stop`** → inspect or edit the generated TypeScript `function main(workbook: ExcelScript.Workbook)` → share with teammates or trigger on a schedule.

### 4. MegaStat Add-in Setup & Usage (`.xlam`)
1. Save **`MegaStat.xlam`** in a permanent folder (e.g., `Documents\ExcelAddIns\`) — never inside a ZIP or temporary Downloads folder.
2. Right-click `MegaStat.xlam` → **`Properties`** → tick **`Unblock`** → `OK`.
3. In Excel: `File > Options > Add-ins` → `Manage: Excel Add-ins` → **`Go...`** → **`Browse...`** → select `MegaStat.xlam` → check box → **`OK`**.
4. Confirm **`Add-ins > MegaStat`** appears on the Ribbon, then run Descriptive Statistics, Frequency Distributions, Probability, Confidence Intervals, *t*-tests, Chi-Square, ANOVA, or Correlation/Regression.

## ALWAYS DO Checklist
- **ALWAYS** inspect `Ctrl + P` Print Preview and set **`Print Area`** before exporting wide reports or dashboards to PDF.
- **ALWAYS** **ungroup worksheet tabs immediately** after printing selected grouped sheets (prevents silent overwriting across sheets).
- **ALWAYS** use **Paste Values** inside a no-code data entry transfer macro—never paste live formulas linking back to the form.
- **ALWAYS** save macro-driven workbooks as **`.xlsm`** (Macro-Enabled Workbook) before closing.
- **ALWAYS** unlock *only* input cells (`Ctrl + 1 > Protection`) before enabling Sheet Protection on a data entry form.
- **ALWAYS** store `MegaStat.xlam` in a permanent folder and tick Windows **`Unblock`** before enabling it inside Excel Add-ins.
- **ALWAYS** prefer **Office Scripts** over VBA when automations must run in Excel on the Web or via Power Automate cloud schedules.

## NEVER DO Checklist
- **NEVER** print wide spreadsheets with default Portrait scaling (splits columns awkwardly across 4–6 broken pages).
- **NEVER** forget to **Ungroup Sheets** after printing specific tabs—subsequent typing overwrites every grouped tab silently.
- **NEVER** save a Macro Recorder form as `.xlsx` (permanently strips all recorded macros on save).
- **NEVER** run `MegaStat.xlam` straight from a compressed ZIP archive or temporary folder (causes missing Ribbon menu after restart).
- **NEVER** leave default macro security errors uninvestigated by clicking blindly; verify source trust and add only vetted folders under `Trust Center > Trusted Locations`.

## Verification Steps
1. **Print Test:** Press **`Ctrl + P`** — verify 1-page width fit, zero cut-off columns, repeated headers on multi-page logs, and confirm **no `[Group]` label** appears in Excel's title bar.
2. **Macro Form Test:** Enter 2 test records via the Submit button, confirm both stack as **static values** (not formulas) on the `Database` sheet, form inputs clear cleanly, and file extension is `.xlsm`.
3. **Office Script Test:** Re-run script on a copy of the sheet (`Automate > View Scripts > Run`) and verify deterministic formatting/output.
4. **MegaStat Test:** Close and reopen Excel, confirm `Add-ins > MegaStat` remains visible, and run Descriptive Statistics on a small sample column.

## References
- [20+ Pro Shortcuts, Print Mastery, No-Code Macro Forms, Office Scripts & MegaStat Guide](./references/shortcuts-print-macros-megastat.md)

## Craft & Verification Gate
- **Anti-Slop Craft Bar:** Reject broken multi-page Portrait printouts, lingering `[Group]` tabs, formula-pasting transfer macros, `.xlsx` saves that strip macros, blind "enable all macros" security shortcuts, and uncontextualized raw statistical dumps. Every workflow must be **repeatable, Unicode-safe, print-crisp, and security-sound**.
- **Pre-Delivery Check:** Inspect `Ctrl + P` Print Preview (confirm zero cut-off columns, clean `A4`/`Letter` fit, and no `[Group]` title), verify 2+ macro test records append as static values with `.xlsm` extension intact, re-run Office Scripts cleanly on a copy, and confirm plain-language `p-value`/effect interpretation alongside any MegaStat output.
- **Cross-Skill Handoff:** For end-to-end multi-skill delivery (Excel Forms/Stats → Dashboards → Formal Research/Executive Report → Slide Deck), coordinate through [`../power-skills-studio-orchestrator/SKILL.md`](../power-skills-studio-orchestrator/SKILL.md).
