# Google Slides API & Apps Script Parity (`Sheets → Slides`)

Cross-platform cloud equivalent of **`ppt-excel-linked-charts-and-batch-decks`**: replaces desktop Excel/COM linking with **Google Slides REST API (`presentations.batchUpdate`)** and **Google Apps Script (`SlidesApp` + `SheetsApp`)** — zero Windows dependency, zero `.pptm` macro blocks!

---

## 1. PowerPoint vs. Google Slides Feature Parity Matrix

| Capability | **Microsoft PowerPoint (Desktop / COM)** | **Google Slides (API / Apps Script)** | Caveat / Workaround |
| :--- | :--- | :--- | :--- |
| Live-linked spreadsheet charts | `Use Destination Theme & Link Data` | `createSheetsChart` (`LINKED`) / `chart.refresh()` | Manual refresh click or scheduled `SlidesApp` trigger (never live push!) |
| Template `{{TOKEN}}` replacement | `python-pptx` / `modPowerPointExportBridge.bas` | `replaceAllText` (`batchUpdate` / `SlidesApp`) | Match exact case; never split `{{TOKEN}}` across 2 text runs! |
| Batch `140+` slide generation | `python-pptx` (`~3 s` local) | `presentations.batchUpdate` chunks or `SlidesFromSheets.gs` | **300 write reqs/min/user** API quota + **6-min** Apps Script timeout! |
| Slide transitions (`Morph` / `3D`) | Native `<p159:morph/>` & `.glb` 3D | **NO Morph, NO `.glb` 3D** | Use clean static reveals or exported GIF/MP4 clips |
| Arabic / RTL text shaping | `<a:pPr rtl="1" algn="r"/>` + `<a:cs>` font | Native HarfBuzz shaping in Web UI; API `updateParagraphStyle` | **Must set `direction: "RIGHT_TO_LEFT"` explicitly** + `START`/`END` alignment! |
| Export companion PDF | `ExportAsFixedFormat(ppSaveAsPDF)` | `DriveApp.getFileById(id).getAs('application/pdf')` | Verify fonts (`Noto Sans Arabic` / `Cairo` / `Arial`) before export |
| Share / email output | Outlook COM (draft-first) | `GmailApp.createDraft(...)` (draft-first!) | Always keep drafts for human review before batch sending |

---

## 2. Exact Google Slides REST API `presentations.batchUpdate` Recipes

Endpoint: **`POST https://slides.googleapis.com/v1/presentations/{presentationId}:batchUpdate`**  
Auth: OAuth2 bearer token scope **`https://www.googleapis.com/auth/presentations`** *(read from environment / Secret Manager — never hardcoded!)*.

### A. Replace `{{TOKEN}}` Across All Slides (`replaceAllText`)
```json
{
  "requests": [
    {
      "replaceAllText": {
        "containsText": { "text": "{{REVENUE}}", "matchCase": true },
        "replaceText": "$1,420,500"
      }
    },
    {
      "replaceAllText": {
        "containsText": { "text": "{{PERIOD}}", "matchCase": true },
        "replaceText": "Q4 2026"
      }
    }
  ]
}
```

### B. Replace Placeholder Shape With Linked Google Sheets Chart (`replaceAllShapesWithSheetsChart`)
```json
{
  "requests": [
    {
      "replaceAllShapesWithSheetsChart": {
        "spreadsheetId": "1AbCdEfGhIjKlMnOpQrStUvWxYz",
        "chartId": 123456789,
        "linkingMode": "LINKED",
        "containsText": { "text": "{{CHART_REVENUE}}", "matchCase": true }
      }
    }
  ]
}
```
*(Use `"NOT_LINKED_IMAGE"` instead of `"LINKED"` when emailing external clients who lack access to the underlying Google Sheet!)*

### C. Refresh Existing Linked Sheets Chart (`refreshSheetsChart`)
```json
{
  "requests": [
    {
      "refreshSheetsChart": { "objectId": "SLIDES_CHART_ELEMENT_ID" }
    }
  ]
}
```

### D. Create Blank Slide + Explicit Arabic RTL Paragraph Style (`direction: RIGHT_TO_LEFT`)
```json
{
  "requests": [
    {
      "createSlide": {
        "objectId": "slide_kpi_rtl_01",
        "insertionIndex": 1,
        "slideLayoutReference": { "predefinedLayout": "TITLE_AND_BODY" }
      }
    },
    {
      "updateParagraphStyle": {
        "objectId": "TARGET_TEXTBOX_OBJECT_ID",
        "style": {
          "direction": "RIGHT_TO_LEFT",
          "alignment": "END"
        },
        "textRange": { "type": "ALL" },
        "fields": "direction,alignment"
      }
    }
  ]
}
```

---

## 3. Google Sheets → Google Slides Apps Script Bridge (`templates/google_slides_bridge/SlidesFromSheets.gs`)

Ready-to-paste Apps Script container-bound to Google Sheets:
- **`onOpen()`** adds a custom **`Slides Bridge`** menu (`Generate Decks`, `Refresh Linked Charts`).
- **`generateDecksFromSheet()`** *(for user-supplied existing Google Slides mail-merge files only — new bespoke decks start from a blank 16:9 canvas)* reads config IDs from **`PropertiesService.getScriptProperties()`** (`TEMPLATE_PRES_ID`, `OUTPUT_FOLDER_ID` — **zero hardcoded IDs or tokens!**), copies the user-supplied Slides file per row, replaces every `{{ColumnHeader}}` token, refreshes linked Sheets charts (`chart.refresh()`), optionally exports a companion PDF to Drive, and writes back `SlidesUrl` + `PdfUrl`!
- **`refreshAllLinkedChartsInDeck(presentationId)`** refreshes every `SheetsChart` across all slides safely.
- **`exportPresentationToPdf(presentationId, folderId, fileName)`** exports clean PDF via Drive MIME conversion.

### Setup Steps (Google Sheets)
1. Open target Google Sheet -> **`Extensions > Apps Script`**.
2. Paste **`templates/google_slides_bridge/SlidesFromSheets.gs`** -> **Save**.
3. Go to **`Project Settings > Script Properties`** and add:
   - `TEMPLATE_PRES_ID` (ID from template Slides URL)
   - `OUTPUT_FOLDER_ID` (Drive folder ID for generated decks/PDFs)
   - `EXPORT_PDF` (`"true"` or `"false"`)
4. Sheet tab **`Decks`** row 1 headers: `DeckTitle | REVENUE | PERIOD | MARGIN | OutputSlidesUrl | OutputPdfUrl | Status`.
5. Reload Google Sheet -> **`Slides Bridge > Generate Decks from Sheet`**.

---

## 4. Arabic RTL Shaping & Quotas Checklist
- **Web Fonts Only:** Use **`Noto Sans Arabic`**, **`Cairo`**, or **`IBM Plex Sans Arabic`** inside Google Slides — proprietary Windows-only fonts substitute poorly during PDF export!
- **Never Reverse Arabic Text (`text.split('').reverse()`):** Slides handles Unicode BiDi natively once `direction: "RIGHT_TO_LEFT"` is applied.
- **Keep Mixed Numbers/Tickers Isolated:** Wrap English codes or ratios (`YoY +14.2%`, `Q4 2026`, `SKU-09`) with clean spaces or separate metric KPI cards.
- **Quota & Batching Discipline:**
  - Chunk REST API requests to **`<= 50` requests per `batchUpdate`** call.
  - Keep Apps Script runs under **`6 minutes`** (for `50+` decks, store processed row pointer in `PropertiesService` and resume via a time-driven trigger!).
  - Always guard missing charts (`try/catch`) so 1 deleted source chart never aborts an entire executive batch!
