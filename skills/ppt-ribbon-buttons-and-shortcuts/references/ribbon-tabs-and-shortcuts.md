# PowerPoint Ribbon Tabs, Contextual Tools, Task Panes & 42 Shortcuts

> **Document Format:** Every command uses `Tab > Group > Command` in official English Microsoft 365 PowerPoint Desktop (Windows) terminology alongside its **Expected Visual Result**.

---

## 1. Main Ribbon Tabs

### 1.1 Home
| Group | Command Path | Expected Visual Result & Use |
| :--- | :--- | :--- |
| Clipboard | `Cut / Copy / Paste / Format Painter` | Double-click `Format Painter` to stamp styling onto multiple consecutive objects |
| Slides | `New Slide` (`Ctrl+M`) | Inserts a slide inheriting the active `Slide Master` layout |
| Slides | `Layout / Reset / Section` | Switches layouts, snaps drifted placeholders back, groups chapters for **`Section Zoom`** |
| Font | `Font / Size / B / I / U / S / Text Shadow / Character Spacing` | Full typographic hierarchy; expand `Character Spacing` (`AV`) for editorial subtitles |
| Paragraph | `Bullets / Numbering / Text Direction / Align / Columns / Line Spacing / Convert to SmartArt` | Clean alignment, multi-column text flow, and instant bullet-to-SmartArt conversion |
| Drawing | `Shapes / Arrange / Quick Styles / Shape Fill / Shape Outline / Shape Effects` | Fast shape creation and direct access to **`Eyedropper`** |
| Editing | `Find / Replace / Select (Selection Pane)` | Opens `Selection Pane` (`Alt+F10`) to rename (`!!object`), hide, and reorder layers |

### 1.2 Insert
| Group | Command Path | Expected Visual Result & Use |
| :--- | :--- | :--- |
| Slides | `New Slide / Reuse Slides` | Pulls slides from external `.pptx` decks with destination-theme matching |
| Tables | `Table` | Inserts editable styled tables or embedded worksheet ranges |
| Images | `Pictures (This Device / Stock / Online) / Screenshot / Photo Album` | High-resolution imagery and instant photo decks |
| Illustrations | `Shapes / Icons / 3D Models / SmartArt / Chart` | Editable SVG icons, rotatable `.glb/.glTF` 3D objects, native editable charts |
| Links | **`Zoom`** (`Summary Zoom`, `Section Zoom`, `Slide Zoom`) | Live clickable thumbnail hubs for non-linear Prezi-style zooms |
| Links | **`Link (Hyperlink)`** / **`Action`** | Jumps to slides/URLs, runs sounds/macros on `Mouse Click` or `Mouse Over` |
| Comments | `Comment` | Threaded review pins anchored to shapes or slides |
| Text | `Text Box / Header & Footer / WordArt / Date & Time / Slide Number / Object` | Freeform text, dynamic slide numbers, embedded documents |
| Symbols | `Equation / Symbol` | Formatted mathematical notation and special glyphs |
| Media | `Video / Audio / Screen Recording` | Embedded media and audio **Bookmarks** for seamless loop triggers |

### 1.3 Design
| Group | Command Path | Expected Visual Result & Use |
| :--- | :--- | :--- |
| Themes | `Themes` | Applies unified `.thmx` palette, fonts, and effects globally |
| Variants | `Variants (Colors / Fonts / Effects / Background Styles)` | Opens `Customize Colors` / `Customize Fonts` for instant global rebranding |
| Customize | `Slide Size` (`Standard 4:3` / `Widescreen 16:9` / `Custom`) | Standard modern canvas: **`13.333" × 7.5"`** (`16:9`) |
| Customize | **`Format Background`** | Solid, Gradient, **Picture from Clipboard** (Glassmorphism), `Hide Background Graphics` |
| Designer | `Designer (Design Ideas)` | Smart layout suggestions in Microsoft 365 |

### 1.4 Transitions
| Group | Command Path | Expected Visual Result & Use |
| :--- | :--- | :--- |
| Transition to This Slide | `None / Morph / Fade / Push / Wipe / Split / Reveal` | Controls motion entering the current slide |
| Transition to This Slide | **`Effect Options`** | In **Morph**: `Objects`, `Words`, or `Characters` |
| Timing | `Sound / Duration / Apply To All` | Recommended Morph speed: `0.60–1.20 s` snappy UI; `1.50–2.50 s` cinematic |
| Timing | `Advance Slide (On Mouse Click / After)` | Uncheck `On Mouse Click` + `After: 00:00.00` for Infinite Zoom or locked quizzes |

### 1.5 Animations
| Group | Command Path | Expected Visual Result & Use |
| :--- | :--- | :--- |
| Animation | `Entrance / Emphasis / Exit / Motion Paths / 3D` | `3D` unlocks `Arrive`, `Turntable`, `Swing`, `Jump & Turn`, `Leave` on `.glb` models |
| Animation | **`Effect Options`** | Direction, axis, `By Series/Category`, `Smooth Start/End`, `Bounce End`, `After animation` |
| Advanced | **`Add Animation`** | Stacks multiple effects on the same object without overwriting prior animations |
| Advanced | **`Animation Pane`** | Timeline panel showing order, overlap, duration, delay, and triggers |
| Advanced | **`Trigger`** (`On Click of` / `On Bookmark`) | Powers clickable quizzes, sidebars, spin wheels, and looping audio bookmarks |
| Advanced | `Animation Painter` | Copies full animation stack + timing; double-click to keep active |
| Timing | `Start / Duration / Delay / Reorder Animation` | Waterfall stagger spacing (`0.05–0.25 s`) |

### 1.6 Slide Show, Record, Review & View
- **Slide Show:** `From Beginning` (`F5`), `From Current Slide` (`Shift+F5`), `Custom Slide Show`, `Set Up Slide Show` (`Browsed at a kiosk` / `Loop continuously`), `Hide Slide`, `Rehearse Timings`, `Use Presenter View`.
- **Record:** `From Current Slide / From Beginning`, `Cameo` (live camera frame morphable as a shape), `Screenshot`, `Screen Recording`, `Save as Show (.ppsx)`, `Export to Video (.mp4)` (1080p/4K).
- **Review:** `Spelling`, `Thesaurus`, **`Check Accessibility`** (alt text, contrast, reading order), `Translate / Language` (`en-US`), `Comments`, `Compare / Accept / Reject`.
- **View:** `Normal`, `Outline View`, **`Slide Sorter`**, `Notes Page`, `Reading View`, **`Slide Master`**, `Handout / Notes Master`, `Ruler / Gridlines / Guides`, `Color / Grayscale / Black and White`, `Macros` (`Alt+F8`).

---

## 2. Contextual Tabs

### 2.1 `Slide Master` (`View > Slide Master`)
- `Insert Slide Master / Insert Layout / Delete / Rename / Preserve`
- `Master Layout` — preserves Title, Text, Date, Footer, Slide Number
- `Insert Placeholder` — `Content`, `Text`, `Picture`, `Chart`, `Table`, `SmartArt`, `Media`
- `Edit Theme` — `Colors`, `Fonts`, `Effects`, `Background Styles`
- `Close Master View`

### 2.2 `Shape Format` — **`Merge Shapes`**
*(Desktop PowerPoint — select 2+ shapes holding `Shift` or `Ctrl`.)*

| Operator | Expected Visual Result | Selection Order Rule |
| :--- | :--- | :--- |
| **`Union`** | Single merged outline with zero interior borders | Inherits formatting of the **1st** shape |
| **`Combine`** | Merges shapes while cutting out the overlapping zone | Punch-out windows & Text Masking |
| **`Fragment`** | Slices all intersections into independent shapes | Custom infographics & segmented badges |
| **`Intersect`** | Keeps only the shared overlapping region | Shaped picture placeholders & glass lenses |
| **`Subtract`** | Cuts 2nd shape out of 1st shape | **Base shape FIRST, cutter SECOND** |

Other key groups: `Edit Shape > Edit Points`, **`Eyedropper`**, `Align / Distribute Horizontally / Vertically`, `Group` (`Ctrl+G`), `Selection Pane` (`Alt+F10`).

### 2.3 `Picture Format`
- **`Remove Background`:** Auto-masks background in magenta; refine with `Mark Areas to Keep / Remove` → `Keep Changes`.
- **`Corrections / Color / Artistic Effects / Transparency`:** Native `0%–95%` picture opacity directly from the Ribbon.
- **`Crop`:** `Crop to Shape`, `Aspect Ratio`, `Fill`, `Fit`.
- **`Compress Pictures`:** Shrinks `.pptx` file size for sharing (Screen / Web / Print HD).

### 2.4 `3D Model Format`
- **`3D Model Views`:** Preset angles (Front, Top, Isometric, Back) for clean axis-aligned Morph transitions.
- **`Pan & Zoom`:** Zooms/pans model *inside* its bounding box.
- **`Reset 3D Model`:** Restores original orientation and/or size.
- **`Scenes`:** Switches baked animation clips on animated `.glb` models (`Ctrl+Tab` cycle, `Spacebar` play/pause).

---

## 3. Critical Task Panes
1. **`Selection Pane` (`Alt+F10`):** Z-order stacking, eye toggle, renaming (`!!name` for Morph; `Btn_X` for Triggers).
2. **`Animation Pane`:** Visual timeline; double-click bar → `Effect Options` (`Smooth Start/End`, `Bounce End`, `After animation`) & `Timing` (`Repeat`, `Rewind`, `Triggers`).
3. **`Format Shape / Background`:** Solid/Gradient/`Slide background fill`, Outer & Inside Shadows, `Soft Edges`, `3-D Format` (`Bevel`, `Depth`, `Material`, `Lighting`), and `3-D Rotation` (`X/Y/Z`, `Perspective`).

---

## 4. 42 Essential Keyboard Shortcuts (Windows)

### Authoring & Navigation
| Shortcut | Action | Expected Visual Result |
| :--- | :--- | :--- |
| `Ctrl+N` / `Ctrl+O` / `Ctrl+S` | New / Open / Save | Creates, opens, or saves the presentation |
| `Ctrl+M` | Insert new slide | Adds a new slide inheriting current layout |
| `Ctrl+Shift+D` | Duplicate selected slide | Exact slide clone (when thumbnail pane focused) |
| `Ctrl+D` | Duplicate object | Creates duplicate preserving last offset |
| `Ctrl+Z` / `Ctrl+Y` | Undo / Redo | Steps backward/forward in edit history |
| `Ctrl+C` / `Ctrl+X` / `Ctrl+V` | Copy / Cut / Paste | Standard clipboard operations |
| `Ctrl+Shift+C` / `Ctrl+Shift+V` | Copy / Paste formatting | Copies fill, border, shadow, and font styles only |
| `Ctrl+A` | Select all | Selects all objects on slide (or all slides in Sorter) |
| `Ctrl+K` | Insert hyperlink | Opens internal/external Link dialog |
| `Ctrl+G` / `Ctrl+Shift+G` | Group / Ungroup | Locks or releases multi-part objects |
| `Ctrl+Shift+]` / `Ctrl+Shift+[` | Bring to Front / Send to Back | Jumps object to extreme Z-order position |
| `Ctrl+]` / `Ctrl+[` | Bring Forward / Send Backward | Shifts object one step in Z-order |
| `Alt+F10` | Toggle Selection Pane | Shows or hides layer naming & visibility pane |
| `Shift+F9` / `Alt+F9` | Toggle Gridlines / Guides | Shows or hides alignment grid & smart guides |
| `Shift+Arrow` | Resize shape slightly | Increments height/width smoothly |
| `Ctrl+Arrow` | Nudge pixel-by-pixel | Precision micro-alignment |
| `Ctrl+Drag` | Duplicate while dragging | Drops copy at pointer destination |
| `Shift+Drag` | Constrain axis or ratio | Locks horizontal/vertical drag or aspect ratio |
| `Ctrl+Shift+Drag` | Duplicate along straight axis | Rapid evenly aligned grid duplication |
| `Alt+F8` / `Alt+F11` | Macros dialog / VBA Editor | Opens Macro runner or Visual Basic IDE |
| `Alt+4` | Open Format Shape pane | Fast jump straight to fill, shadow & 3D controls |
| `F4` | Repeat last formatting action | Rapidly stamps fills, alignments, or styles across grids |
| `Alt+Left` / `Alt+Right` | Rotate object incrementally | Precision stepping for wheels, gauges & radial dividers |
| `Home > Replace > Replace Fonts` | Global font swap | Replaces an old font family across every slide in 1 click |
| `View > Guides` (right-click) | `Add Vertical / Horizontal Guide` | Locks exact margin & column alignment guides |
| `Right-click > New > Microsoft PowerPoint Presentation` | Quick-create in folder | Saves `.pptx` directly inside target project directory |

### Version Fixes, Productivity Add-ins & Platform Shortcuts
- **PowerPoint 2010 `Merge Shapes` Missing Fix:** `File > Options > Customize Ribbon` → create a custom group on `Home` → add `Union`, `Combine`, `Fragment`, `Intersect`, `Subtract` from **`Commands Not in the Ribbon`** / **`All Commands`**.
- **Close Panes for Canvas Space:** Close **`Selection Pane`** and **`Format Picture`** before opening **`Animation Pane`** so overlapping layers stay clear while adjusting timelines.
- **File & Canvas Hygiene:** `File > Info > Protect Presentation > Encrypt with Password` · `Design > Slide Size > Custom` → **`Ensure Fit`** when shrinking `16:9` → `A4` (*never* `Maximize` — clips text!) · Full HD canvas: **`67.73 × 38.10 cm`** · `Pin` frequent files on Start/Recent screen.
- **Picture AI Erase (M365 Copilot):** `Picture Format > Edit Picture > Erase` → brush unwanted object → `Erase > Save`.
- **Pro Power-User Add-ins:** **`BrightSlide`** (`1.5 cm` outer safe margins, `12`-column layout guides) · **`Slideroom`** (`Corporate Design Check`, `Replace Color`, `Replace Text`).
- **Companion Live Shortcuts:** **`PowerPoint.new`** (browser quick-start) · **Gamma Present Mode:** `Ctrl+Enter` present, `Esc` exit, **`S`** Spotlight (`Up/Down`), **`E`** live Edit.
- **Bilingual UI Tip:** When following tutorials across Arabic/English PowerPoint UIs, keep canonical English Ribbon paths anchored alongside localized tab names so shortcut mappings never break.

### Text Formatting & Slide Show Delivery
| Shortcut | Action | Expected Visual Result |
| :--- | :--- | :--- |
| `Ctrl+B` / `Ctrl+I` / `Ctrl+U` | Bold / Italic / Underline | Toggles character emphasis |
| `Ctrl+T` | Open Font dialog | Opens full character spacing & effects options |
| `Ctrl+Shift+>` / `Ctrl+Shift+<` | Increase / Decrease font size | Steps font size up or down cleanly |
| `Ctrl+L` / `Ctrl+E` / `Ctrl+R` / `Ctrl+J` | Align Left / Center / Right / Justify | Sets paragraph horizontal alignment |
| `Shift+F3` | Cycle letter case | Switches UPPER / lower / Title Case |
| `F5` / `Shift+F5` | Start from Beginning / Current Slide | Launches full-screen Slide Show |
| `Page Down` / `Space` / `Enter` | Next animation / slide | Advances timeline step |
| `Page Up` / `Backspace` | Previous animation / slide | Rewinds timeline step |
| `<N> + Enter` | Jump directly to slide N | Skips straight to target slide number |
| `B` / `.` — `W` / `,` | Toggle Black / White screen | Pauses visual focus cleanly back to speaker |
| `Ctrl+P` / `Ctrl+L` / `Ctrl+A` / `E` | Pen / Laser / Arrow / Erase ink | Live annotation controls during Slide Show |
| `Esc` | End show / exit Lock Drawing Mode | Exits full-screen show or sticky drawing tool |

---

## 5. Official Microsoft Support References
- [Morph transition: Tips and tricks](https://support.microsoft.com/en-us/office/morph-transition-tips-and-tricks-bc7f48ff-f152-4ee8-9081-d3121788024f)
- [Use Zoom for PowerPoint](https://support.microsoft.com/en-us/office/use-zoom-for-powerpoint-to-bring-your-presentation-to-life-9d6c12ad-f7ea-47cf-a1fb-b1b792978935)
- [Remove the background of a picture](https://support.microsoft.com/en-us/office/remove-the-background-of-a-picture-in-office-cc6168df-fdf0-4b4e-b22f-d2b09f43af8f)
- [Crop a picture to fit in a shape](https://support.microsoft.com/en-us/office/crop-a-picture-to-fit-in-a-shape-85484869-7bf1-41ce-b8fb-b73752abd69c)
- [Draw a picture by combining and merging shapes](https://support.microsoft.com/en-us/office/draw-a-picture-by-combining-and-merging-shapes-64935455-1208-4f8b-b22c-a2c0e062b938)
- [Get creative with 3D models](https://support.microsoft.com/office/get-creative-with-3d-models-b4923a10-f0ae-4ab6-b258-ba5e13d2a45d)
- [3D animation effects in PowerPoint](https://support.microsoft.com/office/3d-animation-effects-in-powerpoint-744319d6-5cfa-4ebf-8461-8d070bdaff96)
- [Keyboard shortcuts to create presentations](https://support.microsoft.com/en-us/office/use-keyboard-shortcuts-to-create-powerpoint-presentations-ebb3d20e-dcd4-444f-a38e-bb5c6ed180f4)
- [Keyboard shortcuts to deliver presentations](https://support.microsoft.com/en-us/office/use-keyboard-shortcuts-to-deliver-powerpoint-presentations-1524ffce-bd2a-45f4-9a7f-f18b992b93a0)

---

<!-- ARCHIVED_FULL_SKILL_DETAILS_V7 -->
## Quick Reference Appendix (Archived Verbatim from `SKILL.md`)

# PowerPoint Ribbon Buttons, Panes & Shortcuts

Navigate Microsoft 365 PowerPoint Desktop (Windows) accurately using official English Ribbon paths, task-pane workflows, and 42 productivity shortcuts.

---

## When to Use This Skill
- Looking up the exact `Tab > Group > Command` click path for any Ribbon button or contextual tab.
- Organizing crowded, multi-layer slides inside **Selection Pane** (`Alt+F10`).
- Drawing repeated connectors or nodes with **Lock Drawing Mode**.
- Guiding audience reading pace on bulleted slides via **Bullet Dimming**.
- Accelerating slide authoring, alignment, formatting, and live presentation delivery with keyboard shortcuts.

---

## Reference Guide
- [Complete Ribbon Tabs, Contextual Tools, Panes & 42 Shortcuts](./ribbon-tabs-and-shortcuts.md) — Every main tab (`Home`–`View`), contextual tabs (`Slide Master`, `Shape Format`, `Picture Format`, `3D Model Format`), `Merge Shapes` matrix, task panes, bullet dimming recipe, and 42 Windows shortcuts with expected visual results.
- See also the hub-wide guide: `../../../docs/guides/COMPLETE_RIBBON_BUTTONS_REFERENCE.md` (if referencing the full cross-application guide).

---

## Core Productivity Workflows
1. **Layer Hygiene (`Selection Pane`):** Press `Alt+F10` (`Home > Editing > Select > Selection Pane`). Rename objects descriptively (`Card_BG`, `Btn_Next`, `!!hero`), drag to reorder Z-stacking (top = frontmost), and toggle the **Eye icon** to hide/unhide elements safely while editing underneath.
2. **Repeated Shape Placement (`Lock Drawing Mode`):** Right-click any shape or line inside `Insert > Shapes` → **`Lock Drawing Mode`**. Draw multiple nodes/connectors consecutively without re-selecting. Press **`Esc`** to exit.
3. **Clean External Paste:** Paste copied text using **`Keep Text Only`** so foreign fonts and web styles never pollute your Slide Master theme.
4. **Progressive Bullet Dimming:** Select a bullet box (or body placeholder in Slide Master) → apply `Animations > Fade` → `Animation Pane` → `Effect Options`:
   - **Effect tab:** `After animation` → muted light gray.
   - **Text Animation tab:** `Group text` → `By 1st Level Paragraphs`.
   - **Expected Visual Result:** Each click reveals the active bullet in full contrast while automatically dimming the prior bullet to gray so audiences never read ahead.

---

## Quick Shortcut Essentials
| Action | Shortcut | Expected Visual Result |
| :--- | :--- | :--- |
| New slide / Duplicate object | `Ctrl+M` / `Ctrl+D` | Instant new slide or offset duplicate |
| Duplicate slide (thumbnail pane) | `Ctrl+Shift+D` | Exact slide clone ready for Morph |
| Copy / Paste formatting | `Ctrl+Shift+C` / `Ctrl+Shift+V` | Transfers style without touching text |
| Toggle Selection Pane | `Alt+F10` | Opens/closes Z-order & naming pane |
| Group / Ungroup | `Ctrl+G` / `Ctrl+Shift+G` | Locks multi-part icons & shapes together |
| Duplicate along straight axis | `Ctrl+Shift+Drag` | Perfectly aligned grid duplication |
| Insert Hyperlink | `Ctrl+K` | Opens internal/external link dialog |
| Present from start / current slide | `F5` / `Shift+F5` | Launches Slide Show immediately |
| Black / White pause screen | `B` / `W` | Focuses room back on speaker |

---

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** express click paths using exact official Microsoft English commands (`Tab > Group > Command`) when writing SOPs or guides.
- **ALWAYS** rename shapes descriptively inside `Selection Pane` (`Alt+F10`) before setting up Morph or Animation Triggers.
- **ALWAYS** hide reference or editable backup text boxes via the **Eye icon** instead of deleting them.
- **ALWAYS** use `Keep Text Only` when pasting copy from browsers, PDFs, or emails.
- **ALWAYS** check `Review > Check Accessibility` and set proofing language (`en-US`) before shipping.

### NEVER DO
- **NEVER** click `Bring Forward` dozens of times when dragging layers inside `Selection Pane` takes one motion.
- **NEVER** stay trapped in `Lock Drawing Mode`—press `Esc` as soon as placement completes.
- **NEVER** forget `Alt+F10` hides/shows the Selection Pane instantly on crowded slides.
- **NEVER** skip checking `Grayscale` view (`View > Grayscale`) when slides will also be printed in black and white.

---

## Protocol & Verification Gate

Follow [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) for multilingual execution, 2-round intake (Fast-Track skip + Pre-Build Brief), and Anti-AI-Slop rules.

- **Intake focus:** Confirm (1) friction point (command lookup, `Selection Pane` layers, bullet dimming, team SOP), (2) edition/OS (M365 Win, 2021/2019, macOS `Cmd`, Web), (3) Office UI & slide language/script, (4) deck complexity + B&W print needs, (5) click-path SOP vs. printable table vs. accessibility/proofing audit.
- **UI & locale hygiene:** Anchor canonical English `Tab > Group > Command` paths (+ localized label if requested); note RTL pane mirroring (`Home > Paragraph > Right-to-Left`), regional shortcuts (e.g., German `Ctrl+M` / non-US brackets), `Review > Language > Set Proofing Language` BCP-47 tags, and inline code around shortcuts for BiDi safety.
- **Verify:** Zero invented Ribbon commands/shortcuts, exact OS modifier keys (`Ctrl`/`Alt` vs `Cmd`/`Option`), `Keep Text Only`, `Review > Check Accessibility`, and `View > Grayscale` checks included when relevant; never advise `byChar` Morph for cursive scripts. Handoff via [`powerpoint-studio-orchestrator`](../../powerpoint-studio-orchestrator/SKILL.md).
