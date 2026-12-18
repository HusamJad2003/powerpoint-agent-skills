# Complete Ribbon Buttons, Panes & Shortcuts Reference — PowerPoint & Power BI

> **Source Basis:** Verified against official Microsoft documentation (`support.microsoft.com` and `learn.microsoft.com`) for modern Microsoft 365 PowerPoint Desktop and Power BI Desktop (Windows).
> **Click-Path Convention:** `Tab > Group > Button`.
> **Purpose:** A button-by-button operational encyclopedia documenting **where each control lives, what it does, its keyboard shortcut, and the expected visual or analytical result**.

---

## Table of Contents

- [Part 1: Microsoft PowerPoint — Core Ribbon Tabs (9 Tabs)](#part-1-microsoft-powerpoint--core-ribbon-tabs)
- [Part 2: Microsoft PowerPoint — Contextual Tabs & Critical Task Panes](#part-2-microsoft-powerpoint--contextual-tabs--critical-task-panes)
- [Part 3: Microsoft PowerPoint — Keyboard Shortcuts (44+ Shortcuts)](#part-3-microsoft-powerpoint--keyboard-shortcuts)
- [Part 4: Microsoft Power BI Desktop — Core Ribbon Tabs (5 Tabs)](#part-4-microsoft-power-bi-desktop--core-ribbon-tabs)
- [Part 5: Power Query Editor, Star Schema & Interactive UX](#part-5-power-query-editor-star-schema--interactive-ux)
- [Part 6: Quick DAX Function Cookbook, AI Visuals & PBIP/TMDL](#part-6-quick-dax-function-cookbook-ai-visuals--pbiptmdl)
- [Part 7: Quick-Result Matrix — Which Button to Click](#part-7-quick-result-matrix--which-button-to-click)
- [Official Microsoft References](#official-microsoft-references)

---

## Part 1: Microsoft PowerPoint — Core Ribbon Tabs

### 1.1 Home
| Group | Button | Shortcut | Function & Expected Visual Result |
|---|---|---|---|
| Clipboard | Cut / Copy / Paste | `Ctrl+X` / `C` / `V` | Moves or duplicates objects and text with options to paste formatting or paste as picture |
| Clipboard | **Format Painter** | `Ctrl+Shift+C` / `V` | Single-click copies style to one target; **double-click** locks it across multiple targets until you press `Esc` |
| Slides | New Slide | `Ctrl+M` | Adds a slide inheriting layouts and theme colors directly from `Slide Master` |
| Slides | Layout / Reset | — | Switches layout without deleting content; `Reset` snaps elements back to their exact Slide Master coordinates |
| Slides | **Section** | — | Organizes decks into collapsible logical sections that link automatically with **`Section Zoom`** |
| Font | Font / Size / B / I / U / S | `Ctrl+B` / `I` / `U` | Controls typographic hierarchy; recommended pairings include `Segoe UI`, `Inter`, or `Aptos` for executive clarity |
| Font | Text Shadow (`S`) / Character Spacing (`AV`) | — | Subtle shadow improves title contrast over imagery; `Expanded` letter spacing gives headings a cinematic editorial look |
| Paragraph | Bullets / Numbering / Columns / Line Spacing | — | Shapes scannability; use `1.15–1.3` line spacing for executive body paragraphs |
| Paragraph | **Text Direction / Paragraph Alignment** | — | Ensures punctuation, parentheses, and mixed-direction strings render in the proper reading order (`LTR` or `RTL` when localizing) |
| Paragraph | Align Text / Convert to SmartArt | — | Aligns text top/middle/bottom inside shapes or turns bullet lists into instant structured diagrams |
| Drawing | Shapes / Arrange / Quick Styles | — | Inserts core geometry, opens grouping and alignment commands, and applies preset styles |
| Drawing | Shape Fill / Outline / Effects | — | Controls fill colors, transparency, shadows, glow, soft edges, and quick access to the **Eyedropper** |
| Editing | Find / Replace / **Select > Selection Pane** | `Alt+F10` | Opens the **Selection Pane** to manage Z-order layers and rename shapes with **`!!name`** to force Morph object matching |

### 1.2 Insert
| Group | Button | Function & Expected Visual Result |
|---|---|---|
| Slides | New Slide / Reuse Slides | Imports slides from another `.pptx` file with an optional `Keep source formatting` toggle |
| Tables | Table | Inserts a formatted native table or an embedded Excel spreadsheet for live data |
| Images | Pictures (This Device / Stock / Online) | Places high-resolution photography without lossy re-compression |
| Images | Screenshot / Photo Album | Captures a region from any open window or generates a photo album deck automatically |
| Illustrations | Shapes / **Icons** | Adds crisp vector shapes and SVG icons that can be recolored or broken apart (`Convert to Shape`) |
| Illustrations | **3D Models** | Embeds `.glb / .glTF / .fbx / .obj` assets rotatable 360° and animated with native 3D animations |
| Illustrations | SmartArt / Chart | Builds structured diagrams or Excel-linked charts supporting granular `By Series` / `By Category` animation |
| Links | **Zoom** (`Summary`, `Section`, `Slide Zoom`) | Builds non-linear Prezi-style navigation hubs; smoothly zooms into target slides with optional `Return to Zoom` |
| Links | **Link (Hyperlink)** | Shortcut `Ctrl+K`: links any shape or text run to another slide, URL, email, or external file |
| Links | **Action** (`Mouse Click` / `Mouse Over`) | Turns any shape into an app-like control (for example, jump on hover to build **Hover Zoom**, play audio, or launch a macro) |
| Comments | Comment | Attaches review feedback pinned directly to a slide element |
| Text | Text Box / Header & Footer / WordArt / Date & Time / Slide Number / Object | Adds freeform text boxes and dynamic slide numbering synced with `Slide Master` |
| Symbols | Equation / Symbol | Inserts formatted mathematical equations or UI symbols (`->`, `✓`, `×`) |
| Media | Video / Audio / Screen Recording | Embeds background media or audio tracks with **Audio Bookmarks** for looping and synchronized triggers |

### 1.3 Design
| Group | Button | Function & Expected Visual Result |
|---|---|---|
| Themes | Themes | Applies a unified `.thmx` package (colors, fonts, and effects) across every slide at once |
| Variants | Variants (`Colors`, `Fonts`, `Effects`, `Background Styles`) | Updates the global palette or font pairing and refreshes hundreds of shapes in one second |
| Customize | **Slide Size** | Selects `Widescreen 16:9` (`13.333" × 7.5"`), `Standard 4:3`, or custom poster/social dimensions |
| Customize | **Format Background** | Opens background styling for solid fill, gradients, images/textures, patterns, and `Hide background graphics` |
| Designer | Designer (Design Ideas) | Generates AI-assisted layout suggestions in Microsoft 365 |

### 1.4 Transitions
| Group | Button | Function & Expected Visual Result |
|---|---|---|
| Transition to This Slide | **Morph** | Interpolates position, size, rotation, opacity, color, and crop smoothly between the previous and current slide |
| Transition to This Slide | Gallery (`None`, `Fade`, `Push`, `Wipe`, `Split`, `Reveal`, ...) | Standard lightweight transitions when object-to-object matching is not needed |
| Transition to This Slide | **Effect Options** | In **Morph**, choose matching mode: **`Objects`**, **`Words`**, or **`Characters`** (for anagrams and kinetic typography) |
| Timing | Sound / **Duration** / Apply To All | Controls transition speed; the sweet spot for Morph is **`0.60s – 1.20s`** (cinematic without dragging) |
| Timing | Advance Slide (`On Mouse Click` / `After`) | Drives automated lobby kiosks, title sequences, or looping showcase decks |

### 1.5 Animations
| Group | Button | Function & Expected Visual Result |
|---|---|---|
| Animation | Entrance / Emphasis / Exit / Motion Paths | Adds a single effect per click; to stack multiple effects on one object, always use **`Add Animation`** instead of replacing from the gallery |
| Animation | **3D Animations** | Appears automatically when a 3D model is selected: **`Arrive`**, **`Turntable`**, **`Swing`**, **`Jump & Turn`**, **`Leave`** |
| Animation | **Effect Options** | Configures direction, axis, intensity, or chart staging (`By Series` / `By Category`); dialog options expose **`Smooth Start` / `Smooth End` / `Bounce End`** |
| Advanced Animation | **Add Animation** | Stacks multiple effects on the same object (e.g., `Fly In` -> `Spin` -> `Fade Out`) without overwriting prior animations |
| Advanced Animation | **Animation Pane** | Opens the full slide timeline for sub-second overlap, bounce, and delay choreography |
| Advanced Animation | **Trigger** (`On Click of` / `On Bookmark`) | Powers interactive quizzes, games, modals, and collapsible sidebars; holds playback until a target shape is clicked or an audio bookmark fires |
| Advanced Animation | Animation Painter | Copies every animation, timing, and delay from one object to another in a single click |
| Timing | Start / **Duration** / **Delay** / Reorder | Combines `With Previous` with staggered delays (`0.05s, 0.10s, 0.15s, ...`) for executive **Waterfall Choreography** |

### 1.6 Slide Show
| Group | Button | Function & Expected Visual Result |
|---|---|---|
| Start Slide Show | From Beginning (`F5`) / From Current (`Shift+F5`) | Launches full-screen presentation with all transitions and animations active |
| Start Slide Show | Custom Slide Show | Creates tailored subsets inside the same `.pptx` (e.g., 5-minute executive summary vs. 30-minute deep dive) |
| Set Up | **Set Up Slide Show** (`Kiosk` / `Loop`) | **`Browsed at a kiosk (full screen)`** blocks accidental click-advance and forces users through interactive buttons only |
| Set Up | Hide Slide / Rehearse Timings / Record | Keeps backup `Q&A` slides ready in the deck without interrupting the main sequence |
| Monitors | Use Presenter View | Displays speaker notes, timer, and next-slide preview exclusively on the presenter monitor |

### 1.7 Record
| Group | Button | Function & Expected Visual Result |
|---|---|---|
| Record | From Current Slide / From Beginning | Records narration, webcam feed, and digital ink with preserved slide timings |
| Record | **Cameo** / Screenshot / Screen Recording | Embeds live camera video inside a circular or hexagonal frame that **animates with Morph** across slides |
| Save | Save as Show (`.ppsx`) / **Export to Video (`.mp4`)** | Exports `1080p / 4K` MP4 output while keeping all 3D and Morph animations intact |

### 1.8 Review
| Group | Button | Function & Expected Visual Result |
|---|---|---|
| Proofing | Spelling / Thesaurus | Catches spelling and phrasing issues before delivery |
| Accessibility | **Check Accessibility** | Flags low contrast, missing `Alt Text`, and incorrect screen-reader reading order |
| Language | Translate / Language | Locks proofing language (`en-US`, `en-GB`, etc.) per text run or box |
| Comments | New Comment / Show Comments | Manages threaded team review notes |
| Compare | Compare / Accept / Reject | Diffs two deck versions and merges approved revisions safely |

### 1.9 View
| Group | Button | Function & Expected Visual Result |
|---|---|---|
| Presentation Views | Normal / Outline / Slide Sorter / Notes / Reading | Switches rapidly between editing, sequencing, and presentation review modes |
| Master Views | **Slide Master** / Handout / Notes Master | Centralizes logos, footers, page numbers, theme colors, and layouts across the entire deck |
| Show | **Ruler / Gridlines / Guides / Notes** | Enforces pixel-accurate alignment and consistent margin/column grids |
| Zoom | Zoom / Fit to Window | Adjusts canvas magnification |
| Color/Grayscale | Color / Grayscale / Black & White | Audits print legibility and contrast without color |
| Window / Macros | New Window / Arrange All / **Macros (`Alt+F8`)** | Edits two slides side by side or runs VBA automation macros |

---

## Part 2: Microsoft PowerPoint — Contextual Tabs & Critical Task Panes

### 2.1 Slide Master
*(Path: `View > Slide Master`)*
- **Edit Master:** `Insert Slide Master`, `Insert Layout`, `Rename`, or `Preserve`.
- **Master Layout:** Toggles Title, Footer, Date, and Slide Number placeholders.
- **Insert Placeholder:** (`Content`, `Text`, `Picture`, `Chart`, `Table`, `SmartArt`, `Media`, `Online Image`) — essential for **custom-shaped picture placeholders** (e.g., circles, hexagons, or silhouettes that auto-crop any dropped photo).
- **Edit Theme:** Sets `Colors`, `Fonts`, `Effects`, and `Background Styles` globally.
- **Close Master View:** Returns to normal slide editing.

### 2.2 Shape Format & Merge Shapes Secrets
*(Visible when one or more shapes are selected)*

#### `Merge Shapes` Operations (multi-select 2+ shapes with `Ctrl` — desktop only):
| Command | Exact Visual Result | Critical Selection-Order Rule |
|---|---|---|
| **Union** | Fuses shapes into one continuous silhouette with no interior seams | Inherits fill/outline from the **first selected** shape |
| **Combine** | Joins shapes while **punching out overlapping regions** as transparent holes | Ideal for cutouts, stencils, and see-through title windows |
| **Fragment** | Slices every region along intersection lines into independent editable pieces | **Most powerful option** for **`Text Masking`** and custom infographics |
| **Intersect** | Keeps **only the shared overlapping region** and deletes everything outside it | Best for cropping photography inside letters or complex silhouettes |
| **Subtract** | Carves the second (and subsequent) shapes out of the first shape | **Selection order is 100% critical!** The shape clicked first is the base that survives |

#### Other Essential `Shape Format` Tools:
- **Edit Shape > Edit Points:** Adjusts anchor vertices and Bezier handles for organic waves and custom curves.
- **Shape Fill > Eyedropper:** Samples any pixel color anywhere on your screen (even **outside** the PowerPoint window by holding and dragging outward).
- **Shape Effects:** `Shadow`, `Reflection`, `Glow`, `Soft Edges` (used to build **`Frosty Edge / Glassmorphism`**), **`Bevel`**, and **`3-D Rotation`** for Blender-free 3D depth.
- **Arrange > Align & Distribute:** `Align Left/Center/Right`, `Top/Middle/Bottom`, **`Distribute Horizontally`**, **`Distribute Vertically`**, toggling between `Align to Slide` and `Align Selected Objects`.

### 2.3 Picture Format
| Button | Expected Visual Result |
|---|---|
| **Remove Background** | Isolates the foreground subject automatically using `Mark Areas to Keep` and `Mark Areas to Remove` |
| **Transparency** | Applies direct image opacity (`0%–95%`) for soft overlays and glass panels without wrapping inside a shape |
| **Corrections / Color / Artistic Effects** | Boosts contrast, applies **`Blur`** for frosted `Glassmorphism`, or grades imagery to monochrome/duotone |
| **Crop > Crop to Shape** | Masks photography into a circle, hexagon, diamond, arch, or custom vector |
| **Crop > Fill / Fit / Aspect Ratio** | Fills containers cleanly without stretching or distorting aspect ratios |
| **Compress Pictures** | Shrinks final `.pptx` size (`HD 330 / 220 / 150 / 96 ppi`) and purges cropped hidden pixels |

### 2.4 3D Model Format
*(Visible when a `.glb / .glTF / .fbx / .obj` model is selected)*
- **3D Model Views:** Preset camera angles (`Front`, `Back`, `Left`, `Right`, `Top`, `Bottom`, `Isometric`) for accurate Morph keyframe pairs.
- **Pan & Zoom:** Repositions and magnifies the 3D object **inside its bounding box** to spotlight a detail without resizing the frame.
- **Reset 3D Model:** Restores default rotation angle (or both angle and frame size).
- **Scenes:** Shown only on animated `.glb/.fbx` assets to switch embedded animation clips (`Ctrl+Tab` to cycle, `Spacebar` to play/pause).

### 2.5 Critical Task Panes
1. **Selection Pane (`Alt+F10`):** Reorders Z-order layers, toggles visibility temporarily during editing, and renames objects with the **`!!`** prefix (e.g., `!!hero_card`) to force Morph pairing across slides even when shape geometry changes.
2. **Animation Pane:** Precision timeline; double-clicking any effect opens `Effect Options` (`Smooth Start`, `Smooth End`, `Bounce End`, `Auto-reverse`) and `Timing` (`Repeat`, `Rewind`, `Triggers`).
3. **Format Shape / Background Pane (`Ctrl+1` or right-click):** PowerPoint's deepest control surface — houses `Gradient Stops`, `Transparency`, `Shadow Blur/Distance`, `Soft Edges`, `3-D Format (Bevel / Depth / Material / Lighting)`, and `3-D Rotation (X / Y / Z / Perspective)`.

---

## Part 3: Microsoft PowerPoint — Keyboard Shortcuts

### A) Authoring & Layout (26+ Actions)
| Shortcut | Function |
|---|---|
| `Ctrl+N` / `Ctrl+O` / `Ctrl+S` | New / Open / Save presentation |
| `Ctrl+M` | Insert new slide |
| `Ctrl+Shift+D` | Duplicate selected slide |
| `Ctrl+D` | Duplicate selected object (preserves spacing offset!) |
| `Ctrl+Z` / `Ctrl+Y` | Undo / Redo |
| `Ctrl+C` / `Ctrl+X` / `Ctrl+V` | Copy / Cut / Paste |
| `Ctrl+Shift+C` / `Ctrl+Shift+V` | Copy / Paste formatting only |
| `Ctrl+A` | Select all |
| `Ctrl+K` | Insert hyperlink |
| `Ctrl+G` / `Ctrl+Shift+G` | Group / Ungroup |
| `Ctrl+Shift+]` / `Ctrl+Shift+[` | Bring to front / Send to back |
| `Ctrl+]` / `Ctrl+[` | Bring forward / Send backward |
| `Alt+F10` | Toggle Selection Pane |
| `Shift+F9` / `Alt+F9` | Toggle Gridlines / Guides |
| `Shift+Arrow` | Resize slightly |
| `Ctrl+Arrow` | Nudge pixel-by-pixel |
| `Ctrl+Drag` | Duplicate while dragging |
| `Shift+Drag` | Constrain to axis / lock aspect ratio |
| `Ctrl+Shift+Drag` | Duplicate along straight axis |
| `Alt+F8` | Open Macros (VBA) dialog |

### B) Text Formatting (6+ Actions)
| Shortcut | Function |
|---|---|
| `Ctrl+B` / `Ctrl+I` / `Ctrl+U` | Bold / Italic / Underline |
| `Ctrl+T` | Open Font dialog |
| `Ctrl+Shift+>` / `Ctrl+Shift+<` | Increase / Decrease font size |
| `Ctrl+L` / `Ctrl+E` / `Ctrl+R` / `Ctrl+J` | Align Left / Center / Right / Justify |
| `Shift+F3` | Cycle letter case (`UPPER`, `lower`, `Title`) |

### C) Slide Show Delivery (12+ Actions)
| Shortcut | Function |
|---|---|
| `F5` / `Shift+F5` | Start from Beginning / Current Slide |
| `Space` / `Enter` / `Page Down` | Advance to next step / slide |
| `Backspace` / `Page Up` | Return to previous step / slide |
| `<N> + Enter` | Jump directly to slide `N` |
| `B` / `.` | Toggle temporary black screen |
| `W` / `,` | Toggle temporary white screen |
| `Ctrl+P` / `Ctrl+L` / `Ctrl+A` | Switch cursor to Pen / Laser Pointer / Arrow |
| `E` | Erase on-screen ink annotations |
| `Esc` | End slide show |

---

## Part 4: Microsoft Power BI Desktop — Core Ribbon Tabs

### 4.1 Home
| Button | Function & Expected Result |
|---|---|
| Get data / Excel workbook / SQL Server | Connects to local and cloud data sources |
| **Transform data** | Opens the **Power Query Editor** to clean and reshape tables before loading into the model |
| Refresh | Re-imports source data and recalculates model measures |
| New visual / Text box / More visuals | Adds native visuals or imports certified custom visuals from AppSource |
| **New measure / Quick measure** | Authors explicit DAX measures (store them inside a dedicated **`_Measures`** table) |
| Publish | Deploys the report and semantic model to the Power BI Service |

### 4.2 Insert
- **New page:** Blank page or duplicate existing page layout.
- **AI Visuals:** `Q&A` (natural-language queries), **`Key influencers`**, **`Decomposition tree`**, `Smart Narrative`.
- **Elements:** `Text box`, **`Buttons`** (`Back`, `Blank`, `Bookmark Navigator`, `Page Navigator`, `Apply all slicers`, `Clear all slicers`), `Shapes`, `Image`.

### 4.3 Modeling
- **Manage relationships:** Creates, edits, and audits relationships (enforce `1:*` and `Single` cross-filter direction).
- **Calculations:** `New measure` (dynamic query-time KPI), `New column` (stored row-level column in RAM), `New table` (calculated table such as `DimDate`).
- **New parameter > Fields (Field Parameters):** Auto-generates a DAX table using `NAMEOF()` so end users can swap **measures or dimensions** inside the same visual via a single slicer.
- **Security:** `Manage roles` (Row-Level Security, **RLS**) and `View as` (immediate role preview).

### 4.4 View
- **Themes:** Imports JSON theme files for instant global typography, contrast, and dark/glassmorphic styling.
- **Page view:** `Fit to page` / `Fit to width` / `Actual size`.
- **Mobile layout:** Designs a vertical phone-optimized canvas for the Power BI mobile app.
- **Show panes:** `Filters`, **`Bookmarks`**, **`Selection`**, **`Performance analyzer`**, **`Sync slicers`**.

### 4.5 Optimize
| Button | Expected Result |
|---|---|
| **Pause visuals** | Stops live query churn while editing multiple fields on large or `DirectQuery` models |
| **Refresh visuals** | Triggers a single manual refresh without unpausing auto-queries |
| **Optimization presets** | Switches rapidly between `Interactivity` and `Query reduction` presets |
| **Apply all / Clear all slicers** | Batches multiple slicer picks so only one query fires on click |
| **Performance analyzer** | Times DAX query and visual render latency in milliseconds with one-click `Copy query` |

---

## Part 5: Power Query Editor, Star Schema & Interactive UX

### 5.1 Power Query Editor (`Transform data`)
| Tool | Ribbon Path | Expected Transformation Result |
|---|---|---|
| **Unpivot Columns / Other Columns** | `Transform > Any Column` | Converts wide month columns (`Jan, Feb, Mar, ...`) into normalized `Attribute`/`Value` rows ready for a Star Schema |
| **Merge Queries** | `Home > Combine` | Equivalent to `SQL JOIN` — enriches a table with lookup columns via a shared key |
| **Append Queries** | `Home > Combine` | Equivalent to `SQL UNION` — stacks multiple files or monthly extracts with matching headers vertically |
| **Split Column** | `Home/Transform > Split Column` | Breaks a text column by delimiter, character count, or casing transition |
| **Group By** | `Home/Transform > Group By` | Aggregates rows (`Sum`, `Count`, `Min`, `Max`, `All Rows`) prior to loading into the model |
| **Data Types** | Column header icon / `Transform` | Sets explicit types (`Whole Number`, `Fixed Decimal`, `Date`, `Text`) to compress RAM usage and avoid calculation errors |

### 5.2 Model View & Star Schema
- **Cardinality:** Always use **`One-to-many (1:*)`** from dimension tables (`Dim*`) to fact tables (`Fact*`).
- **Cross-filter direction:** Default to **`Single`** direction to eliminate ambiguity and protect performance.
- **Date Table:** Create a continuous, gap-free calendar table, right-click it, and select **`Mark as date table`** so Time Intelligence functions compute accurately.

### 5.3 Bookmarks, Selection Pane & Visual Calculations
- **Building a Collapsible Slicer Drawer:**
  1. Group slicers and their background panel inside the `Selection` pane.
  2. Save two bookmarks: `Filters_Open` (visible) and `Filters_Closed` (hidden).
  3. **Critical setting:** Uncheck **`Data`** on both bookmarks and enable only **`Display`** and **`Selected visuals`** so toggling the drawer never resets user filter selections.
  4. Wire open/close buttons via `Action > Type: Bookmark`.
- **Visual Calculations:** Written directly on a visual (`RUNNINGSUM`, `MOVINGAVERAGE`) and evaluated exclusively on displayed aggregated rows without bloating the semantic model.

---

## Part 6: Quick DAX Function Cookbook, AI Visuals & PBIP/TMDL

| Function | Typical Pattern | Expected Result |
|---|---|---|
| `CALCULATE` | `CALCULATE([Total Sales], DimProduct[Category]="Bikes")` | Modifies filter context and triggers context transition |
| `SUMX` | `SUMX(FactSales, FactSales[Qty] * FactSales[UnitPrice])` | Evaluates row-by-row multiplication, then sums |
| `AVERAGEX` | `AVERAGEX(VALUES(DimDate[Month]), [Total Sales])` | Computes an average across the specified grain |
| `SWITCH(TRUE())` | `SWITCH(TRUE(), [Margin]>=0.3,"High", [Margin]>=0.15,"Med","Low")` | Readable, maintainable replacement for nested `IF` |
| `LOOKUPVALUE` | `LOOKUPVALUE(T[Val], T[Key], [Key], "N/A")` | Multi-condition lookup when no direct relationship exists |
| `VAR / RETURN` | Stores intermediate expressions inside variables | Improves speed (evaluated once) and readability |
| `SAMEPERIODLASTYEAR` | `CALCULATE([Total Sales], SAMEPERIODLASTYEAR(DimDate[Date]))` | Prior-year comparison for YoY growth |
| `TOTALYTD` | `TOTALYTD([Total Sales], DimDate[Date])` | Running fiscal year-to-date total |
| `DATESINPERIOD` | `DATESINPERIOD(DimDate[Date], MAX(DimDate[Date]), -3, MONTH)` | Rolling time window (last 3 months / 30 days) |

### AI Visuals & PBIP / TMDL
- **Key Influencers:** Surfaces statistically significant drivers raising or lowering an outcome metric and ranks high-impact **`Top Segments`**.
- **Decomposition Tree:** Interactive root-cause analysis across multiple dimensions with AI-guided **`High value / Low value`** splits.
- **PBIP + TMDL:** Stores Power BI projects as plain-text files compatible with **`Git`** and enables bulk table/measure authoring in **TMDL View**.

---

## Part 7: Quick-Result Matrix — Which Button to Click

| Desired Result | App | Exact Click Path |
|---|---|---|
| Crop photography inside hollow text | PowerPoint | `Shape Format > Merge Shapes > Fragment / Intersect` |
| Create a smooth 3D camera move between slides | PowerPoint | `Transitions > Morph` + `Selection Pane` (`!!name`) |
| Rotate a 3D model continuously | PowerPoint | `Animations > 3D > Turntable` |
| Build a collapsible sidebar or interactive quiz | PowerPoint | `Animations > Trigger > On Click of` |
| Navigate non-linearly across presentation chapters | PowerPoint | `Insert > Zoom > Summary / Section Zoom` |
| Reshape wide monthly columns for clean modeling | Power BI | `Transform data > Transform > Unpivot Other Columns` |
| Swap the KPI metric inside a single chart | Power BI | `Modeling > New parameter > Fields` |
| Toggle a slicer drawer without resetting filters | Power BI | `View > Bookmarks` (uncheck `Data`, check `Display` + `Selected visuals`) |
| Edit a DirectQuery report page without lag | Power BI | `Optimize > Pause visuals` |

---

## Official Microsoft References

**PowerPoint:**
- Morph transition: https://support.microsoft.com/en-us/office/morph-transition-tips-and-tricks-bc7f48ff-f152-4ee8-9081-d3121788024f
- Zoom for PowerPoint: https://support.microsoft.com/en-us/office/use-zoom-for-powerpoint-to-bring-your-presentation-to-life-9d6c12ad-f7ea-47cf-a1fb-b1b792978935
- Merge Shapes: https://support.microsoft.com/en-us/office/draw-a-picture-by-combining-and-merging-shapes-64935455-1208-4f8b-b22c-a2c0e062b938
- Remove Background: https://support.microsoft.com/en-us/office/remove-the-background-of-a-picture-in-office-cc6168df-fdf0-4b4e-b22f-d2b09f43af8f
- Crop to Shape: https://support.microsoft.com/en-us/office/crop-a-picture-to-fit-in-a-shape-85484869-7bf1-41ce-b8fb-b73752abd69c
- 3D Models: https://support.microsoft.com/office/get-creative-with-3d-models-b4923a10-f0ae-4ab6-b258-ba5e13d2a45d
- 3D Animation Effects: https://support.microsoft.com/office/3d-animation-effects-in-powerpoint-744319d6-5cfa-4ebf-8461-8d070bdaff96
- Create Shortcuts: https://support.microsoft.com/en-us/office/use-keyboard-shortcuts-to-create-powerpoint-presentations-ebb3d20e-dcd4-444f-a38e-bb5c6ed180f4
- Deliver Shortcuts: https://support.microsoft.com/en-us/office/use-keyboard-shortcuts-to-deliver-powerpoint-presentations-1524ffce-bd2a-45f4-9a7f-f18b992b93a0

**Power BI & DAX:**
- Star Schema Guidance (EN): https://learn.microsoft.com/en-us/power-bi/guidance/star-schema
- Star Schema Guidance (Arabic Edition): https://learn.microsoft.com/ar-sa/power-bi/guidance/star-schema
- Date Tables Guidance: https://learn.microsoft.com/en-us/power-bi/guidance/model-date-tables
- Power Query UI: https://learn.microsoft.com/en-us/power-query/power-query-ui
- Unpivot Columns: https://learn.microsoft.com/en-us/power-query/unpivot-column
- Merge Queries: https://learn.microsoft.com/en-us/power-query/merge-queries-overview
- Append Queries: https://learn.microsoft.com/en-us/power-query/append-queries
- Bookmarks: https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-bookmarks
- Buttons: https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-buttons
- Field Parameters: https://learn.microsoft.com/en-us/power-bi/create-reports/power-bi-field-parameters
- Visual Calculations: https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-visual-calculations-overview
- Optimize Ribbon: https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-optimize-ribbon
- Performance Analyzer: https://learn.microsoft.com/en-us/power-bi/create-reports/performance-analyzer
- DAX Function Reference: https://learn.microsoft.com/en-us/dax/dax-function-reference
- Key Influencers: https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-influencers
- Decomposition Tree: https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-decomposition-tree
- TMDL View: https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-tmdl-view
- Power BI Projects (PBIP): https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-overview
