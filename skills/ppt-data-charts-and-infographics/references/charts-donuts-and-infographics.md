# Animated Data Charts, 270° Donut Counters & Infographic Recipes

> Every recipe specifies **exact EN + AR Ribbon click paths**, **math formulas**, **timings**, and the **Expected Visual Result | النتيجة البصرية المتوقعة**.

---

## 1. Highlighted Excel-to-PowerPoint Chart (Live Data + `By Series`)

Isolates key performers (e.g., Top 3 bars) so you can talk through context *first* and spotlight winners *next*—while keeping live Excel refresh links intact.

1. **In Excel:**
   - Format the base chart series in **neutral Gray**.
   - Add a **2nd helper series** using a formula (e.g., `IF` / `LARGE`) isolating only the top 3 values in your **Brand Accent color**, and overlap the series (`100%` overlap).
2. **Paste Linked into PowerPoint:**
   - Copy chart (`Ctrl+C`) → in PowerPoint choose **`Paste > Keep Source Formatting & Link Data | لصق > الاحتفاظ بتنسيق المصدر وربط البيانات`**.
   - *(Never paste as a static Picture—that breaks both live updates and `By Series` animations!)*
3. **Animate Selectively:**
   - Apply `Animations > Wipe | حركات > مسح` or `Fade | تلاشي` (`Appear` for ultra-clean consulting decks).
   - Open `Animations > Animation Pane | جزء الحركة`.
   - Click `Animations > Effect Options | خيارات التأثير` → switch from `As One Object` to **`By Series | حسب السلسلة`** (or **`By Category`**, **`By Element in Series`**, **`By Element in Category`**).
   - Expand the chart group inside `Animation Pane`: set **Chart Background / Axes** to **`With Previous`**, baseline Gray series to **`After Previous`**, and Highlight Accent series to **`On Click`**.
- **Expected Visual Result:** Empty axes appear automatically so the room understands the metric; gray baseline bars enter for context; on your cue, the 3 winning accent bars sweep up to prove your Action Title.

### Alternative Progressive Chart Methods
- **Masking Method:** Cover future bars/line segments with background-colored rectangles (`No Outline`) and trigger `Exit > Disappear` / `Fade` on click.
- **Multi-Slide Method:** Duplicate the chart slide—Slide 1 shows axes only, Slide 2 adds Series A, Slide 3 adds Series B (`Transitions > Fade` or `Morph`). *(Best for rock-solid PDF handouts too!)*

---

## 2. Exact-Angle Animated `270°` Donut KPI Ring

1. Insert a Donut Chart (`Insert > Chart > Doughnut | إدراج > مخطط > دائري مجوّف`) or draw a **`Partial Circle`** shape (`9 cm × 9 cm`) serving as an animated cover/arc.
2. **Exact Spin Math:** `Spin Angle = 360 × Percentage`
   - Examples: `25% = 90°`, `50% = 180°`, **`75% = 270°`**, `85% = 306°`.
3. Apply `Animations > Emphasis > Spin | تأكيد > تدوير`.
4. Open `Animation Pane > Effect Options`: enter the exact degree value (e.g., **`270`**) in **Custom**, and set **`Duration: 1.00 s`**.
5. Pair with a crisp centered bold KPI figure (`75%`) animating via `Fade` (`With Previous`, `0.50 s` delay).
- **Expected Visual Result:** The donut ring sweeps smoothly from 12 o'clock around to the exact percentage angle in 1 second, reinforcing the big KPI number.

---

## 3. Animated Bar Charts Rising Cleanly from Zero Baseline

### Method A: Measured `10%` Grid + Morph (Ultra-Exact Heights)
1. Off-canvas to the left/right, stack **`10` white outlined reference rectangles** (`0.85 cm` height each = **`8.5 cm`** total height → each block = **`10%`**!).
2. **Slide 1 (Zero State):** Align all bar rectangles flat at `0%`. Place a **background-matching masking rectangle** (`No Outline`) directly below the baseline. Match percentage label font colors to the background (invisible).
3. **Duplicate Slide (`Ctrl+D`) → Slide 2 (Final State):** Hold `Shift` and drag each bar upward to snap against its exact `%` block (e.g., `90%`, `40%`, `55%`). Restore visible label colors.
4. Keep the `10%` guide stack off-canvas (Smart Guides still snap without rendering in Slide Show!).
5. Apply **`Transitions > Morph | تحويل تدريجي`** (`Duration: 1.25 s`).

### Method B: Masked `Fly In` Baseline Bars
1. Place a **background-matching rectangle** (`No Outline`) flush below the X-axis baseline to hide bars before entrance.
2. Apply `Animations > Fly In` (**From Bottom**, `1.00–1.50 s`, `Smooth End: Max`) to the bars.
3. Stagger value labels with **`With Previous` + `0.20 s` delay** (`Float In: 0.50 s` or `Motion Path > Lines > Up: 0.75 s`).
- **Expected Visual Result:** Bars grow cleanly out of the horizontal X-axis baseline—never visibly flying across the bottom margin of the slide.
- **Common Mistake:** Forgetting the bottom masking rectangle (or leaving a border on it), which exposes the trick immediately.

---

## 4. Multi-Step Infographics: SmartArt Cycles, 3D Ribbons & Staircase Pies

### Recipe A: SmartArt Cycle → Ungrouped Rotating Ring Morph
1. Type step labels separated by `Enter` inside a text box → right-click → `Convert to SmartArt | تحويل إلى SmartArt` (or `Insert > SmartArt > Cycle > Basic Pie`).
2. Select SmartArt → `SmartArt Design > Convert > Convert to Shapes` → press **`Ctrl+Shift+G`** to Ungroup. Remove all outlines; align `Center` & `Middle`.
3. Draw a center cutout circle, duplicate once per slice, and use **`Shape Format > Merge Shapes > Subtract | طرح`** to carve separated ring segments.
4. Insert crisp white icons, **`Ctrl+G` group each slice with its own icon**, duplicate slides per step, rotate/enlarge the active slice, add off-canvas callout text, and apply **`Transitions > Morph` (`1.00 s`)**.

### Recipe B: 3D Staircase Extruded Pie Infographic
1. Insert a **`Pie` or `Donut` Chart** with equal values (e.g., `7` slices of `1`), delete title & legend.
2. Cut (`Ctrl+X`) → **`Paste Special > Picture (Enhanced Metafile / Graphic)`** → **Ungroup twice (`Ctrl+Shift+G` ×2)** → remove ALL outlines (**critical!**).
3. Open `Format Shape > Effects`:
   - **`3-D Rotation > Presets > Isometric Top Up`**
   - **`3-D Format > Depth`** (e.g., `15–25 pt`) + subtle lighting/material preset.
4. Offset slices vertically in a clean staircase (reorder Z-stacking so back slices tuck behind front ones). Add subtle shadows, rotated white icons, arrow callouts, and staggered `0.75 s` reveals.

### Recipe C: 3D Folded Infographic Ribbon
1. Draw a vertical colored ribbon rectangle (`No Outline`).
2. Add two small right triangles at the corners (**`50%` transparency**, flip one via `Rotate > Flip Horizontal`) to fake folded shadow creases.
3. Layer a darker-shade gradient backing rectangle behind the ribbon to create realistic 3D wrap-around depth.

### Recipe D: Custom Slow-Motion Zoom Combo
Stack 3 animations via **`Add Animation`** on any infographic callout badge:
1. `Entrance > Zoom` (`0.50 s`)
2. `Emphasis > Grow/Shrink` set to **`50%`** (`0.01 s`)
3. `Emphasis > Grow/Shrink` back to **`100%`–`120%`** (target size)
*(Copy completed animation stacks effortlessly with `Animation Painter` — `Alt+Shift+C`.)*

---

## 5. Animated Horizontal Milestone Timeline

1. **Draw Track:** Draw a straight horizontal line (`Shift + Drag`, **`1.5 pt`** weight), add milestone circles (`Ctrl+D` across dates), vertical connector ticks, and grouped text boxes (`Ctrl+G`).
2. **Exact `Animation Pane` Timeline Sequence:**
   | Element | Animation | Direction / Effect | Start | Duration | Delay |
   | :--- | :--- | :--- | :--- | :---: | :---: |
   | **Horizontal Track Line** | `Wipe` | `From Left` | `On Click` | `0.50 s` | `0.00 s` |
   | **Milestone Circle + #** | `Zoom` | Center | `With Previous` / `After Previous` | `0.50 s` | `0.25 s` |
   | **Vertical Tick Line** | `Wipe` | `From Top` | `After Previous` | `0.25 s` | `0.00 s` |
   | **Text Callout Group** | `Float In` | `Float Down` | `With Previous` | `0.50 s` | `0.00 s` |
3. **Multi-Slide Scrolling Roadmap:** Pair consecutive timeline slides with **`Transitions > Push (From Right)`** — or stage the next event off-canvas to the right and apply **`Transitions > Morph`**.
- **Expected Visual Result:** Each milestone unfolds smoothly in a rhythmic wave with one single click instead of 12 awkward clicks.
