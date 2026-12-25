# PowerPoint VBA Macros, Security, Events, Excel Bridge & Arabic Unicode

Production cookbook for **macro-enabled PowerPoint (`.pptm` / `.potm` / `.ppam` / `.ppsm`)** — Ribbon/Action setup, Trust Center security, `SlideShowWindow` events, dynamic shape/tag automation, **Excel ↔ PowerPoint VBA bridging**, and **Unicode-safe Arabic/RTL/CJK strings**.

> Cross-references: [`ppt-python-ooxml-and-vba-automation`](../../ppt-python-ooxml-and-vba-automation/SKILL.md) (headless Python/OOXML), [`ppt-ribbon-buttons-and-shortcuts`](../../ppt-ribbon-buttons-and-shortcuts/SKILL.md) (UI click paths), and [`ppt-micro-interactions-and-quiz-vba.md`](./ppt-micro-interactions-and-quiz-vba.md) (tactile UI, progress bars, timers & quiz VBA).

---

## 1. File Formats & Cross-Platform Compatibility

| Extension | Purpose | Supports Macros | Auto-Fires `Auto_Open`? | Strip Before Client Email? |
| :--- | :--- | :---: | :---: | :--- |
| `.pptx` | Standard presentation | No | No | Already clean |
| `.pptm` | Macro-enabled deck | Yes | **No** (manual / Ribbon / Action) | **Yes** (Save As `.pptx`) |
| `.potm` | Macro-enabled template | Yes | No | Deliver `.pptx` outputs |
| `.ppsm` | Macro-enabled Slide Show launcher | Yes | No (`OnSlideShowPageChange` fires!) | Internal kiosk only |
| `.ppam` | PowerPoint Add-in (global tools/events) | Yes | **Yes** (`Auto_Open` / `Auto_Close`) | Distribute signed `.ppam` |

### Platform Matrix
| Feature | Windows Desktop 365 | macOS Desktop 365 | Web / iPad / iOS / Android |
| :--- | :---: | :---: | :---: |
| Standard VBA macros (`.pptm`) | Full | Partial (no ActiveX) | **Unsupported** |
| `OnSlideShowPageChange` | Full | Full | **Unsupported** |
| `customUI14.xml` Ribbon tab | Full | Limited | **Unsupported** |
| `CreateObject("Excel.Application")` | Full | Fails (use AppleScript) | **Unsupported** |
| `ADODB.Stream` (UTF-8 loader) | Full | **Unsupported** (use `ChrW$`) | **Unsupported** |

---

## 2. Developer Tab, Macro Buttons & `customUI14.xml`

### Enable Developer Tab & Open VBE
1. `File > Options > Customize Ribbon` → check **`Developer`** → `OK`.
2. **`Alt + F11`** opens Visual Basic Editor (`VBE`); **`Insert > Module`** adds a standard module.
3. **`Alt + F8`** opens the Macros runner dialog.
4. *(Always add `Option Explicit` at the top of every module — catches typos before runtime!)*

### Assign a Macro to Any Slide Shape (`ppActionRunMacro`)
- **UI path:** Select shape → `Insert > Action > Mouse Click` (or `Mouse Over` on desktop kiosks) → **`Run macro:`** → choose a `Public Sub` from a standard module.
- **Code path (dynamic assignment across slides):**
```vba
Option Explicit

Public Sub BindMacroToShape(ByVal shp As Shape, ByVal macroName As String, _
                            Optional ByVal onHover As Boolean = False)
    Dim evt As PpMouseActivation
    evt = IIf(onHover, ppMouseOver, ppMouseClick)
    With shp.ActionSettings(evt)
        .Action = ppActionRunMacro
        .Run = macroName
        .AnimateAction = True   ' Brief visual click highlight in Slide Show
    End With
End Sub
```

### Quick Access Toolbar (QAT) & Custom Ribbon Tab (`customUI14.xml`)
- **Fast QAT button (no XML):** `File > Options > Quick Access Toolbar` → `Choose commands from: Macros` → select macro → `Add >>` → `Modify...` to pick an icon.
- **Portable Ribbon tab inside `.pptm` / `.ppam`:** Inject `customUI/customUI14.xml` + relationship `http://schemas.microsoft.com/office/2007/relationships/ui/extensibility` in `_rels/.rels` (using Office RibbonX Editor or Python `zipfile`):
```xml
<customUI xmlns="http://schemas.microsoft.com/office/2009/07/customui">
  <ribbon>
    <tabs>
      <tab id="tabStudioTools" label="Studio Macros">
        <group id="grpDeck" label="Deck Tools">
          <button id="btnBrand" label="Apply Brand" size="large"
                  imageMso="ThemeColorsGallery" onAction="Rbx_ApplyBrand"/>
          <button id="btnProgress" label="Sync Progress" size="large"
                  imageMso="ChartInsert" onAction="Rbx_SyncProgress"/>
          <button id="btnExport" label="Export PNG+PDF" size="large"
                  imageMso="ExportToPdf" onAction="Rbx_ExportAll"/>
        </group>
      </tab>
    </tabs>
  </ribbon>
</customUI>
```
```vba
' Matching callback signature REQUIRED for customUI14 buttons:
Public Sub Rbx_ApplyBrand(ByVal control As Object)
    Call BatchUpdateTaggedShapes
End Sub
```

---

## 3. Macro Security, Trust Center & Safe Deployment

1. **Macro Settings (`File > Options > Trust Center > Trust Center Settings > Macro Settings`):**
   - Keep **`Disable VBA macros with notification`** — **never** recommend *Enable VBA macros (not recommended)* globally.
2. **Trusted Locations (`Trust Center > Trusted Locations > Add new location...`):**
   - Whitelist *only* your dedicated local project folder (e.g., `C:\PPT_Automation\`), **not** `Downloads\` or `Desktop\`.
3. **Mark-of-the-Web (MotW) Fix:** Downloaded `.pptm` files show a red blocked banner. Inspect source first, then right-click file → `Properties` → check **`Unblock`** → `OK` (or move to a Trusted Location).
4. **Code Signing:** Use `SelfCert.exe` (included with Office) strictly for personal/local testing, or an enterprise CA certificate for team-wide `.ppam` add-ins.
5. **Security Hygiene Rules:**
   - **Never** pass user-supplied strings to `Shell()`, `CreateObject("WScript.Shell")`, or dynamic `Eval`.
   - **Never** embed API keys, passwords, or private tokens inside VBA source (VBA project passwords are *trivial* to bypass — obfuscation is not security!).
   - Before distributing externally or to mobile users, **`File > Save As > PowerPoint Presentation (*.pptx)`** to strip all VBA cleanly.

---

## 4. `OnSlideShowPageChange` & `WithEvents` Class Module

> **Critical PowerPoint Gotcha:** Unlike Excel (`Workbook_Open`), a standalone `.pptm` does **not** automatically run `Auto_Open` on file open. You have two clean options:
> - **`OnSlideShowPageChange(ByVal SSW As SlideShowWindow)`** in a **standard module** — fires automatically during Slide Show inside `.pptm` / `.ppsm`!
> - **`WithEvents` Class Module (`clsSlideEvents`)** — required for `SlideShowBegin`, `SlideShowEnd`, `PresentationOpen`, etc. Boot it via `Auto_Open` in a **`.ppam` add-in**, or from a `Start` button inside a `.pptm`.

### Standard Module: `OnSlideShowPageChange` (Zero-Setup Slide Show Hook)
```vba
Option Explicit

Public Sub OnSlideShowPageChange(ByVal SSW As SlideShowWindow)
    On Error GoTo ErrHandler
    Dim idx As Long
    Dim total As Long
    idx = SSW.View.CurrentShowPosition
    total = SSW.Presentation.Slides.Count
    ' Update live progress bar or per-slide timer (see micro-interactions ref)
    Call UpdateProgressBar(SSW.View.Slide, idx, total, False)
    Exit Sub
ErrHandler:
    Debug.Print "OnSlideShowPageChange error " & Err.Number & ": " & Err.Description
End Sub
```

### Class Module: Rename to `clsSlideEvents`
```vba
Option Explicit
Public WithEvents App As Application

Private Sub App_SlideShowBegin(ByVal Wn As SlideShowWindow)
    Debug.Print "Slide Show started: " & Wn.Presentation.Name
End Sub

Private Sub App_SlideShowNextSlide(ByVal Wn As SlideShowWindow)
    On Error Resume Next
    Call UpdateProgressBar(Wn.View.Slide, Wn.View.CurrentShowPosition, _
                           Wn.Presentation.Slides.Count, False)
End Sub

Private Sub App_SlideShowEnd(ByVal Pres As Presentation)
    ' Stop any active DoEvents countdown timer immediately!
    gTimerActive = False
    Debug.Print "Slide Show ended: " & Pres.Name
End Sub
```

### Standard Module: `modEventBootstrap`
```vba
Option Explicit
Private mEvents As clsSlideEvents
Public gTimerActive As Boolean

Public Sub StartEvents()
    If mEvents Is Nothing Then
        Set mEvents = New clsSlideEvents
        Set mEvents.App = Application
    End If
End Sub

Public Sub StopEvents()
    gTimerActive = False
    Set mEvents = Nothing
End Sub

' Fires automatically ONLY inside a loaded .ppam add-in:
Public Sub Auto_Open()
    StartEvents
End Sub
```

---

## 5. Error-Safe Blank-Canvas & Dynamic Shape / Tag Automation

PowerPoint lacks Excel's `Application.ScreenUpdating`, and calling `MsgBox` inside automated loops breaks headless runners. Use **`On Error GoTo`**, defensive type checks, and **`Shape.Tags`** (invisible key/value metadata that survives localization & Arabic UI text!).

```vba
Option Explicit

Public Sub BatchUpdateTaggedShapes()
    Dim sld As Slide
    Dim shp As Shape
    Dim updated As Long

    On Error GoTo ErrHandler
    If ActiveWindow Is Nothing Then Exit Sub

    For Each sld In ActivePresentation.Slides
        For Each shp In sld.Shapes
            updated = updated + UpdateShapeRecursive(shp, "ROLE", "ACCENT_BAR", RGB(15, 118, 110))
        Next shp
    Next sld

    Debug.Print "Updated shapes: " & updated
CleanExit:
    Exit Sub
ErrHandler:
    Debug.Print "BatchUpdateTaggedShapes Error " & Err.Number & ": " & Err.Description
    Resume CleanExit
End Sub

Private Function UpdateShapeRecursive(ByVal shp As Shape, ByVal tagKey As String, _
                                      ByVal tagVal As String, ByVal fillRgb As Long) As Long
    Dim child As Shape
    If shp.Type = msoGroup Then
        For Each child In shp.GroupItems
            UpdateShapeRecursive = UpdateShapeRecursive + UpdateShapeRecursive(child, tagKey, tagVal, fillRgb)
        Next child
        Exit Function
    End If

    If shp.Tags(tagKey) = tagVal Then
        shp.Fill.Visible = msoTrue
        shp.Fill.Solid
        shp.Fill.ForeColor.RGB = fillRgb
        UpdateShapeRecursive = 1
    End If
End Function
```

### Safe Text Replacement (Preserves Fonts, Colors & RTL Direction!)
Never wipe runs unnecessarily when only replacing a token inside styled text — use **`TextRange.Replace`** or inspect `HasTextFrame` + `TextFrame2.HasText`:
```vba
Public Sub ReplaceTokenInDeck(ByVal token As String, ByVal newValue As String)
    Dim sld As Slide
    Dim shp As Shape
    For Each sld In ActivePresentation.Slides
        For Each shp In sld.Shapes
            If shp.HasTextFrame Then
                If shp.TextFrame.HasText Then
                    shp.TextFrame.TextRange.Replace FindWhat:=token, _
                        ReplaceWhat:=newValue, MatchCase:=msoFalse, WholeWords:=msoFalse
                End If
            End If
        Next shp
    Next sld
End Sub
```

---

## 6. Excel ↔ PowerPoint Automated Deck VBA Bridge

Use **late binding** (`CreateObject`) so macros never break across Office versions (`15.0` vs. `16.0` missing reference errors!). **Always** release COM objects in `CleanExit` to prevent orphaned `EXCEL.EXE` or `POWERPNT.EXE` processes.

### Direction A: PowerPoint Pulls KPIs from Closed `.xlsx` Workbook
```vba
Option Explicit

Public Sub PullKpisFromExcel(ByVal xlsxPath As String, ByVal sheetName As String)
    Dim xl As Object, wb As Object, ws As Object
    Dim lastRow As Long, r As Long
    Dim sldIdx As Long, shpName As String, valText As String

    On Error GoTo ErrHandler
    If Dir(xlsxPath) = "" Then Err.Raise vbObjectError + 100, , "Excel file not found: " & xlsxPath

    Set xl = CreateObject("Excel.Application")
    xl.Visible = False
    xl.DisplayAlerts = False
    Set wb = xl.Workbooks.Open(Filename:=xlsxPath, ReadOnly:=True, UpdateLinks:=0)
    Set ws = wb.Worksheets(sheetName)

    ' Expected columns: A=SlideIndex, B=ShapeName, C=DisplayValue
    lastRow = ws.Cells(ws.Rows.Count, 1).End(-4162).Row   ' -4162 = xlUp
    For r = 2 To lastRow
        sldIdx = CLng(ws.Cells(r, 1).Value)
        shpName = CStr(ws.Cells(r, 2).Value)
        valText = CStr(ws.Cells(r, 3).Text)
        If sldIdx >= 1 And sldIdx <= ActivePresentation.Slides.Count Then
            ActivePresentation.Slides(sldIdx).Shapes(shpName).TextFrame.TextRange.Text = valText
        End If
    Next r

CleanExit:
    On Error Resume Next
    If Not wb Is Nothing Then wb.Close SaveChanges:=False
    If Not xl Is Nothing Then xl.Quit
    Set ws = Nothing: Set wb = Nothing: Set xl = Nothing
    Exit Sub
ErrHandler:
    Debug.Print "PullKpisFromExcel Error " & Err.Number & ": " & Err.Description
    Resume CleanExit
End Sub
```

### Direction B: Excel Builds a Blank-Canvas 16:9 PowerPoint Deck Programmatically
*(Run from Excel — creates a fresh 16:9 blank canvas with Brand DNA tokens instead of cloning a `templatePath` file! Open an existing `.pptx` ONLY when the user explicitly supplies one to update.)*
```vba
Option Explicit

Public Sub ExportRangeToBlankPpt(ByVal outPptxPath As String, ByVal rngAddress As String, _
                                 Optional ByVal bgRgb As Long = 16317691) ' #F8FAF8 Brand DNA token
    Dim ppt As Object, pres As Object, sld As Object
    Dim pasted As Object

    On Error GoTo ErrHandler
    Set ppt = CreateObject("PowerPoint.Application")
    ' Blank 16:9 canvas (960 x 540 pt = 13.333" x 7.5") — zero template cloning
    Set pres = ppt.Presentations.Add(WithWindow:=0)  ' msoFalse
    pres.PageSetup.SlideWidth = 960
    pres.PageSetup.SlideHeight = 540
    Set sld = pres.Slides.Add(1, 12)                 ' 12 = ppLayoutBlank
    sld.FollowMasterBackground = 0                   ' msoFalse
    sld.Background.Fill.Solid
    sld.Background.Fill.ForeColor.RGB = bgRgb

    ActiveSheet.Range(rngAddress).CopyPicture Appearance:=1, Format:=2  ' xlScreen, xlPicture
    Set pasted = sld.Shapes.Paste(1)
    pasted.Left = 48: pasted.Top = 120

    pres.SaveCopyAs outPptxPath   ' Clean .pptx output (no macros!)

CleanExit:
    On Error Resume Next
    Application.CutCopyMode = False
    If Not pres Is Nothing Then pres.Close
    If Not ppt Is Nothing Then ppt.Quit
    Set pasted = Nothing: Set sld = Nothing: Set pres = Nothing: Set ppt = Nothing
    Exit Sub
ErrHandler:
    Debug.Print "ExportRangeToBlankPpt Error " & Err.Number & ": " & Err.Description
    Resume CleanExit
End Sub
```

---

## 7. Unicode-Safe Arabic, RTL & CJK VBA (`ChrW$` & `ADODB.Stream`)

> **Why Pasting Arabic into VBE Fails:** Windows VBE stores code modules in the system **ANSI codepage** (often Windows-1252). Pasting raw Arabic directly into `Sub ... End Sub` corrupts letters into `????` on non-Arabic machines!

### Safe Pattern A: `ChrW$` Builder (100% Cross-Machine & macOS-Safe)
Store codepoints as hex/decimal integers — ASCII-only VBA source that never corrupts!
```vba
Option Explicit

Public Function FromCodePoints(ParamArray codes() As Variant) As String
    Dim i As Long
    Dim buf As String
    For i = LBound(codes) To UBound(codes)
        buf = buf & ChrW$(CLng(codes(i)))
    Next i
    FromCodePoints = buf
End Function

Public Sub ApplyRtlArabicText(ByVal shp As Shape, ByVal unicodeText As String, _
                              Optional ByVal fontName As String = "Dubai", _
                              Optional ByVal sizePt As Single = 20)
    ' Logical Unicode order ONLY — NEVER reverse strings with StrReverse()!
    With shp.TextFrame.TextRange
        .Text = unicodeText
        .ParagraphFormat.TextDirection = ppDirectionRightToLeft
        .ParagraphFormat.Alignment = ppAlignRight
        With .Font
            .Name = fontName
            .NameComplexScript = fontName
            .Size = sizePt
        End With
    End With
End Sub

' Example: Arabic word "مرحبا" (U+0645 U+0631 U+062D U+0628 U+0627)
Public Sub DemoArabicGreeting()
    Dim msg As String
    msg = FromCodePoints(&H645, &H631, &H62D, &H628, &H627)
    Call ApplyRtlArabicText(ActivePresentation.Slides(1).Shapes("lblTitle"), msg, "Dubai", 28)
End Sub
```

### Safe Pattern B: Load UTF-8 Localization File via `ADODB.Stream` (Windows)
Keep Arabic/Japanese/French UI copy in an external UTF-8 `.txt` (`key=value`) file beside the `.pptm` — zero `ChrW$` typing for long copy!
```vba
Public Function ReadUtf8File(ByVal filePath As String) As String
    Dim stm As Object
    Set stm = CreateObject("ADODB.Stream")
    stm.Type = 2               ' adTypeText
    stm.Charset = "utf-8"
    stm.Open
    stm.LoadFromFile filePath
    ReadUtf8File = stm.ReadText(-1)  ' adReadAll
    stm.Close
    Set stm = Nothing
End Function
```
*(Remember: `ADODB.Stream` is Windows-only; for CJK fonts, also set `.Font.NameFarEast = "Meiryo"` or `"Microsoft YaHei"` alongside `.Name` and `.NameComplexScript`.)*

---

## 8. Verification & Official References
- Check VBE **`Debug > Compile VBAProject`** (zero errors!) before saving.
- Verify **Task Manager** has zero leftover `EXCEL.EXE` / `POWERPNT.EXE` after COM bridge runs.
- Keep `Shape.Name` and `Shape.Tags` strictly ASCII so code works on Arabic, English, French, and Japanese Office installs alike.
- Test `Shift + F5` from first slide through `SlideShowEnd` — confirm `gTimerActive` resets and all shapes restore cleanly.
- **Official Microsoft Learn Docs:**
  - `ParagraphFormat.TextDirection`: https://learn.microsoft.com/en-us/office/vba/api/powerpoint.paragraphformat.textdirection
  - `Font.NameComplexScript`: https://learn.microsoft.com/en-us/office/vba/api/powerpoint.font.namecomplexscript
  - `SlideShowWindow` & `View`: https://learn.microsoft.com/en-us/office/vba/api/powerpoint.slideshowwindow
  - `PpActionType` (`ppActionRunMacro`): https://learn.microsoft.com/en-us/office/vba/api/powerpoint.ppactiontype
