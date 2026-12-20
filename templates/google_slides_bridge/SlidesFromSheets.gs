/**
 * SlidesFromSheets.gs — Google Sheets -> Google Slides Batch Bridge
 * Part of powerpoint-agent-skills (cross-platform Google Workspace parity).
 *
 * Zero hardcoded secrets or document IDs! Configure via:
 *   Extensions > Apps Script > Project Settings > Script Properties:
 *     - TEMPLATE_PRES_ID  : Google Slides template presentation ID
 *     - OUTPUT_FOLDER_ID  : Destination Google Drive folder ID
 *     - SOURCE_SHEET_NAME : Optional sheet tab name (default: "Decks")
 *     - EXPORT_PDF        : Optional "true" or "false" (default: "true")
 *
 * Expected sheet columns (row 1 headers):
 *   Any {{HEADER}} token columns (e.g. DeckTitle, REVENUE, PERIOD, MARGIN)
 *   plus optional output columns: OutputSlidesUrl, OutputPdfUrl, Status
 */

function onOpen() {
  SpreadsheetApp.getUi()
    .createMenu("Slides Bridge")
    .addItem("Generate Decks from Sheet", "generateDecksFromSheet")
    .addItem("Refresh Template Linked Charts", "refreshTemplateLinkedCharts")
    .addToUi();
}

function generateDecksFromSheet() {
  var props = PropertiesService.getScriptProperties();
  var templateId = props.getProperty("TEMPLATE_PRES_ID");
  var folderId = props.getProperty("OUTPUT_FOLDER_ID");
  var sheetName = props.getProperty("SOURCE_SHEET_NAME") || "Decks";
  var exportPdf = String(props.getProperty("EXPORT_PDF") || "true").toLowerCase() === "true";

  if (!templateId || !folderId) {
    throw new Error("Missing Script Properties: TEMPLATE_PRES_ID and OUTPUT_FOLDER_ID are required.");
  }

  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var sheet = ss.getSheetByName(sheetName);
  if (!sheet) {
    throw new Error("Sheet tab not found: " + sheetName);
  }

  var values = sheet.getDataRange().getDisplayValues();
  if (values.length < 2) {
    return { generated: 0, message: "No data rows found." };
  }

  var headers = values[0].map(function (h) { return String(h).trim(); });
  var titleCol = headers.indexOf("DeckTitle");
  var urlCol = ensureOutputColumn_(sheet, headers, "OutputSlidesUrl");
  var pdfCol = ensureOutputColumn_(sheet, headers, "OutputPdfUrl");
  var statusCol = ensureOutputColumn_(sheet, headers, "Status");

  var templateFile = DriveApp.getFileById(templateId);
  var outFolder = DriveApp.getFolderById(folderId);
  var generatedCount = 0;

  for (var r = 1; r < values.length; r++) {
    var row = values[r];
    var statusVal = String(row[statusCol] || "").trim().toUpperCase();
    if (statusVal === "DONE" || statusVal === "SKIP") {
      continue;
    }

    var deckName = (titleCol >= 0 && row[titleCol])
      ? sanitizeFileName_(row[titleCol])
      : "Deck_Row_" + (r + 1);

    try {
      var copyFile = templateFile.makeCopy(deckName, outFolder);
      var presId = copyFile.getId();
      var pres = SlidesApp.openById(presId);

      // Replace every {{Header}} token across all slides safely
      for (var c = 0; c < headers.length; c++) {
        var hdr = headers[c];
        if (!hdr || hdr === "OutputSlidesUrl" || hdr === "OutputPdfUrl" || hdr === "Status") {
          continue;
        }
        var token = "{{" + hdr + "}}";
        var cellText = (c < row.length) ? String(row[c]) : "";
        pres.replaceAllText(token, cellText, true);
      }

      // Refresh any linked Google Sheets charts embedded inside template
      refreshAllLinkedChartsInPresentation_(pres);
      pres.saveAndClose();

      sheet.getRange(r + 1, urlCol + 1).setValue(copyFile.getUrl());

      if (exportPdf) {
        var pdfUrl = exportPresentationToPdf(presId, folderId, deckName);
        sheet.getRange(r + 1, pdfCol + 1).setValue(pdfUrl);
      }

      sheet.getRange(r + 1, statusCol + 1).setValue("DONE");
      generatedCount++;
    } catch (err) {
      sheet.getRange(r + 1, statusCol + 1).setValue("ERROR: " + String(err.message || err).slice(0, 120));
    }
  }

  return { generated: generatedCount };
}

function refreshTemplateLinkedCharts() {
  var templateId = PropertiesService.getScriptProperties().getProperty("TEMPLATE_PRES_ID");
  if (!templateId) {
    throw new Error("Missing Script Property: TEMPLATE_PRES_ID.");
  }
  return refreshAllLinkedChartsInDeck(templateId);
}

function refreshAllLinkedChartsInDeck(presentationId) {
  var pres = SlidesApp.openById(presentationId);
  var refreshed = refreshAllLinkedChartsInPresentation_(pres);
  pres.saveAndClose();
  return { refreshedCharts: refreshed };
}

function refreshAllLinkedChartsInPresentation_(pres) {
  var slides = pres.getSlides();
  var count = 0;
  for (var i = 0; i < slides.length; i++) {
    var charts = slides[i].getSheetsCharts();
    for (var j = 0; j < charts.length; j++) {
      try {
        charts[j].refresh();
        count++;
      } catch (err) {
        // Keep batch running if a single source chart was unlinked or deleted
        Logger.log("Chart refresh skipped on slide " + (i + 1) + ": " + err);
      }
    }
  }
  return count;
}

function exportPresentationToPdf(presentationId, folderId, fileName) {
  var file = DriveApp.getFileById(presentationId);
  var pdfBlob = file.getAs("application/pdf").setName(sanitizeFileName_(fileName) + ".pdf");
  var folder = DriveApp.getFolderById(folderId);
  var created = folder.createFile(pdfBlob);
  return created.getUrl();
}

function ensureOutputColumn_(sheet, headers, colName) {
  var idx = headers.indexOf(colName);
  if (idx >= 0) {
    return idx;
  }
  idx = headers.length;
  headers.push(colName);
  sheet.getRange(1, idx + 1).setValue(colName);
  return idx;
}

function sanitizeFileName_(raw) {
  var s = String(raw || "Deck").trim();
  s = s.replace(/[\\/:*?"<>|]+/g, "_");
  return s.length > 120 ? s.slice(0, 120) : s;
}
