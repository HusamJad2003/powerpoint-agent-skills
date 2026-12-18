# Spinning Wheels, 8-Slice Menus, Rotating 3D Cards & Dice Recipes

> Complete step-by-step builds with `English UI | العربية` click paths, exact numeric parameters, wobble fixes, and **expected visual results**.

---

## 1. DIY Pie-Chart Spinning Wheel / Wheel of Fortune (العجلة الدوارة العشوائية)

### Method A: Pie Chart Method (Zero Wobble, Perfectly Centered)
1. **Insert Equal Pie Chart:** `Insert > Chart > Pie | إدراج > مخطط > دائري` (2D Pie Chart).
   - In the embedded Excel sheet, put participant names or numbers (`1–12+`) in **Column A** and **identical values** (e.g., `1`, `15`, or `20`) in **Column B** for every slice. Close Excel.
2. **Style & Label Cleanly:**
   - Choose a clean chart style (e.g., Style 12 under `Chart Design`) and delete both **Chart Title** and **Legend**.
   - Go to `Chart Design > Add Chart Element > Data Labels > More Data Label Options`:
     - **Uncheck** `Value`
     - **Check** **`Category Name`** (or **`Value From Cells`** pointing to Column A).
3. **CRITICAL — Eliminate Wobble:**
   - Select the finished Pie Chart → **Cut (`Ctrl + X`)** → Right-click slide → **`Paste as Picture | لصق كصورة`**.
   - *Why:* Live Excel Pie Charts rotate around an unstable label-adjusted bounding box and wobble off-center. Converting to a Picture locks a true circular center.
4. **Add Pointer, `SPIN` Button & Optional `Anchor`:**
   - Place a static **Triangle** pointer arrow centered at the top rim of the wheel (`Shape Format > Align > Align Center`).
   - Draw an oval **`SPIN / STOP`** button (optional: add an identical oval named `Anchor` directly behind it for tactile click pulse feedback).
   - Rename objects in `Selection Pane` (`Alt + F10`): `Wheel_Pic`, `Btn_Spin`, `Anchor`.
5. **Wire Start + Manual Brake Trigger Stack:**
   - Select `Wheel_Pic` → `Animations > Add Animation > Emphasis > Spin | تأكيد > تدوير`.
   - Open `Animation Pane | جزء الحركة` → double-click `Spin` → **`Timing` tab**:
     - **Duration:** **`0.50 s` (Very Fast)** *(prevents participants from timing their click—avoid `2.0 s`–`3.0 s`!)*
     - **Repeat:** **`Until Next Click | حتى النقر التالي`**
     - **Triggers:** **`Start effect on click of: Btn_Spin`**
   - **Manual Brake (Crucial!):** With `Wheel_Pic` selected, click **`Animations > Add Animation > Entrance > Appear | دخول > ظهور`** *(do NOT click the main gallery!)*. Drag `Appear` directly below `Spin` under the **same `Btn_Spin` Trigger** inside `Animation Pane`.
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

## 3. 8-Slice Spinning Wheel Navigation Menu (قائمة التنقل الدوارة من 8 شرائح)

An eye-catching radial menu for workshops, training modules, or interactive kiosks with 5–8 chapters.

1. **Build the 8-Slice Wheel:** Arrange 8 individual pie/arc segments evenly around a center circle (`Shift`-aligned), limiting the palette to **`3–4` theme colors max**.
2. **Place & Ungroup the Hamburger Icon:** Insert a hamburger menu icon on the center circle (`Insert > Icons`). Right-click → **`Group > Ungroup`** (click **`Yes`** to convert to Microsoft Office drawing object), then **`Ungroup`** a second time so the 3 horizontal bars become independent shapes.
3. **Animate Hamburger Bars:** Apply `Animations > Motion Paths > Lines` (**`0.50 s`**, `With Previous` converging toward center, then `After Previous` back out). Copy across bars with **`Animation Painter`** (`Alt + Shift + C`).
4. **LINK BEFORE DUPLICATING:** On Slide 1, select each slice/icon (or invisible 100% transparent overlay) → **`Ctrl + K`** → `Place in This Document` → target section slide. *(Linking once avoids `8 × 8 = 64` manual links!)*
5. **Duplicate & Rotate Across 8 Slides:** Duplicate Slide 1 (`Ctrl + Shift + D`) for each chapter. On Slide *N*, rotate the wheel so slice *N* aligns with the active pointer; set active slice to `0%` transparency and **inactive slices to `Solid Fill` at `80%` transparency**.
   - *More than 8 slides?* Link each slice to its section's *first* slide and flow sub-slides linearly right after it.
6. **Apply Morph:** Select all 8 menu slides → **`Transitions > Morph | تحويل تدريجي`** (`Duration: 1.00 s`).
- **Expected Visual Result:** Clicking any slice gracefully spins the entire wheel `1.0 s` to bring that section to the pointer while dimming inactive slices and animating the center hamburger icon.

---

## 4. Rotating Interactive Cards & 3D Flipping Photo Cards

### Method A: 3D Flipping Photo Cards with Morph (`180°` Reveal)
Ideal for team bios, product front/back specs, or before/after comparisons.
1. On a clean dark slide, draw a **Rounded Rectangle** (`16 cm` height × `9 cm` width, `No Outline`) and fill with a portrait/product photo (`Format Shape > Fill > Picture or texture fill`).
2. Prepare the reverse text/info card matching exact dimensions and apply subtle **3-D Format** depth (`Depth: 4–6 pt`) and **3-D Rotation** so one side displays the photo and the reverse displays details (or place two grouped faces back-to-back).
3. Duplicate the slide (`Ctrl + Shift + D`).
4. On **Slide 1**, keep the card compact in resting position; on **Slide 2**, **enlarge the card** and rotate it **`180°`** (`Format Shape > Effects > 3-D Rotation > X Rotation: 180°`) to reveal the back side.
5. Apply **`Transitions > Morph | تحويل تدريجي`** (`Duration: 2.00 s` — or `1.00 s` for snappier decks) to **both** Slide 1 and Slide 2 so forward and backward navigation both flip smoothly!
- **Expected Visual Result:** Navigating from Slide 1 to Slide 2 lifts the card forward in size while smoothly executing a dramatic `180°` 3D flip to show the rear specs.

### Method B: Click/Hover Rotating Card Hub
- Combine Section 4's card flip with `Insert > Action > Mouse Over` (desktop kiosks) or `Mouse Click` (tablets/touchscreens) linking each card thumbnail to its dedicated flipped detail slide, plus a background reset link back to the hub.

---

## 5. Interactive 3D Rotating Dice (نرد ثلاثي الأبعاد دوّار)

Two proven approaches—choose **Stacked Trigger Roll** for an instant single-slide click game, or **Morph 3D Roll** for smooth physical tumbling across clicks.

### Method A: Single-Slide 6-Layer Trigger Roll (`ROLL` Button)
1. **Insert Stock 3D Die:** `Insert > 3D Models > Stock 3D Models | إدراج > نماذج ثلاثية الأبعاد > نماذج ثلاثية الأبعاد مخزنة` → search **`dice`**.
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
