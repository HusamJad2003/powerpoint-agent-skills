# Zoom Dashboards, Collapsible Sidebars & Website-Style Navigation UX

> All Ribbon click paths follow the official Microsoft PowerPoint **English UI**, with exact timing values, failure-mode guards, and the **expected visual result** of every technique.

---

## 1. Clickable Hyperlinks, ScreenTips & Invisible Action Buttons

### Internal Slide Links & PDF Portability
- **Click Path:** `Insert > Link` (Shortcut: **`Ctrl + K`**) → **`Place in This Document`** → choose target slide.
- **Hover Guidance (`ScreenTip`):** Click **`ScreenTip...`** (top-right inside the Insert Hyperlink dialog) and enter a concise tooltip (e.g., `"Jump to Q3 Financials"`).
- **PDF Preservation:** Internal slide hyperlinks survive `File > Export > Create PDF/XPS`—making them ideal for clickable executive read-ahead PDFs and digital brochures.
- **Expected Visual Result:** Hovering in Slide Show displays the tooltip; clicking jumps instantly to the target slide in both `.pptx` and exported `.pdf`.

### Built-In Action Buttons & `Action Settings`
- **Click Path:** `Insert > Shapes > Action Buttons` (bottom of Shapes gallery: Home, Back, Forward, Return, Information, Help, Custom).
- **Configuration Dialog:** `Insert > Action` opens **`Action Settings`** with two tabs:
  - **`Mouse Click`** — works across desktop, web, projectors, tablets, and touchscreens.
  - **`Mouse Over`** — desktop cursor hover only (*never* rely on this for touch devices).
- **Global Home Button via Slide Master:** Place a Home Action Button once on the top parent slide in `View > Slide Master`. If it disappears on a child layout, uncheck **`Hide Background Graphics`**.

### The Invisible Action Button Overlay (Fixes Grouped `Icon + Text`)
> **PowerPoint Limitation:** PowerPoint disables hyperlinks on **Grouped** objects (`Icon + Text`), and linking raw text turns letters underlined and recolored.

1. Keep your icon and label cleanly grouped (`Ctrl + G`)—do *not* link the group or letters.
2. Go to `Insert > Shapes > Action Buttons > Action Button: Custom` (or draw a plain rectangle).
3. Draw it covering the entire card/button surface (*both* icon and text).
4. In `Action Settings` (or `Ctrl + K`), choose `Hyperlink to: Slide...`.
5. Make it invisible via **`Format Shape > Fill > Solid Fill`** → **`Transparency: 100%`** *(more reliable for mouse hit-testing across all PowerPoint versions than `No Fill`)* + **`Shape Outline > No Outline`**.
- **Expected Visual Result:** Clicking anywhere inside the button tile—not just exact letter strokes—triggers navigation smoothly with zero underlines or theme-color shifts.

### Safety Lock (Preventing Stray Clicks)
- Select menu/hub/branching slides → `Transitions > Timing` → **uncheck `On Mouse Click`**.
- On detail/feedback slides without `Return to Zoom`, hyperlink the full background shape back to the Menu slide (or `Last Slide Viewed`).
- **Expected Visual Result:** Clicking empty space never accidentally advances linearly into hidden or out-of-order slides.

---

## 2. Zoom Dashboards: Summary, Section, Slide & Infinite Zoom

Requires **PowerPoint 2019, 2021, or Microsoft 365**.

### Comparison of the 3 Native Zoom Types
| Zoom Type | Click Path | What It Generates | Best Use Case |
| :--- | :--- | :--- | :--- |
| **Summary Zoom** | `Insert > Zoom > Summary Zoom` | Creates a new hub slide filled with live thumbnail tiles for selected sections (resize container width for 2-col vs. 4-col grid) | Executive dashboards, agenda hubs, interactive Q&A |
| **Section Zoom** | `Insert > Zoom > Section Zoom` | Inserts a live thumbnail targeting a PowerPoint **Section** (`Home > Section > Add Section`) | Prezi-style chapter navigation inside an existing slide |
| **Slide Zoom** | `Insert > Zoom > Slide Zoom` | Inserts a clickable thumbnail for **one** specific slide (can swap thumbnail for a custom icon) | Guide maps, newspaper/document zoom, deep-dive callouts |

### Essential `Zoom` Contextual Tab Settings
Select any inserted Zoom thumbnail to open **`Zoom`**:
1. **`Return to Zoom`:**
   - **CHECK** for bespoke interactive Q&A portals so clicking at the end of a slide/section zooms smoothly *back* to your custom hub. *(Zero-Template Rule: never reuse a generic static center-oval quad-hub or identical 4-tile grid template across projects — design the hub spatial topology from the deck's `content_metaphor` in `blueprint.json`.)*
   - **UNCHECK** if a section flows linearly into subsequent chapters—and add a corner Return button (`Hyperlink to: First Slide`).
2. **`Zoom Border > No Outline`:** Always remove the default gray frame.
3. **`Zoom Effects > Reflection > None`:** Remove dated default reflections.
4. **`Zoom Background`:** Drops the target slide's rectangular background so shapes/cards float transparently on your hub.
5. **`Change Image`:** Replaces the miniature slide preview with a clean transparent PNG icon (e.g., map pin or numbered badge) while keeping the cinematic camera zoom intact.
6. **`Zoom Transition`:** Keep enabled for smooth camera curves. *(Optional 3D flair: apply a `Parallel` 3D rotation preset + subtle X-rotation to the thumbnail.)*

### Recipe A: Prezi-Style Interactive Guide Map
1. Design Slide 1 as an illustrated map, floorplan, or diagram with numbered circular pins.
2. Insert a `Slide Zoom` (`Insert > Zoom > Slide Zoom`) for each destination slide.
3. Replace each thumbnail via `Zoom > Change Image` with a clean icon fitting inside its pin; set `Zoom Border > No Outline`.
4. Check **`Return to Zoom`** (or place a `Back` button linking to Slide 1 on each destination slide).
- **Expected Visual Result:** Clicking any map pin swoops the camera directly into that destination slide and pulls cleanly back out to the overview map afterward.

### Recipe B: Newspaper / Document Region Zoom
1. Place the full document/dashboard overview graphic on Slide 1.
2. Insert `Slide Zoom` targeting the enlarged readable article/callout slide.
3. Scale the thumbnail directly over its matching region on the overview graphic.
4. Apply `Zoom > Zoom Effects > Inner Shadow` and `No Outline`.
- **Expected Visual Result:** Clicking a dense region dives seamlessly into a crisp full-screen readable view without building complex crop animations.

### Recipe C: Infinite Zoom Effect
1. Prepare **Slide A** (wide scene containing a small target frame) and **Slide B** (same scene massively scaled up so the target frame fills the screen, containing the next nested scene inside).
2. Apply **`Transitions > Morph`** on Slide B.
3. On the **intermediate transition slide**, go to `Transitions > Timing > Advance Slide`:
   - **Uncheck** `On Mouse Click`
   - **Check** `After: 00:00.00` (or `00:01.00` for a 1-second pause before diving deeper).
- **Expected Visual Result:** A continuous, self-advancing nested zoom dive that pulls viewers seamlessly through layered scenes with zero mid-flight stalling.
- **Common Mistake:** Leaving `On Mouse Click` enabled on the intermediate slide, which freezes the infinite zoom halfway.

---

## 3. Persistent Interactive Navigation Menu (Morph Icon Bar)

App-like side panel or bottom dock where clicking any icon glides an active highlight pill smoothly to that section.

1. **Create Panel:** Draw a Rounded Rectangle (`No Outline`, subtle soft shadow) and add icons (`Insert > Icons`).
2. **Distribute Evenly:** Select all icons → `Graphics Format > Align > Distribute Horizontally` (or `Vertically`).
3. **Define Active vs. Inactive States:**
   - Place a colored indicator pill/circle behind Icon 1 (`Send to Back`).
   - Active Icon: **White, `0%` transparency**.
   - Inactive Icons: **Gray, `75%–80%` transparency**.
4. **LINK BEFORE DUPLICATING (Saves `N × N` Edits):**
   - Select each icon (or its invisible 100% transparent overlay), press **`Ctrl + K`**, pick `Place in This Document`, and map Icon 1 → Slide 1, Icon 2 → Slide 2, …, Icon N → Slide N.
5. **Duplicate Slides:** Press `Ctrl + Shift + D` once per menu item. On each slide, slide the indicator circle behind that slide's active icon and swap transparency (`0%` active / `75%` inactive).
6. **Optional Off-Canvas Slide-In:** Place a preview copy of Slide 2's content block just off-canvas on Slide 1 so it glides onto stage simultaneously with the indicator pill.
7. **Apply Morph:** Select all menu slides → `Transitions > Morph` (`Duration: 0.50 s`).
- **Expected Visual Result:** Clicking any icon glides the active indicator pill fluidly across the dock while swapping slide content—feeling like a native web app.

---

## 4. Collapsible Website-Style Sidebar Menu

Choose **Method A (Sliding Drawer)** for modern horizontal glide or **Method B (Fade Toggle)** for crisp overlay navigation.

### Method A: Sliding Drawer (`Motion Paths + Morph`)
1. Design the sidebar panel in its **closed/hidden** position just off the left edge (extend slightly beyond top/bottom edges so outer borders vanish in Slide Show). Link every menu button (`Ctrl + K > Place in This Document`) to its target slide.
2. Open `Selection Pane` (`Alt + F10`) and rename the hamburger toggle icon (e.g., `Menu_Toggle`).
3. Select the sidebar group → `Animations > Add Animation > Motion Paths > Lines` (**Direction: `Right`**). Hold **`Shift`** and drag the **red endpoint dot** horizontally to the open resting position.
4. Select the sidebar group again → **`Add Animation`** > `Motion Paths > Lines` (**Direction: `Left`**). Drag its **green start dot** to match the exact end of animation 1, and its **red endpoint dot** back to the hidden origin (hold `Shift` for zero vertical drift).
5. In `Animation Pane`, set **both** animations to `Animations > Trigger > On Click of > [Menu_Toggle]`.
6. Copy/paste the finished sidebar onto all target slides, and apply **`Transitions > Morph`** on target slides so clicking a link smoothly dismisses the drawer as navigation occurs.

### Method B: Instant Fade Toggle Sidebar
1. Place a vertical semi-transparent rectangle (`90%` transparency) flush against the top, bottom, and left edges.
2. Rename the menu toggle icon to `button` in `Selection Pane` (`Alt + F10`).
3. Group all menu item labels & icons (`Ctrl + G`) and link each individual item inside the group via `Insert > Action > Hyperlink to: Slide...` *(or use invisible overlay rectangles covering each row)*.
4. Select the menu group → add **`Exit > Fade`** (Click 1), then click **`Animations > Add Animation > Entrance > Fade`** (Click 2).
5. In `Animation Pane`, assign **both** animations to **`Trigger > On Click of: button`**.
- **Expected Visual Result:** Clicking the hamburger icon smoothly slides or fades open a full-height website navigation drawer on any slide; clicking again collapses it cleanly without advancing the deck.
- **Common Mistake:** Animating individual text labels separately instead of grouping them first, which causes items to desynchronize. Also avoid triggering close on Slide Click instead of `Menu_Toggle`.

---

## 5. Mouse-Over Hover Zoom Cards

Expands cards, previews specs, or reveals callouts *purely by moving the cursor*—zero clicks required.

1. **Slide 1 (Resting Hub):** Arrange 3–4 cards side by side. Open `Selection Pane` (`Alt + F10`) and name layers clearly (`Cover 1`, `Cover 2`, `Cover 3`, `BG_Reset`).
2. **Duplicate States:** Press `Ctrl + Shift + D` once per card (Slides 2, 3, 4).
   - On Slide 2, enlarge/elevate Card 1 and reveal its details while dimming/shrinking Cards 2 & 3 slightly.
   - Repeat for Card 2 on Slide 3, Card 3 on Slide 4.
3. **Wire Hover Covers (Slide 1):**
   - Place a **100% transparent solid-fill rectangle** (`No Outline`) over each card.
   - Select Cover 1 → `Insert > Action > Mouse Over` tab → **`Hyperlink to: Slide 2`**. Repeat for Covers 2 & 3 → Slides 3 & 4.
4. **Wire Background Reset Trigger (CRITICAL):**
   - On Slides 2, 3, and 4, place an invisible full-slide frame sitting *behind* the active card (or select the background photo).
   - Apply `Insert > Action > Mouse Over` → **`Hyperlink to: Slide 1`** (or `Previous Slide`).
   - Copy/paste the hover covers for the *other* cards across Slides 2–4 so sweeping directly from Card 1 to Card 2 transitions seamlessly.
5. **Apply Morph:** Select Slides 1–4 → `Transitions > Morph` (`Duration: 0.50 s`).
- **Expected Visual Result:** Gliding the cursor across any card smoothly inflates/reveals it; moving the cursor off the card automatically returns the hub to its balanced resting layout.
- **Device Warning:** `Mouse Over` **does not trigger on tablets, iPads, or touchscreens**—always duplicate a `Mouse Click` version for mobile or touch-kiosk deployments.

---

## 6. Signature Creative `Slide Zoom` & Kiosk Navigation Recipes

- **Corkboard / Bulletin Board Hub (*Gemo Edits*):** Build 5 content slides first → blank hub slide → cropped white wall BG (`Send to Back`) + centered corkboard image → `Insert > Zoom > Slide Zoom` (all 5) → tilt thumbnails gently to mimic pinned index cards.
- **Framed Angled Photo Gallery (`15°` / `30°`, *Dr. Saeed Faal*):** Lock BG photo → frame (`Drop Shadow: Distance 7`) + `16:9` cropped photo (`Height: 2.4"`, `Ctrl+G`, rotate `15°/30°`) → foreground camera/lens PNG (`Drop Shadow: Transp 10%, Blur 75 pt, Dist 60 pt`, **`Bring to Front`**) → insert `Slide Zoom` (`Height: 2.4"`, rotate `15°`, align inside frame, keep camera PNG in front!).
- **Horizontal Carousel Scrolling `Slide Zoom` (*One Skill PPT*):** Duotone-styled photos (`duotone.shapefactory.co`) + `Slide Zoom` row with `No Outline` + **`Return to Zoom` + `Reflection` toggled individually on each Zoom object** (PowerPoint cannot bulk-toggle them!) + Left/Right arrow hyperlinks (`Next/Previous Slide`) + `Morph`.
- **Connected `Section Zoom` Roadmap:** 2-slide sections → `Zoom Background` transparent bubbles → white **`7 pt` dashed lines** (**`Cap type: Round`**, **`Join type: Round`**, **`Dash type: Dashed`**!) + `110%` `Auto-Reverse` `Grow/Shrink` backdrop photo.
- **Interactive Q1–Q4 Scrolling Timeline:** Wide timeline table across masked viewport (Slides 9–12, shifted left per quarter) + Q1–Q4 hyperlinks placed **once on `Slide Master`** + **`Morph 2.0 s`** + nested `Slide Zoom` task drill-downs.
- **3D-Rotated `Slide Zoom` Gallery:** Apply **`Format Picture/Object > 3-D Rotation`** onto `Slide Zoom` thumbnails over sub-slides featuring `Split` (`With Previous`, `2.00 s`).
- **Interactive Dropdown Menu + Kiosk Lock:** Wire dropdown items (`Ctrl+K`) → **`Slide Show > Set Up Slide Show > Browsed at a kiosk (full screen)`** *(faster than unchecking `On Mouse Click` on every slide!)*.
- **Invisible Custom-Icon Zoom Trigger:** Save a transparent slide-sized rectangle as PNG → select Zoom thumbnail → **`Zoom Tools > Change Image`**!
- **No-Blue-Underline Text Link Trick:** Right-click the **text box border** (or overlay a `100%` transparent rectangle) — never highlight raw text characters when attaching `Insert > Link`!
- **`Button 1` Tactile Press Feedback:** Pair `Basic Zoom` exit on `Section Zoom` with `Grow/Shrink` **`90%`** (`0.10 s`, `Smooth Start/End`, `Auto-reverse`) on the toggle button itself, plus a closing `Motion Path: Line` (`0.70 s`, max `Smooth End`) terminating at button center (*never* reversed!).
- **Mouse-Over `!!Card` Morph Rule:** Always prefix hovered card shapes with `!!` (`!!Card1`, `!!Card2`) so resizing/recoloring across hover slides morphs seamlessly instead of cross-fading.

---

<!-- ARCHIVED_FULL_SKILL_DETAILS_V7 -->
## Quick Reference Appendix (Archived Verbatim from `SKILL.md`)

# PowerPoint Slide Zoom & Website Navigation

Transform linear slide decks into clickable, web-app-style experiences and Prezi-like zoom hubs using native PowerPoint **Zoom**, **Hyperlinks**, **Action Settings**, **Selection Pane**, **Motion Paths**, and **Morph**—zero coding required.

---

## When to Use This Skill
- Building non-linear **Summary Zoom**, **Section Zoom**, **Slide Zoom**, or **Guide Map** hubs for executive Q&A and workshops.
- Creating continuous, self-advancing **Infinite Zoom** camera dives.
- Designing persistent **Morph icon navigation bars** where an active indicator glides smoothly across sections.
- Adding **collapsible website-style sidebar menus** (sliding drawer or fade toggle) on top of content slides.
- Wiring **invisible Action Button overlays**, **ScreenTips**, and PDF-safe internal slide links.
- Building **Mouse-Over Hover Zoom** cards for desktop kiosks and product showcases.

---

## Progressive Disclosure Reference
- [Zoom Dashboards, Collapsible Sidebars & Navigation UX](./zoom-and-sidebar-ux.md) — Complete step-by-step builds, exact English Ribbon paths, XML/PDF behavior, timing specs, device warnings, and troubleshooting.

---

## Quick Navigation Pattern Selector
| Goal | Best Pattern | Primary Ribbon Path | Expected Visual Result |
| :--- | :--- | :--- | :--- |
| Executive Q&A / chapter hub | Summary / Section Zoom | `Insert > Zoom > Summary / Section Zoom` | Clicking a tile zooms smoothly into the chapter and returns to the hub |
| Visual map / document callouts | Slide Zoom + Custom Icon | `Insert > Zoom > Slide Zoom` → `Change Image` | Map pins dive into detail slides with zero gray border frames |
| Continuous nested dive | Infinite Zoom | `Transitions > Morph` + `After: 00:00.00` | Seamless self-advancing camera dive without stalling for clicks |
| App-like section dock | Morph Icon Bar | `Ctrl + K` (link **first**) + duplicate + `Morph (0.50 s)` | Active pill glides fluidly to the selected icon while content slides in |
| Website-style drawer | Collapsible Sidebar | `Motion Paths > Lines` or `Fade` + `Trigger > On Click of` | Hamburger button slides or fades a full-height drawer open/closed |
| Grouped `Icon + Text` button | Invisible Action Overlay | `Insert > Shapes > Action Buttons > Custom` | Entire button zone is clickable with zero underlines or color shifts |
| Desktop hover showcase | Mouse-Over Hover Zoom | `Insert > Action > Mouse Over` + BG reset | Hovering inflates/flips a card; moving off-card resets to resting hub |

---

## Core Build Workflow
1. **Plan Sections & Layers:** Group slides into named Sections (`Home > Section > Add Section`) and rename every toggle/cover shape inside `Selection Pane` (`Alt + F10`) *before* wiring triggers or actions.
2. **Lock Linear Advance:** On interactive hub/menu slides, uncheck `Transitions > Timing > Advance Slide > On Mouse Click` so stray clicks cannot break flow.
3. **Link Before Duplicating:** Assign all `Ctrl + K` hyperlinks, `ScreenTips`, and `Action Settings` on Slide 1 *first*, then duplicate (`Ctrl + Shift + D` for slides / `Ctrl + D` for objects) to avoid multiplying manual edits.
4. **Cover Groups with Invisible Hit Zones:** Place a `100%` transparent solid-fill rectangle (`No Outline`) over grouped `Icon + Text` buttons instead of linking groups directly.
5. **Audit Full Navigation:** Run `Shift + F5` and test every link, hover reset, `Return to Zoom` toggle, and back-to-home corner button (and test exported PDF links if delivering a read-ahead).

---

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** remove the default gray frame on Zoom thumbnails (`Zoom > Zoom Border > No Outline`) and turn off default reflections (`Zoom Effects > Reflection > None`).
- **ALWAYS** link navigation icons *before* duplicating slides across sections (`N` links instead of `N × N`).
- **ALWAYS** use a **100% transparent Solid Fill** rectangle (`No Outline`) over grouped `Icon + Text` cards for reliable hit-testing across all PowerPoint builds.
- **ALWAYS** rename hamburger toggles and hover cover rectangles in `Selection Pane` (`Alt + F10`) before attaching `Trigger` or `Action` links.
- **ALWAYS** add a `Mouse Over > Slide 1` reset trigger on the background behind Hover Zoom cards.
- **ALWAYS** hold **`Shift`** when dragging `Motion Paths > Lines` endpoints for collapsible drawers to prevent vertical drift.

### NEVER DO
- **NEVER** attach a hyperlink directly to a **Grouped** `Icon + Text` object (PowerPoint disables hyperlinks on groups) or rely only on exact letter strokes.
- **NEVER** leave `Return to Zoom` checked on a multi-slide section when presenters need to advance linearly through subsequent sub-slides.
- **NEVER** leave `Advance Slide: On Mouse Click` enabled on an auto-advancing **Infinite Zoom** slide or branching hub slide.
- **NEVER** rely on **`Mouse Over`** hover actions for tablets, iPads, phones, or touchscreens—build a `Mouse Click` variant instead.
- **NEVER** forget a persistent **Home / Back** button (placed on the `Slide Master` or top corner) on deep-dive slides where `Return to Zoom` is unchecked.

---

## Official References
- Microsoft Support — Use Zoom for PowerPoint: https://support.microsoft.com/en-us/office/use-zoom-for-powerpoint-to-bring-your-presentation-to-life-9d6c12ad-f7ea-47cf-a1fb-b1b792978935
- Microsoft Support — Morph transition tips and tricks: https://support.microsoft.com/en-us/office/morph-transition-tips-and-tricks-bc7f48ff-f152-4ee8-9081-d3121788024f

---

## Protocol & Verification Gate

Follow [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) for multilingual execution, 2-round intake (Fast-Track skip + Pre-Build Brief), and Anti-AI-Slop rules.

- **Intake focus:** Confirm (1) pattern (Summary/Section/Slide/Infinite Zoom, Morph icon bar, sliding/Fade drawer, Hover kiosk), (2) `4–6` sections + `Return to Zoom`, (3) desktop mouse vs. touch/tablet vs. PDF, (4) `0.50 s` Morph / `0.40 s` `Shift`-locked drawer, (5) editorial light (`#F7F8FA`) + 1 accent HEX, (6) language/RTL anchor edge/numerals.
- **RTL & cross-locale IDs:** Mirror drawers to **right edge** (invert X-offset Motion Paths), place Morph docks/Home on leading edge, flip arrows, keep `Selection Pane` IDs ASCII (`Btn_Menu`, `Drawer_Panel`, `Hit_Home`), budget `20–35%` expansion, `1.25–1.35×` CJK line height, zero `byChar` on cursive titles.
- **Verify:** `Shift+F5` test of *every* Zoom tile, drawer open/close, invisible hit-zone (`>= 44 px`), and Home/Back button; `Advance Slide > On Mouse Click` unchecked on hub slides; zero `Mouse Over` on touch decks; internal PDF links tested. Coordinate via [`powerpoint-studio-orchestrator`](../../powerpoint-studio-orchestrator/SKILL.md).
