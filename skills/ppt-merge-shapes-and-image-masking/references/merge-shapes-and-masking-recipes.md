# Merge Shapes, Text Masking & Custom-Shaped Placeholders

> Every command follows official English Microsoft 365 PowerPoint Desktop terminology (`Tab > Group > Command`) with exact selection order, font/border specs, and the **Expected Visual Result**.

---

## 1. The 5 `Merge Shapes` Operators

**Click Path:** Select 2+ objects (`Shift + Click` or `Ctrl + Click`) → `Shape Format > Insert Shapes > Merge Shapes`

| Operator | Visual Operation | Classic Use Case |
| :--- | :--- | :--- |
| **`Union`** | Combines paths into one single outer silhouette with zero inner seams | Merging hexagon clusters or compound badge silhouettes |
| **`Combine`** | Merges shapes while **erasing overlapping interiors** into transparent holes | **Text Masking** cutouts revealing underlying photography |
| **`Fragment`** | Splits every overlapping intersection into independent clickable polygons | Custom segmented infographics, sliced typography, badge cutouts |
| **`Intersect`** | Retains **only** the shared overlapping area and deletes exterior overhangs | **Custom Picture Placeholders** & frosted circular lenses |
| **`Subtract`** | Punches the **2nd** shape out of the **1st** shape like a cookie cutter | Clean half-circles, notched cards, hollow rings, letter cutouts |

> **Golden Rule:** The **1st object selected** always dictates the surviving object's fill, outline, effects, and placeholder behavior.

---

## 2. Text Masking Cutout Cover Slide

Creates a magazine-editorial welcome or section slide where bold hollow letterforms expose a full-bleed photo or sweeping background image underneath.

### Step-by-Step Recipe
1. Insert a high-res `16:9` background photo (`Picture Format > Crop > Aspect Ratio > 16:9`). *(Optional kinetic reveal: place a second wide PNG/photo off-canvas and add `Motion Path > Lines > Left`, Duration `6.0 s`.)*
2. Draw a full-slide rectangle covering the canvas (`No Outline`). *(Optional organic curve: Right-click rectangle → **`Edit Points`** and pull corner/tangent Bezier handles into a gentle wave.)*
3. Insert a Text Box with thick heavy display typography:
   - Example A: `Futura Extra Black Condensed`, **`260 pt`**
   - Example B: `Impact` (or ultra-bold sans-serif), **`Character Spacing > Very Loose`** (`20 pt` expanded for companion subtitles)
   - Align strictly **`Align Center`** + **`Align Middle`**.
4. **Spellcheck NOW** — once merged, text becomes non-editable vector geometry.
5. **Select Overlay FIRST → Hold `Shift` → Select Text Box SECOND.**
6. Click `Shape Format > Merge Shapes > Combine` (or `Subtract`).
7. Apply final fill color (e.g., solid Black or light slate), set `No Outline`, and add a subtle `Outer Shadow` (`Blur: 10–15 pt`) for floating depth above the image.

- **Expected Visual Result:** Crisp vector letters act as transparent windows slicing cleanly into the photo beneath—with optional sweeping background motion behind them.
- **Common Mistake:** Selecting the text box first—deletes the overlay rectangle completely.

---

## 3. Unified Photo Fill Across Multiple Shapes

### Option A: Single Merged Silhouette Window
1. Copy the hero photo to your clipboard (`Ctrl+C`).
2. Select all panel shapes (e.g., 4 diagonal bars or 3 hexagons) → `Merge Shapes > Union`.
3. Open `Format Shape > Fill > Picture or texture fill > Clipboard`.
4. Refine cropping/scale via `Picture Format > Crop`.

### Option B: Independent Panels Sharing One Seamless Photo (`Tile Offset`)
1. Copy the hero image (`Ctrl+C`).
2. Right-click each separate panel → `Format Shape > Fill > Picture or texture fill > Clipboard`.
3. Check **`Tile picture as texture`** and adjust **`Offset X`** / **`Offset Y`** (e.g., `-50%`) so adjacent shapes expose matching contiguous segments of the exact same photo.
- **Expected Visual Result:** A single sharp panoramic photo flows seamlessly across separated geometric panels without duplicating or distorting inside each shape.

---

## 4. Custom-Shaped Image Masking (On-Slide Default; Slide Master Only for User-Supplied Legacy Decks)

> **v9.0 Zero-Template Default:** For new bespoke decks, prefer **on-slide** custom shapes (`Shape Fill > Picture` or `Merge Shapes > Intersect` / programmatic `<a:custGeom>` + `<a:blipFill>`) so each slide has unique content-born geometry. Use the Slide Master placeholder procedure below **only** when maintaining a user-supplied existing `.pptx`/`.potx` file.

### Step-by-Step Recipe
1. On a normal slide, draw and align your desired silhouette shapes (e.g., hexagon cluster, rounded vertical trio, arched grid), select all, and copy (`Ctrl+C`).
2. Open `View > Slide Master`.
3. Right-click a Blank layout → **`Duplicate Layout`** (or **`Insert Layout`**) → paste shapes (`Ctrl+V`).
4. Select all pasted shapes → `Shape Format > Merge Shapes > Union` (produces **one** unified silhouette).
5. Click `Slide Master > Insert Placeholder > Picture` and draw a rectangle **larger than** the silhouette.
6. Right-click the Picture Placeholder → **`Send to Back`**.
7. **Critical Selection Order:** Click the **Picture Placeholder FIRST**, hold **`Shift`**, click the **combined custom shape SECOND**.
8. Click `Shape Format > Merge Shapes > Intersect`.
9. *(Optional Polaroid Frame Polish):* Add `Shape Effects > Shadow > Offset: Center` (`Blur: 20 pt`, `Transparency: 80%`) and set outline **`Join Type: Miter`** for sharp crisp corners.
10. Rename the layout, click `Close Master View`, apply it on a normal slide, and click the center picture icon to drop any photo (adjust framing anytime via `Picture Format > Crop`).

- **Expected Visual Result:** Clicking a single icon inside a hexagon grid automatically masks, scales, and clips any photo into the custom vector silhouette.
- **Quick One-Off Alternative (No Slide Master):** Draw any shape (e.g., heart, diamond) → `Shape Fill > Picture` → refine with `Picture Format > Crop`.

---

## 5. Fast Vector Geometry & Cutout Tricks

### Half-Circles & Segmented Rings
- Draw a perfect circle (`Shift + Drag`) + overlapping rectangle → select **circle FIRST, rectangle SECOND** → **`Merge Shapes > Subtract`** for razor-clean semicircles.
- For separated pie/ring segments: convert a `SmartArt > Cycle > Basic Pie` to shapes (`Ctrl+Shift+G` twice), remove outlines, draw a center circle, and `Subtract` from each slice individually.

### Overlapped Letter-by-Letter Hero Text
1. Set a solid or radial-gradient slide background.
2. Insert a text box with a **single letter** (e.g., `W`), font **`League Spartan Black`**, **`150 pt`**, White, centered.
3. Duplicate (`Ctrl+D`) for every letter, slightly overlapping adjacent glyphs.
4. Open **`Selection Pane` (`Alt+F10`)**, rename each layer by letter, and reorder top-to-bottom to weave overlapping depth.
5. Add subtle `Outer Shadow` (`Blur: 12 pt`, `Transparency: 60%`) to separate stacked letters crisply.

### Instant Foreground Subject Cutout (`Remove Background`)
- **Click Path:** `Picture Format > Remove Background`
- Purple/magenta overlay marks areas to remove. Refine edges with **`Mark Areas to Keep`** and **`Mark Areas to Remove`**, then click **`Keep Changes`**.
- **Layer Sandwich Recipe:** `[Full Background Photo]` → `[Large Title Text]` → `[Cutout Foreground Copy]` → title glides naturally **behind** mountains, buildings, or speakers!

---

## 6. Official Microsoft Support References
- [Draw a picture by combining and merging shapes](https://support.microsoft.com/en-us/office/draw-a-picture-by-combining-and-merging-shapes-64935455-1208-4f8b-b22c-a2c0e062b938)
- [Crop a picture to fit in a shape](https://support.microsoft.com/en-us/office/crop-a-picture-to-fit-in-a-shape-85484869-7bf1-41ce-b8fb-b73752abd69c)
- [Remove the background of a picture in Office](https://support.microsoft.com/en-us/office/remove-the-background-of-a-picture-in-office-cc6168df-fdf0-4b4e-b22f-d2b09f43af8f)

---

## 7. Extra Vector Masking, Photo Compositing & Cutout Recipes

- **Text Cutout + Moving Curtain / Zoom-Through Morph:**
  - *Curtain Sweep:* `Rectangle` (white, `No Outline`) + `WELCOME` (`Very Loose`) / subtitle (`20 pt` spacing) → **rect FIRST, text SECOND** → `Merge Shapes > Subtract` + `Shadow > Offset Center`. Behind it: Picture 1 (`16:9` `Send to Back`) + Picture 2 & black curtain off-canvas animated with **`Motion Path > Lines > Left` (`6.0 s`)**!
  - *Rome Zoom-Through Morph:* `Montserrat Black` (`200+ pt`) subtracted from beige-white overlay over full photo → duplicate slide, enlarge cutout hugely until the entire slide fits **inside** a letter gap → **`Transitions > Morph`** → follow with **`Push (From Bottom, ~2.0 s)`** *(reversing back zooms cleanly out!)*.
- **SVG Logo → Editable Native Shapes:** Download vector logos (e.g., `vectorlogo.com`) → `Insert > Pictures` → **`Graphics Format > Convert to Shape`** → double-click and delete unwanted white background pieces → **`Ctrl+G`** re-group.
- **8-Segment Circle Infographic (`Fragment`):** Perfect circle (`Shift+Drag`) + thin black centered rectangle duplicated/rotated to split 8 wedges → select all → **`Merge Shapes > Fragment`**.
- **Color-Matched Organic `Curve` Blobs:** `Insert > Shapes > Curve` → click points and **close back onto the start vertex** (mandatory for solid fill!) → remove outline → tune transparency; pair with palettes from `colorhunt.co` via `Eyedropper`.
- **Glossy White Sheen Overlay:** Duplicate a diagram shape piece, fill **White**, align over one edge, and dial up **Transparency** (`65–85%`) for crisp sculpted highlight depth.
- **Photo Compositing (Zero Photoshop):** Drag foreground photo onto a `16:9` base photo — PowerPoint's **live semi-transparency mid-drag** lets you align horizon lines and vanishing points precisely!
- **JPEG Logo → Transparent PNG & Group-to-PNG:** Use `Picture Format > Color > Set Transparent Color` (or `Remove Background`) → right-click → **`Save as Picture...`** strictly as **`.png`** *(never `.jpg`!)*. Works identically on `Ctrl+G` grouped vector cards!
- **Wave Intro Overlay (`Edit Points`):** Draw a `Rectangle` → right-click → `Edit Points` → `Add Point` on edge → right-click vertex → **`Smooth Point`** → pull curve smoothly; duplicate matching backing wave (`Send to Back`) snapped to anchor vertices.
- **PowerPoint 2010 Missing `Merge Shapes` Fix:** `File > Options > Customize Ribbon` → new custom group on `Home` → add commands from `Commands Not in the Ribbon`.

---

<!-- ARCHIVED_FULL_SKILL_DETAILS_V7 -->
## Quick Reference Appendix (Archived Verbatim from `SKILL.md`)

# PowerPoint Merge Shapes & Image Masking

Create Photoshop-grade photo cutouts, magazine-cover text masks, and reusable custom-shaped picture placeholders natively using **`Shape Format > Merge Shapes`** and **`Picture Format`**.

---

## When to Use This Skill
- Punching transparent letters out of a solid overlay (**Text Masking**) to reveal a background photo or sweeping visual.
- Filling multiple geometric shapes (hexagons, rounded columns, diagonal slices) with **one unified seamless photograph**.
- Building **one-click custom-shaped Picture Placeholders** inside Slide Master (no manual cropping for teammates!).
- Designing **3D folded ribbons**, **half-circles**, **cut-away badges**, or **curved wave overlays** (`Edit Points`).
- Isolating foreground subjects via **`Remove Background`** or creating **overlapped letter-by-letter** title posters.

---

## Reference Guide
- [Merge Shapes, Text Masking & Custom Placeholders Playbook](./merge-shapes-and-masking-recipes.md) — Exact selection-order rules for all 5 boolean operators (`Union`, `Combine`, `Fragment`, `Intersect`, `Subtract`), Text Masking, Unified Photo Fill (`Clipboard` + `Tile` offset), Slide Master Custom Picture Placeholders, Overlapped Letters, and Background Removal recipes with expected visual results.

---

## Golden Rule: Selection Order Controls the Result
In **`Shape Format > Merge Shapes`** (Desktop PowerPoint, 2+ objects selected with `Shift`/`Ctrl`):
- **`Union`:** Fuses shapes → inherits fill/outline of **1st** selected object.
- **`Combine`:** Fuses shapes & **punches out overlap** → select **rectangle FIRST, text SECOND** for Text Masking!
- **`Fragment`:** Slices every crossing path into independent editable pieces.
- **`Intersect`:** Keeps **only overlap** → select **Picture Placeholder FIRST, custom shape SECOND** to preserve placeholder behavior!
- **`Subtract`:** Cuts 2nd shape out of 1st → select **base shape FIRST, cutter SECOND**!

---

## Core Recipes Quick Table
| Goal | Click Path | Critical Order | Expected Visual Result |
| :--- | :--- | :--- | :--- |
| Cutout text window | `Merge Shapes > Combine / Subtract` | Shape **1st**, Text **2nd** | Photo shows cleanly inside hollow letters |
| Unified multi-shape photo | `Union` → `Format Shape > Fill > Picture > Clipboard` | Select all shapes | One continuous image spans separate panels |
| Reusable shaped image slot | `Slide Master > Insert Placeholder > Picture` → `Intersect` | Placeholder **1st**, Shape **2nd** | One-click auto-cropped hexagon/grid photo |
| Curved wave divider | `Right-click Shape > Edit Points` | Drag white Bezier handles | Smooth organic wave frame over full-bleed photo |
| Quick single photo crop | `Picture Format > Crop > Crop to Shape` | 1 image selected | Crisp circle/hexagon/arrow photo cutout |
| Subject cutout layer | `Picture Format > Remove Background > Keep Changes` | Mark Keep/Remove zones | Foreground isolated for layered text-behind effects |

---

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** spellcheck and finalize text *before* running `Merge Shapes > Combine / Subtract` (merging converts text into permanent vector paths).
- **ALWAYS** double-check **selection order** (`1st object = surviving host properties`).
- **ALWAYS** set `Shape Outline > No Outline` after merging unless creating intentional stroked frames.
- **ALWAYS** refine framing after dropping a photo into a custom shape via `Picture Format > Crop`.

### NEVER DO
- **NEVER** select the text box *before* the overlay rectangle when subtracting/combining a Text Mask (destroys the overlay!).
- **NEVER** select the custom vector shape *before* the `Picture Placeholder` in Slide Master when clicking `Intersect` (loses one-click placeholder behavior!).
- **NEVER** expect `Merge Shapes` in PowerPoint for the Web—boolean merging is a **Desktop PowerPoint** feature.
- **NEVER** leave visible outline borders around `Tile picture as texture` seams when building unified multi-panel masks.

---

## Protocol & Verification Gate

Follow [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) for multilingual execution, 2-round intake (Fast-Track skip + Pre-Build Brief), and Anti-AI-Slop rules.

- **Intake focus:** Confirm (1) effect (Text Mask, mosaic/hex/diagonal grid, Slide Master Picture Placeholder, wave divider, `Remove Background` cutout), (2) word(s)/photo ratio & Desktop availability (`Merge Shapes` is Desktop-only), (3) overlay HEX + `No Outline`/hairline rim, (4) language/heavy geometric font, (5) static vs. reusable Master vs. Morph (`Objects` only), (6) UI recipe vs. OOXML/SVG spec.
- **Script-safe masking:** Keep hidden editable text backup (`Eye` off) before merging; never break cursive RTL ligatures with spaces/tracking; use clean heavy Gothic/sans for CJK counters; keep Indic/diacritic marks inside the frame before subtracting; mirror diagonal slices/waves right→left for RTL.
- **Verify:** Selection order (`Shape 1st -> Text 2nd` cutouts; `Placeholder 1st -> Shape 2nd` Master masks), spellcheck + ligatures verified pre-merge, zero stray outlines/seams/stretched ratios, high contrast, tested full-screen. Route via [`powerpoint-studio-orchestrator`](../../powerpoint-studio-orchestrator/SKILL.md).
