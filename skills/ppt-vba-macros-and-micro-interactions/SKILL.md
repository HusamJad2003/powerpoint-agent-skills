---
name: ppt-vba-macros-and-micro-interactions
description: PowerPoint VBA (.pptm), events, Excel bridge, Arabic ChrW, micro-interactions, progress bars.
---

# PowerPoint VBA Macros & Micro-Interactions

Desktop **`.pptm` VBA**, `SlideShowWindow` events, **Excel ↔ PPT bridge**, Arabic `ChrW$`, **quiz scoring**, and tactile **micro-interactions**.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md)

## When to Use
- `.pptm`/`.potm`/`.ppam` macros (`Alt+F11`), `Ribbon`/QAT/`customUI14.xml`, `ppActionRunMacro`, `OnSlideShowPageChange`, `WithEvents`, Excel ↔ PPT bridges.
- Micro-interactions: `90%` press, hover zoom, `0.10 s` vibration, pill toggles, progress bars, timers, `modQuizEngine`.

## Safety & Multilingual Guards
- **Security:** Trusted Locations (`Disable with notification`), never *Enable all*; strip to `.pptx` before email/mobile.
- **Events & COM:** `.pptm` lacks `Workbook_Open` (only `.ppam` fires `Auto_Open`). Release `CreateObject("Excel.Application")` in `CleanExit` (`Close`, `Quit`, `Nothing`).
- **Platform & a11y:** Zero VBA on Web/iPad/mobile; `Mouse Over` = desktop only. Pair color + icon/label (`>= 4.5:1`); `80–300 ms` micro-timings.
- **Arabic/RTL:** Use `ChrW$`/`ADODB.Stream` (never raw VBE Arabic), `ppDirectionRightToLeft`, `NameComplexScript`, ASCII `Tag` IDs, RTL progress bars; never reverse strings.

## Full References
- [ppt-vba-macros-and-events.md](./references/ppt-vba-macros-and-events.md) — `.pptm`, Trust Center, `customUI14`, `WithEvents`, Excel bridge, `ChrW$`.
- [ppt-micro-interactions-and-quiz-vba.md](./references/ppt-micro-interactions-and-quiz-vba.md) — Timing, press/hover, progress bars, timers, `modQuizEngine`.
