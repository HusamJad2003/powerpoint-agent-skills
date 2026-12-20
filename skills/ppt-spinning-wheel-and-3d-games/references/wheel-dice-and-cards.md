# Spinning Wheels, 8-Slice Menus, Rotating 3D Cards & Dice Recipes

> Complete step-by-step builds with official Microsoft PowerPoint **English UI** click paths, exact numeric parameters, wobble fixes, and **expected visual results**.

---

## 1. DIY Pie-Chart Spinning Wheel / Wheel of Fortune

### Method A: Pie Chart Method (Zero Wobble, Perfectly Centered)
1. **Insert Equal Pie Chart:** `Insert > Chart > Pie` (2D Pie Chart).
   - In the embedded chart datasheet (`Chart Design > Edit Data`), put participant names or numbers (`1–12+`) in **Column A** and **identical values** (e.g., `1`, `15`, or `20`) in **Column B** for every slice. Close the Chart Data Editor.
2. **Style & Label Cleanly:**
   - Choose a clean chart style (e.g., Style 12 under `Chart Design`) and delete both **Chart Title** and **Legend**.
   - Go to `Chart Design > Add Chart Element > Data Labels > More Data Label Options`:
     - **Uncheck** `Value`
     - **Check** **`Category Name`** (or **`Value From Cells`** pointing to Column A).
3. **CRITICAL — Eliminate Wobble:**
   - Select the finished Pie Chart → **Cut (`Ctrl + X`)** → Right-click slide → **`Paste as Picture`**.
   - *Why:* Live native Pie Charts rotate around an unstable label-adjusted bounding box and wobble off-center. Converting to a Picture locks a true circular center.
4. **Add Pointer, `SPIN` Button & Optional `Anchor`:**
   - Place a static **Triangle** pointer arrow centered at the top rim of the wheel (`Shape Format > Align > Align Center`).
   - Draw an oval **`SPIN / STOP`** button (optional: add an identical oval named `Anchor` directly behind it for tactile click pulse feedback).
   - Rename objects in `Selection Pane` (`Alt + F10`): `Wheel_Pic`, `Btn_Spin`, `Anchor`.
5. **Wire Start + Manual Brake Trigger Stack:**
   - Select `Wheel_Pic` → `Animations > Add Animation > Emphasis > Spin`.
   - Open `Animation Pane` → double-click `Spin` → **`Timing` tab**:
     - **Duration:** **`0.50 s` (Very Fast)** *(prevents participants from timing their click—avoid `2.0 s`–`3.0 s`!)*
     - **Repeat:** **`Until Next Click`**
     - **Triggers:** **`Start effect on click of: Btn_Spin`**
   - **Manual Brake (Crucial!):** With `Wheel_Pic` selected, click **`Animations > Add Animation > Entrance > Appear`** *(do NOT click the main gallery!)*. Drag `Appear` directly below `Spin` under the **same `Btn_Spin` Trigger** inside `Animation Pane`.
   - *(Optional `Anchor` Pulse)*: Select `Anchor` → `Fade` (`0.10 s`), set under the same `Btn_Spin` Trigger so the button pulses cleanly on press.
- **Expected Visual Result:** First click on `SPIN` whips the wheel smoothly around its exact center (`0.50 s`/rev); second click fires `Appear` and instantly brakes the wheel on an unpredictable winning slice under the pointer.
- **Common Mistake:** Forgetting `Repeat: Until Next Click` (wheel stops after 1 revolution) or skipping `Paste as Picture` (wheel wobbles sideways).

### Method B: Custom Vector Shapes Wheel (Full Brand Art Control)
1. Draw a **`4.5"`** circle (`Shift` + drag for exact square aspect ratio).
2. Divide symmetrically using rotated thin rectangles (**`0.01"`** width) or radial pie/arc SVG slices, adding rotated text labels inside each wedge.
3. Group all wheel parts (**`Ctrl + G`**) and apply the exact same `Spin (0.50 s, Until Next Click)` + `Add Animation > Appear` brake stack triggered on `Btn_Spin`.

---

## 2. ClassPoint Instant Classroom Spin Wheel & Web Alternatives

### ClassPoint Desktop Add-In (Zero Animation Setup)
Best when presenters need live random selection on *any* slide without building graphics.
1. Install desktop **`ClassPoint`** (`classpoint.io`) — adds a **ClassPoint** tab inside Windows desktop PowerPoint *(not PowerPoint Online)*.
2. Populate your roster via **`ClassPoint > Class List`** in edit mode, or let participants join live in Slide Show via `classpoint.app` + your class code.
3. During Slide Show, click the **`Name Picker`** icon on the bottom ClassPoint toolbar on *any* slide.
4. Click the wheel to spin! Award participation **Stars**, click outside the card to exclude already-picked names from future rounds, switch modes (**`Wheel`**, **`Emoji Cards`**, or **`Auto Pick`** multiple names), or click **`Reset`** to reshuffle.
- **Expected Visual Result:** A crisp, synced spinning wheel modal floats directly over your live slide—zero hyperlinks or slide jumps required.

### Zero-Code Web Alternatives (30+ Live Phone Entries)
- **AhaSlides (`ahaslides.com`):** Add a **`Spinner Wheel`** slide where audiences submit their own names from phones or auto-import from quiz players.
- **Wheel of Names:** Instant zero-install browser backup when corporate IT blocks PowerPoint add-ins.

---

## 3. 8-Slice Spinning Wheel Navigation Menu

An eye-catching radial menu for workshops, training modules, or interactive kiosks with 5–8 chapters.

1. **Build the 8-Slice Wheel:** Arrange 8 individual pie/arc segments evenly around a center circle (`Shift`-aligned), limiting the palette to **`3–4` theme colors max**.
2. **Place & Ungroup the Hamburger Icon:** Insert a hamburger menu icon on the center circle (`Insert > Icons`). Right-click → **`Group > Ungroup`** (click **`Yes`** to convert to Microsoft Office drawing object), then **`Ungroup`** a second time so the 3 horizontal bars become independent shapes.
3. **Animate Hamburger Bars:** Apply `Animations > Motion Paths > Lines` (**`0.50 s`**, `With Previous` converging toward center, then `After Previous` back out). Copy across bars with **`Animation Painter`** (`Alt + Shift + C`).
4. **LINK BEFORE DUPLICATING:** On Slide 1, select each slice/icon (or invisible 100% transparent overlay) → **`Ctrl + K`** → `Place in This Document` → target section slide. *(Linking once avoids `8 × 8 = 64` manual links!)*
5. **Duplicate & Rotate Across 8 Slides:** Duplicate Slide 1 (`Ctrl + Shift + D`) for each chapter. On Slide *N*, rotate the wheel so slice *N* aligns with the active pointer; set active slice to `0%` transparency and **inactive slices to `Solid Fill` at `80%` transparency**.
   - *More than 8 slides?* Link each slice to its section's *first* slide and flow sub-slides linearly right after it.
6. **Apply Morph:** Select all 8 menu slides → **`Transitions > Morph`** (`Duration: 1.00 s`).
- **Expected Visual Result:** Clicking any slice gracefully spins the entire wheel `1.0 s` to bring that section to the pointer while dimming inactive slices and animating the center hamburger icon.

---

## 4. Rotating Interactive Cards & 3D Flipping Photo Cards

### Method A: 3D Flipping Photo Cards with Morph (`180°` Reveal)
Ideal for team bios, product front/back specs, or before/after comparisons.
1. On a clean dark slide, draw a **Rounded Rectangle** (`16 cm` height × `9 cm` width, `No Outline`) and fill with a portrait/product photo (`Format Shape > Fill > Picture or texture fill`).
2. Prepare the reverse text/info card matching exact dimensions and apply subtle **3-D Format** depth (`Depth: 4–6 pt`) and **3-D Rotation** so one side displays the photo and the reverse displays details (or place two grouped faces back-to-back).
3. Duplicate the slide (`Ctrl + Shift + D`).
4. On **Slide 1**, keep the card compact in resting position; on **Slide 2**, **enlarge the card** and rotate it **`180°`** (`Format Shape > Effects > 3-D Rotation > X Rotation: 180°`) to reveal the back side.
5. Apply **`Transitions > Morph`** (`Duration: 2.00 s` — or `1.00 s` for snappier decks) to **both** Slide 1 and Slide 2 so forward and backward navigation both flip smoothly!
- **Expected Visual Result:** Navigating from Slide 1 to Slide 2 lifts the card forward in size while smoothly executing a dramatic `180°` 3D flip to show the rear specs.

### Method B: Click/Hover Rotating Card Hub
- Combine Section 4's card flip with `Insert > Action > Mouse Over` (desktop kiosks) or `Mouse Click` (tablets/touchscreens) linking each card thumbnail to its dedicated flipped detail slide, plus a background reset link back to the hub.

---

## 5. Interactive 3D Rotating Dice

Two proven approaches—choose **Stacked Trigger Roll** for an instant single-slide click game, or **Morph 3D Roll** for smooth physical tumbling across clicks.

### Method A: Single-Slide 6-Layer Trigger Roll (`ROLL` Button)
1. **Insert Stock 3D Die:** `Insert > 3D Models > Stock 3D Models` → search **`dice`**.
2. **Duplicate 6 Times:** Press `Ctrl + D` to create 6 copies. Open `Selection Pane` (`Alt + F10`) and rename them **`dice 1`**, **`dice 2`**, **`dice 3`**, **`dice 4`**, **`dice 5`**, **`dice 6`**.
3. **Orient All 6 Faces:** Drag each die's central 3D orbit handle so `dice 1` faces straight forward showing **1**, `dice 2` shows **2**, up to `dice 6` showing **6**.
4. **Stack Centered:** Select all 6 dice → `Shape Format > Align > Align Center` + `Align Middle`.
5. **Add `ROLL` Trigger:** Draw a styled **`ROLL`** button shape and rename it `Btn_Roll`.
6. **Cycle Face Animations:**
   - Apply paired **`Exit > Disappear`** + **`Entrance > Appear`** animations across `dice 1..6` (**`0.50 s`** duration per step, **`Start: With Previous`** with staggered `Delay`), all stacked under **`Trigger > On Click of: Btn_Roll`**.
   - Optionally mix subtle `Swing` / `Jump & Turn` 3D emphasis bursts during the rapid cycle before stopping cleanly on the target face.
- **Expected Visual Result:** Clicking `ROLL` snaps rapidly through authentic 3D-lit die faces and settles cleanly on a sharp, readable top face (`1–6`).

### Method B: Morph 3D Tumbling Roll (Multi-Slide)
1. Insert a single 3D die on Slide 1 showing face 1.
2. Duplicate Slide 1 (`Ctrl + Shift + D`) 5 times; on each slide, spin the die along X/Y/Z axes to a new angle landing cleanly on another face (`2`–`6`) and optionally shift it slightly right/left across the board.
3. Apply **`Transitions > Morph`** (`Duration: 0.50–0.75 s`) across all slides.
- **Expected Visual Result:** Each click sends the 3D die physically tumbling through space with realistic lighting and landing cleanly on the new face.

---

## 6. Additional Wheel, Trigger & Dice Precision Specs

- **Custom Fragmented `4.5"` Shape Wheel (Zero Excel!):**
  1. `4.5"` `Oval` (`No Outline`, `Align Center/Middle`).
  2. `0.01"` wide `Rectangle` (`No Outline`, `Align Center/Middle`), `Ctrl+D` + **`Alt + Right Arrow`** rotated into 12 radial dividers.
  3. Select all → **`Shape Format > Merge Shapes > Fragment`**, copy the 12 slices to a clean slide, `Ctrl+G` → align → `Ungroup` → color each slice individually.
  4. Angle text labels **inward toward the center** so names remain legible regardless of stopping angle!
- **10-Slice Pie-Chart Wheel + Wingdings Center Button:** Use `10` equal rows + labels `1–10`, right-click → **`Format Data Labels`**: check **`Value From Cells`** and **uncheck `Value`** *(prevents printing raw weight values next to every name!)*. Add a **Wingdings** Play/Pause glyph inside the center circle trigger!
- **Live Pie-Chart `Spin` vs. `Paste as Picture` Trade-Off:**
  - *Best default:* **`Paste as Picture`** (guarantees zero geometric center wobble!).
  - *Editable alternative:* Keep live Pie Chart (`Style 12`, `3 pt` outline), wire **`Spin` (`1.0 s Fast`, `Until Next Click`)** + **`Add Animation > Appear`** on the exact same trigger button — fast roster edits, slightly verify label bounding box stays centered.
- **Spin Sound Effect:** Attach a short `.wav` wheel-tick/spin sound inside `Effect Options > Sound` for live workshop energy.
- **Invisible 6-Zone 3D Dice Trigger Specs:** Create 6 numbered trigger rectangles (**`1.8" × 1.3"`**), wire each to `Appear` (`0.5 s` + sound) on its matching face (`dice 1..6`) and `Disappear` (`With Previous`) on the other 5, then set fill + text transparency to **`100%`** over the stacked die!
- **3D Flashlight Spot Game:** Full-slide black cover rectangle + `.glb` flashlight (`CGTrader.com`) + radial gradient spotlight mask revealing hidden clues on click.
- **More No-Code Web Alternatives:** **`AhaSlides`** (`Quiz and Game > Spinner Wheel`, up to **30+ live phone entries**, `< 20` chars, `Update Wheel`), **`Wordwall`**, **`Wheel of Names`**, and **Canva Mobile `Apps > Wheel`** (one name per line — see [`ppt-mobile-tablet-and-web-decks`](../../ppt-mobile-tablet-and-web-decks/SKILL.md)).

---

<!-- ARCHIVED_FULL_SKILL_DETAILS_V7 -->
## Quick Reference Appendix (Archived Verbatim from `SKILL.md`)

# PowerPoint Spinning Wheel & 3D Games

Gamify workshops, trainings, classrooms, and interactive portfolios with **zero-wobble spinning wheels**, **8-slice rotating navigation menus**, **3D flipping cards**, and **3D tumbling dice**—built natively in PowerPoint (plus instant add-in/web options).

---

## When to Use This Skill
- Creating a **DIY Wheel of Fortune / Random Name Picker** with 12+ equal slices that starts and stops unpredictably on click.
- Building an **8-slice spinning wheel navigation menu** with animated hamburger bars and `Morph (1.00 s)`.
- Designing **3D flipping photo cards** (`180°` Morph rotation + size scale) or **rotating interactive cards** for team bios and product specs.
- Adding **interactive 3D rotating dice** (`1–6` stacked 3D models or Morph tumbling roll) for board games and icebreakers.
- Launching an instant **ClassPoint** classroom spin wheel (with Stars, Auto Pick, Emoji Cards) or **AhaSlides / Wheel of Names** fallback for 30+ live phone entries.

---

## Progressive Disclosure Reference
- [Spinning Wheels, 8-Slice Menus, 3D Cards & Rotating Dice Recipes](./wheel-dice-and-cards.md) — Step-by-step builds with official English Ribbon paths, exact timings/angles, wobble-fix instructions, custom shapes method, and ClassPoint/web alternatives.

---

## Quick Gamification Selector
| Deliverable | Best Technique | Critical Setting | Expected Visual Result |
| :--- | :--- | :--- | :--- |
| Fair raffle / name picker (offline) | Pie-Chart Spin Wheel | Cut & **Paste as Picture** + `Spin 0.50 s` + `Appear` brake | Centered rapid spin; second click brakes cleanly under pointer |
| Custom-branded wheel art | Custom Shapes Wheel | `4.5"` circle + `0.01"` dividers + `Ctrl + G` | Bespoke vector wheel with exact brand palette |
| 30+ live phone entries | AhaSlides / Wheel of Names | Live audience input / quiz import | Crowd adds own names live from phones in seconds |
| Zero-setup classroom picker | ClassPoint Add-in | `Name Picker` toolbar icon (desktop PPT only) | Instant wheel / Emoji Cards / Auto Pick + Stars over any slide |
| Creative 5–8 topic menu | 8-Slice Spinning Menu | `80%` transparent inactive slices + `Morph 1.00 s` | Wheel rotates active slice to pointer as hamburger morphs |
| Team bio / spec card reveal | 3D Flipping Photo Card | `180°` 3D rotation + size scale + `Morph 2.00 s` | Card pops forward & flips 180° to reveal details on back |
| Board game / icebreaker roll | 3D Rotating Dice | 6 stacked `dice 1..6` + `0.50 s` `ROLL` trigger | Snappy tumbling cycle landing cleanly on faces 1–6 |

---

## Core Build Workflow
1. **Center & Flatten Before Spinning:** Always convert live native Pie Charts to a static **Picture** (`Ctrl + X` → `Paste as Picture`) so text label widths never shift the rotation center.
2. **Rename Trigger Elements First:** Open `Selection Pane` (`Alt + F10`) and name `Btn_Spin`, `Anchor`, `Wheel_Pic`, `Btn_Roll`, `dice 1..6` before adding animations.
3. **Wire Dual Start/Brake Stacks Safely:** Apply `Emphasis > Spin` (`0.50 s`, `Repeat: Until Next Click`), then click **`Animations > Add Animation`** (never the main gallery!) to add **`Entrance > Appear`** as the brake under the **exact same Trigger**.
4. **Lock Slide Advance:** Disable `Transitions > Timing > Advance Slide > On Mouse Click` on wheel/dice slides so missed clicks never skip ahead.
5. **Test Rotation & Centering (`Shift + F5`):** Run at least 5 consecutive start/stop clicks to verify zero wobble, unpredictable stops, and clean alignment with the top pointer triangle.

---

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** enter **identical numeric values** (e.g., `1`, `15`, or `20`) in Column B of PowerPoint's built-in Chart Data Editor so every slice has equal win probability.
- **ALWAYS** **Cut & Paste as Picture** when spinning a Pie Chart—eliminates bounding-box wobble completely.
- **ALWAYS** set spinning wheel duration to **`0.50 s` (Very Fast)** with **`Repeat: Until Next Click`** so participants cannot time their stop click.
- **ALWAYS** use **`Animations > Add Animation`** when stacking the **`Appear`** brake under `Spin`.
- **ALWAYS** apply **`Transitions > Morph`** to **both** slides for 3D Flipping Photo Cards if presenters will navigate backward and forward during Q&A.
- **ALWAYS** link icons/slices on Slide 1 *before* duplicating across all 8 slides of an 8-slice spinning menu.

### NEVER DO
- **NEVER** apply a `Spin` animation directly to a live native Pie Chart (causes off-center wobble and ignores label bounding fixes).
- **NEVER** set wheel spin duration to `2.0 s`–`3.0 s` (participants can visibly track and game the stop slice).
- **NEVER** forget `Repeat: Until Next Click`—without it, the wheel stops rigidly after a single 360° turn.
- **NEVER** use the main Animations gallery to add `Appear` on top of `Spin`—it overwrites and deletes the `Spin` animation.
- **NEVER** leave ClassPoint running in PowerPoint Online—install the Windows desktop add-in.

---

## Protocol & Verification Gate

Follow [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) for multilingual execution, 2-round intake (Fast-Track skip + Pre-Build Brief), and Anti-AI-Slop rules.

- **Intake focus:** Confirm (1) mechanic (Pie-Chart Wheel, vector wheel, 8-slice Morph menu, 3D flip cards, 6-layer dice, ClassPoint Name Picker, web wheel for `30+` live users), (2) entries/`8–12` equal slices (`1` in Col B), (3) `0.50 s` `Spin` + brake / `1.00 s` Morph menu / `2.00 s` 180° flip, (4) offline desktop vs. ClassPoint/web, (5) 3–4 tone alternating palette + top pointer, (6) language/RTL/localized `SPIN`/`ROLL`/`FLIP`.
- **RTL & ASCII IDs:** Mirror 8-slice menu reading/pointer order, right-align flip-card backs (`rtl="1"`), check radial label clearance *before* `Paste as Picture`, keep `Selection Pane` IDs ASCII (`Btn_Spin`, `Wheel_Pic`, `Anchor`, `Btn_Roll`, `dice 1..6`), zero `byChar` on cursive headings.
- **Verify:** Pie chart flattened via `Cut > Paste as Picture`, `5+` `Shift+F5` spin/stop clicks (zero wobble), brake `Appear` shares exact Trigger with `Spin` (`Add Animation`), `Advance Slide > On Mouse Click` off, bidirectional `Morph` on both flip slides, `dice 1..6` cycling & projection readability. Coordinate via [`powerpoint-studio-orchestrator`](../../powerpoint-studio-orchestrator/SKILL.md).
