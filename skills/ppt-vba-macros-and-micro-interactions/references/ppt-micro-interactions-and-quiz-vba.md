# PowerPoint Micro-Interactions, Progress Bars, Timers & Quiz VBA

Unified playbook combining **subtle UI micro-interactions** (native no-code + VBA state shifts), **live progress indicators**, **countdown timers**, and a complete **VBA interactive quiz & leaderboard engine** (`modQuizEngine`).

> Cross-references: [`ppt-motion-paths-and-looping-animations`](../../ppt-motion-paths-and-looping-animations/SKILL.md) (easing math & Audio Bookmark loops), [`ppt-slide-zoom-and-website-navigation`](../../ppt-slide-zoom-and-website-navigation/SKILL.md) (Hover Zoom & sidebars), [`ppt-interactive-quizzes-and-assessment`](../../ppt-interactive-quizzes-and-assessment/SKILL.md) (no-code trigger quizzes), and [`ppt-vba-macros-and-events.md`](./ppt-vba-macros-and-events.md) (security, `WithEvents` & `ChrW$`).

---

## 1. Micro-Interaction Design System & Timing Budget

Every interactive control follows one crisp state machine: **`Idle → Hover → Press → Active / Disabled → Feedback`**.

| Micro-Interaction | Target Timing | Mechanism | Works on Touch / Web? |
| :--- | :---: | :--- | :---: |
| **Tactile Button Press (`90%`)** | `100 ms` (`Auto-reverse`) | `Emphasis > Grow/Shrink 90%`, `Smooth Start/End` | Click only (Web/Desktop) |
| **Hover Card Elevate / Tint** | `180–250 ms` | `Action > Mouse Over` + `Morph` (`!!Card`), OR VBA `ppMouseOver` | **Desktop mouse only** |
| **Toggle Pill / Tab Slide** | `200–300 ms` | `Morph` (`0.25 s`) or `Motion Path: Line` + `Wipe` | Yes (native) |
| **Mechanical Alert Vibration** | `100 ms` loop | `Emphasis > Teeter/Shake`, `0.10 s`, `Repeat: Until End` | Desktop/Web |
| **Status / Answer Feedback** | `150–250 ms` | Color shift + **Icon (`✔`/`✘`) + Label** + optional sound | Yes (native/VBA) |
| **Subtle Audio Bookmark Loop** | Cycle + `2.0 s` rest | Silent `.wav` + `Loop until Stopped` + `Bookmark 1` | Desktop/Web |
| **Slide Progress Bar Update** | `0–250 ms` | Native `Morph` bar OR VBA `OnSlideShowPageChange` | Native: Yes · VBA: Win/Mac |
| **Ken Burns Ambient Drift** | `5.0–8.0 s` | `Grow/Shrink 110%`, `Smooth End`, `With Previous` | Yes (native) |

### Accessibility & Craft Guardrails
- **Never color-only feedback:** Always pair Green/Red states with a crisp icon (`ChrW(&H2714)` / `ChrW(&H2718)`), bold label, or border style (`>= 4.5:1` WCAG AA contrast).
- **Executive restraint:** Never use `0.10 s` vibration or `Bounce End` on financial data bars — reserve tactile bounce strictly for buttons, quizzes, and game UIs.
- **Invisible Hit Zones:** Place a `100%` transparent **Solid Fill** rectangle (`No Outline`, `>= 44 px` / `1.2 cm` tall) over grouped `Icon + Text` buttons for reliable hit-testing.

---

## 2. Native Micro-Interactions (Zero VBA — Safe Everywhere)

1. **Tactile `90%` Key-Click Feedback:**
   - Select button → `Animations > Add Animation > Emphasis > Grow/Shrink` → `Size: 90%`, `Duration: 0.10 s`, `Smooth Start: 0.05 s`, `Smooth End: 0.05 s`, **`Auto-reverse: Checked`** → `Trigger > On Click of: [Btn_Name]`.
2. **Mouse-Over Hover Zoom (Desktop Kiosks Only):**
   - Duplicate hub slide per card, prefix hovered cards with **`!!`** (`!!Card1`, `!!Card2`), enlarge hovered card (`106%`) + crisp shadow, set `Transitions > Morph (0.25–0.40 s)`.
   - Place `100%` transparent hover overlay → `Insert > Action > Mouse Over > Hyperlink to: Slide N`.
   - **Mandatory reset:** Background frame behind active card → `Mouse Over > Hyperlink to: Slide 1`. Always provide a `Mouse Click` copy for iPad/mobile audiences!
3. **Zero-VBA Native Progress Bar (Two Clean Methods):**
   - **Method A (`Morph` Track):** Draw a slim `4–6 pt` track rectangle (`prog_track`) and filled bar (`!!prog_fill`) at `y = 0` or bottom edge. Duplicate across `N` slides setting `width = (slide_i / N) * track_width`. Apply `Morph (0.35 s)`.
   - **Method B (RTL Mirror):** For Arabic/Hebrew decks, anchor `!!prog_fill` flush to the **right** edge (`x_rtl = SlideWidth - bar_width`) so progress sweeps right→left naturally!
4. **Subtle Audio/Visual Click Cue:**
   - In `Insert > Action` check **`Play sound:`** with a soft `<150 ms` `.wav` click (`Other Sound...` — avoid built-in *Bomb* or *Cash Register* in corporate decks!). For repeating ambient loops, use the **Audio Bookmark Hack** (silent `.wav` duration = sequence + rest pause, `Hide During Show`, `Loop until Stopped`, `Trigger > On Bookmark 1`).

---

## 3. Live VBA Progress Bar & Non-Blocking Countdown Timer

### Live Progress Bar (Auto-Syncs Across Any Number of Slides, LTR or RTL!)
Name the background trough **`prog_track`** and fill bar **`prog_fill`** (and optional **`lblProgress`** text box) on each slide — or copy from a Slide Master layout guide. Wired automatically by `OnSlideShowPageChange` (see `ppt-vba-macros-and-events.md` §4)!

```vba
Option Explicit

Public Sub UpdateProgressBar(ByVal sld As Slide, ByVal currentPos As Long, _
                             ByVal totalSlides As Long, ByVal isRtl As Boolean)
    Dim track As Shape, fillBar As Shape, lbl As Shape
    Dim pct As Double, targetW As Single

    On Error Resume Next
    Set track = sld.Shapes("prog_track")
    Set fillBar = sld.Shapes("prog_fill")
    Set lbl = sld.Shapes("lblProgress")
    On Error GoTo 0

    If track Is Nothing Or fillBar Is Nothing Or totalSlides <= 0 Then Exit Sub

    pct = currentPos / CDbl(totalSlides)
    If pct < 0# Then pct = 0#
    If pct > 1# Then pct = 1#

    targetW = CSng(track.Width * pct)
    If targetW < 2 Then targetW = 2   ' Keep thin start sliver visible

    fillBar.Width = targetW
    If isRtl Then
        ' Right-to-left anchor for Arabic/Hebrew decks
        fillBar.Left = (track.Left + track.Width) - targetW
    Else
        fillBar.Left = track.Left
    End If

    If Not lbl Is Nothing Then
        lbl.TextFrame.TextRange.Text = currentPos & " / " & totalSlides
    End If
End Sub
```

### Non-Blocking Countdown Timer (`Timer` + `DoEvents` — Safe Cancel!)
Name three shapes on the quiz/workshop slide: **`lblTimer`** (clock text), **`timer_track`**, and **`timer_fill`**. Call `StartCountdown` from a Start button (`ppActionRunMacro`); call `StopCountdown` from Pause/Reset or `App_SlideShowEnd`. *(Reuses `Public gTimerActive As Boolean` declared in `modEventBootstrap` — omit duplicate declaration when both modules coexist!)*

```vba
Option Explicit

Public Sub StartCountdown(ByVal shp As Shape)
    ' Reads seconds from shape tag "SECONDS" (default 30)
    Dim sld As Slide
    Dim totalSec As Double, endTime As Double, remSec As Double
    Dim lastShown As Long
    Dim lbl As Shape, track As Shape, bar As Shape

    If SlideShowWindows.Count = 0 Then Exit Sub
    Set sld = SlideShowWindows(1).View.Slide

    totalSec = Val(shp.Tags("SECONDS"))
    If totalSec <= 0 Then totalSec = 30

    On Error Resume Next
    Set lbl = sld.Shapes("lblTimer")
    Set track = sld.Shapes("timer_track")
    Set bar = sld.Shapes("timer_fill")
    On Error GoTo 0

    gTimerActive = True
    lastShown = -1
    endTime = Timer + totalSec

    Do While gTimerActive
        If SlideShowWindows.Count = 0 Then Exit Do
        remSec = endTime - Timer
        If remSec < 0 Then remSec = 0

        ' Handle midnight rollover safely (Timer resets at 86400 s)
        If remSec > totalSec + 5 Then endTime = endTime - 86400#: remSec = endTime - Timer

        If CLng(remSec) <> lastShown Then
            lastShown = CLng(remSec)
            If Not lbl Is Nothing Then
                lbl.TextFrame.TextRange.Text = Format$(Int(lastShown \ 60), "00") & ":" & _
                                               Format$(lastShown Mod 60, "00")
                ' Accessible warning: color + exclamation cue at <= 10s
                If lastShown <= 10 Then
                    lbl.TextFrame.TextRange.Font.Color.RGB = RGB(185, 28, 28)
                    lbl.TextFrame.TextRange.Text = lbl.TextFrame.TextRange.Text & " !"
                Else
                    lbl.TextFrame.TextRange.Font.Color.RGB = RGB(15, 23, 42)
                End If
            End If
        End If

        If Not track Is Nothing And Not bar Is Nothing Then
            bar.Width = CSng(track.Width * (remSec / totalSec))
        End If

        If remSec <= 0 Then
            gTimerActive = False
            Beep   ' Subtle native audio cue
            Exit Do
        End If
        DoEvents
    Loop
End Sub

Public Sub StopCountdown(ByVal shp As Shape)
    gTimerActive = False
End Sub
```

---

## 4. Complete VBA Interactive Quiz, Scoring & Leaderboard Engine (`modQuizEngine`)

Uses **`Shape.Tags`** (`IS_CORRECT = "1"` / `"0"`) and **`Slide.Tags`** (`ANSWERED = "1"`) — completely immune to translated text, Arabic strings, or accidental double-clicks!

### Setup Checklist (Per Question Slide)
1. Answer buttons (A–D): add tag **`IS_CORRECT`** = `"1"` on the winning button, `"0"` on distractors (via helper `TagAnswerButton` below). Bind `Insert > Action > Mouse Click > Run Macro: SubmitQuizAnswer`.
2. Add shapes named: **`lblScore`**, **`lblFeedback`**, and **`Btn_Next`** (hidden via `Btn_Next.Visible = msoFalse` on init!).
3. Add a **`Start / Reset`** button wired to **`StartQuizSession`**.

```vba
Option Explicit

Public gScore As Long
Public gStreak As Long
Public gTotalAnswered As Long
Public gPlayerName As String
Public gStartTimer As Double

' Helper: call once in edit mode to mark an answer shape cleanly
Public Sub TagAnswerButton(ByVal slideIdx As Long, ByVal shapeName As String, ByVal isCorrect As Boolean)
    Dim shp As Shape
    Set shp = ActivePresentation.Slides(slideIdx).Shapes(shapeName)
    shp.Tags.Add "IS_CORRECT", IIf(isCorrect, "1", "0")
    With shp.ActionSettings(ppMouseClick)
        .Action = ppActionRunMacro
        .Run = "SubmitQuizAnswer"
        .AnimateAction = True
    End With
End Sub

Public Sub StartQuizSession(ByVal shp As Shape)
    Dim sld As Slide, s As Shape
    gScore = 0: gStreak = 0: gTotalAnswered = 0
    gStartTimer = Timer
    gPlayerName = Trim$(InputBox("Participant name (ASCII or local):", "Quiz Start", "Player"))
    If gPlayerName = "" Then gPlayerName = "Player"

    For Each sld In ActivePresentation.Slides
        sld.Tags.Add "ANSWERED", "0"
        For Each s In sld.Shapes
            If s.Tags("IS_CORRECT") <> "" Then
                s.Fill.ForeColor.RGB = RGB(241, 245, 249)   ' Slate neutral reset
                s.Line.ForeColor.RGB = RGB(203, 213, 225)
            End If
        Next s
        On Error Resume Next
        sld.Shapes("Btn_Next").Visible = msoFalse
        sld.Shapes("lblFeedback").TextFrame.TextRange.Text = ""
        On Error GoTo 0
    Next sld
    UpdateScoreLabels
    If SlideShowWindows.Count > 0 Then SlideShowWindows(1).View.Next
End Sub

Public Sub SubmitQuizAnswer(ByVal clickedShp As Shape)
    Dim sld As Slide
    Dim isRight As Boolean
    Dim mark As String

    Set sld = clickedShp.Parent
    If sld.Tags("ANSWERED") = "1" Then Exit Sub   ' Anti-double-score guard!

    isRight = (clickedShp.Tags("IS_CORRECT") = "1")
    sld.Tags.Add "ANSWERED", "1"
    gTotalAnswered = gTotalAnswered + 1

    If isRight Then
        gScore = gScore + 10
        gStreak = gStreak + 1
        mark = ChrW$(&H2714) & " Correct! (+10)"
        clickedShp.Fill.ForeColor.RGB = RGB(22, 163, 74)    ' Green + checkmark
        clickedShp.TextFrame.TextRange.Font.Color.RGB = RGB(255, 255, 255)
    Else
        gStreak = 0
        mark = ChrW$(&H2718) & " Try reviewing this topic"
        clickedShp.Fill.ForeColor.RGB = RGB(220, 38, 38)    ' Red + cross
        clickedShp.TextFrame.TextRange.Font.Color.RGB = RGB(255, 255, 255)
    End If

    On Error Resume Next
    sld.Shapes("lblFeedback").TextFrame.TextRange.Text = mark
    sld.Shapes("Btn_Next").Visible = msoTrue
    On Error GoTo 0

    UpdateScoreLabels
End Sub

Private Sub UpdateScoreLabels()
    Dim sld As Slide
    For Each sld In ActivePresentation.Slides
        On Error Resume Next
        sld.Shapes("lblScore").TextFrame.TextRange.Text = "Score: " & gScore & _
            "  |  Streak: " & gStreak
        On Error GoTo 0
    Next sld
End Sub

' Save attempt to Presentation.Tags + optional CSV next to the .pptm
Public Sub RecordLeaderboardAndShow(ByVal shp As Shape)
    Dim elapsed As Long, raw As String, entry As String, outCsv As String
    Dim ff As Integer

    elapsed = CLng(IIf(Timer >= gStartTimer, Timer - gStartTimer, (86400# - gStartTimer) + Timer))
    entry = Replace(gPlayerName, "|", " ") & "|" & gScore & "|" & elapsed
    raw = ActivePresentation.Tags("LEADERBOARD")
    If Len(raw) > 0 Then
        ActivePresentation.Tags.Add "LEADERBOARD", raw & vbLf & entry
    Else
        ActivePresentation.Tags.Add "LEADERBOARD", entry
    End If

    ' Persist UTF-8-friendly ASCII CSV log if saved locally
    If ActivePresentation.Path <> "" Then
        outCsv = ActivePresentation.Path & "\quiz_leaderboard.csv"
        ff = FreeFile
        Open outCsv For Append As #ff
        Print #ff, """" & Replace(gPlayerName, """", """""") & """," & gScore & "," & elapsed & "," & Now
        Close #ff
    End If

    ' Requires a slide whose Slide.Name = "SlideLeaderboard" with shape "lblLeaderboard"
    Dim lbSlide As Slide
    On Error Resume Next
    Set lbSlide = ActivePresentation.Slides("SlideLeaderboard")
    On Error GoTo 0
    If Not lbSlide Is Nothing Then RenderTopLeaderboard lbSlide
End Sub

Private Sub RenderTopLeaderboard(ByVal sld As Slide)
    Dim lines() As String, names() As String, scores() As Long, secs() As Long
    Dim i As Long, j As Long, n As Long, parts() As String
    Dim tmpS As String, tmpN As Long, tmpT As Long, board As String

    If Len(ActivePresentation.Tags("LEADERBOARD")) = 0 Then Exit Sub
    lines = Split(ActivePresentation.Tags("LEADERBOARD"), vbLf)
    n = UBound(lines) + 1
    ReDim names(1 To n): ReDim scores(1 To n): ReDim secs(1 To n)

    For i = 1 To n
        parts = Split(lines(i - 1), "|")
        If UBound(parts) >= 2 Then
            names(i) = parts(0): scores(i) = CLng(parts(1)): secs(i) = CLng(parts(2))
        End If
    Next i

    ' Simple bubble sort: highest Score first, fastest Time breaks ties
    For i = 1 To n - 1
        For j = i + 1 To n
            If scores(j) > scores(i) Or (scores(j) = scores(i) And secs(j) < secs(i)) Then
                tmpS = names(i): names(i) = names(j): names(j) = tmpS
                tmpN = scores(i): scores(i) = scores(j): scores(j) = tmpN
                tmpT = secs(i): secs(i) = secs(j): secs(j) = tmpT
            End If
        Next j
    Next i

    For i = 1 To IIf(n < 5, n, 5)
        board = board & i & ". " & names(i) & " — " & scores(i) & " pts (" & secs(i) & "s)" & vbCrLf
    Next i
    sld.Shapes("lblLeaderboard").TextFrame.TextRange.Text = board
End Sub
```

---

## 5. Single-Macro Tactile State Switcher (Hover & Toggle Pills)

PowerPoint automatically passes the **clicked or hovered `Shape`** as the first parameter to any `ppActionRunMacro` sub — build pill tabs, accordion groups, and rating bars **without duplicating slides**!

```vba
Option Explicit

Public Sub SelectTabPill(ByVal activePill As Shape)
    Dim sld As Slide, s As Shape
    Dim activeBg As Long, idleBg As Long

    Set sld = activePill.Parent
    activeBg = RGB(15, 118, 110)    ' Teal accent
    idleBg = RGB(241, 245, 249)     ' Light neutral

    For Each s In sld.Shapes
        If s.Tags("TAB_GROUP") = activePill.Tags("TAB_GROUP") And _
           s.Tags("TAB_GROUP") <> "" Then
            s.Fill.ForeColor.RGB = idleBg
            s.TextFrame.TextRange.Font.Color.RGB = RGB(30, 41, 59)
            s.Shadow.Visible = msoFalse
        End If
    Next s

    activePill.Fill.ForeColor.RGB = activeBg
    activePill.TextFrame.TextRange.Font.Color.RGB = RGB(255, 255, 255)
    activePill.Shadow.Visible = msoTrue

    ' Optional linked panel reveal (match panel name to tag "TARGET_PANEL")
    For Each s In sld.Shapes
        If s.Tags("PANEL_GROUP") = activePill.Tags("TAB_GROUP") And _
           s.Tags("PANEL_GROUP") <> "" Then
            s.Visible = (s.Name = activePill.Tags("TARGET_PANEL"))
        End If
    Next s
End Sub
```

---

## 6. Verification Checklist (Mandatory Before Delivery)
1. **Compile:** VBE `Debug > Compile VBAProject` returns zero errors.
2. **Slide Show Torture Test (`Shift + F5`):** Double-click answer buttons (must NOT double-score!), click empty background (`On Mouse Click` disabled), press `Esc` mid-countdown (verify `gTimerActive` stops and zero UI freeze).
3. **Accessibility:** Confirm every Green/Red feedback state pairs an icon (`✔` / `✘`) + text label (`>= 4.5:1`).
4. **RTL Check:** Confirm `isRtl = True` anchors `prog_fill` to right edge (`fillBar.Left = track.Left + track.Width - targetW`), text uses `ppDirectionRightToLeft` + `NameComplexScript`, zero reversed strings.
5. **Delivery Hygiene:** Keep `.pptm` strictly for desktop Windows/Mac interactive runs; export a clean **`.pptx` / PDF** version for mobile, web, and email distribution.
