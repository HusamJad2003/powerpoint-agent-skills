# Animated Data Charts, 270° Donut Counters & Infographic Recipes

> Every recipe specifies **exact official English Ribbon click paths**, **math formulas**, **timings**, and the **Expected Visual Result**.

---

## 1. Highlighted Native PowerPoint Chart (Helper Series + `By Series`)

Isolates key performers (e.g., Top 3 bars) so you can talk through context *first* and spotlight winners *next*—while keeping the embedded chart datasheet fully editable inside PowerPoint.

1. **In PowerPoint's built-in Chart Data Editor (`Chart Design > Edit Data`):**
   - Format the base chart series in **neutral Gray**.
   - Add a **2nd helper series** using a formula (e.g., `IF` / `LARGE`) isolating only the top 3 values in your **Brand Accent color**, and overlap the series (`100%` overlap).
2. **Keep Native Chart Editability:**
   - Avoid flattening the chart into a static Picture (`Ctrl+X` → `Paste as Picture`)—that breaks both datasheet updates and `By Series` animations!
3. **Animate Selectively:**
   - Apply `Animations > Wipe` or `Fade` (`Appear` for ultra-clean consulting decks).
   - Open `Animations > Animation Pane`.
   - Click `Animations > Effect Options` → switch from `As One Object` to **`By Series`** (or **`By Category`**, **`By Element in Series`**, **`By Element in Category`**).
   - Expand the chart group inside `Animation Pane`: set **Chart Background / Axes** to **`With Previous`**, baseline Gray series to **`After Previous`**, and Highlight Accent series to **`On Click`**.
- **Expected Visual Result:** Empty axes appear automatically so the room understands the metric; gray baseline bars enter for context; on your cue, the 3 winning accent bars sweep up to prove your Action Title.

### Alternative Progressive Chart Methods
- **Masking Method:** Cover future bars/line segments with background-colored rectangles (`No Outline`) and trigger `Exit > Disappear` / `Fade` on click.
- **Multi-Slide Method:** Duplicate the chart slide—Slide 1 shows axes only, Slide 2 adds Series A, Slide 3 adds Series B (`Transitions > Fade` or `Morph`). *(Best for rock-solid PDF handouts too!)*

---

## 2. Exact-Angle Animated `270°` Donut KPI Ring

1. Insert a Donut Chart (`Insert > Chart > Doughnut`) or draw a **`Partial Circle`** shape (`9 cm × 9 cm`) serving as an animated cover/arc.
2. **Exact Spin Math:** `Spin Angle = 360 × Percentage`
   - Examples: `25% = 90°`, `50% = 180°`, **`75% = 270°`**, `85% = 306°`.
3. Apply `Animations > Emphasis > Spin`.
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
5. Apply **`Transitions > Morph`** (`Duration: 1.25 s`).

### Method B: Masked `Fly In` Baseline Bars
1. Place a **background-matching rectangle** (`No Outline`) flush below the X-axis baseline to hide bars before entrance.
2. Apply `Animations > Fly In` (**From Bottom**, `1.00–1.50 s`, `Smooth End: Max`) to the bars.
3. Stagger value labels with **`With Previous` + `0.20 s` delay** (`Float In: 0.50 s` or `Motion Path > Lines > Up: 0.75 s`).
- **Expected Visual Result:** Bars grow cleanly out of the horizontal X-axis baseline—never visibly flying across the bottom margin of the slide.
- **Common Mistake:** Forgetting the bottom masking rectangle (or leaving a border on it), which exposes the trick immediately.

---

## 4. Multi-Step Infographics: SmartArt Cycles, 3D Ribbons & Staircase Pies

### Recipe A: SmartArt Cycle → Ungrouped Rotating Ring Morph
1. Type step labels separated by `Enter` inside a text box → right-click → `Convert to SmartArt` (or `Insert > SmartArt > Cycle > Basic Pie`).
2. Select SmartArt → `SmartArt Design > Convert > Convert to Shapes` → press **`Ctrl+Shift+G`** to Ungroup. Remove all outlines; align `Center` & `Middle`.
3. Draw a center cutout circle, duplicate once per slice, and use **`Shape Format > Merge Shapes > Subtract`** to carve separated ring segments.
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

## 5. Ratio Counter Segmented Arc + Hidden Mirror Counterweight Needle Pivot Trick

Builds a razor-accurate 180° semi-circular KPI gauge whose pointer needle sweeps cleanly around the center dial pin—zero wobbling or off-axis drifting!

### Palette & Geometry Specs
- **Background Canvas:** `#0F172A` (dark executive) or `#F8FAFC` (crisp light board deck).
- **Segmented 180° Arc Colors (Left → Right):**
  - Low (`0–33%`): `#EF4444` (Crimson)
  - Caution (`33–67%`): `#F59E0B` (Amber)
  - Target (`67–100%`): `#10B981` (Emerald)
  - *(Gap separation: `2 pt` canvas-colored outline around each slice creates clean modern tick splits.)*
- **Pointer Needle (`Isosceles Triangle`):** Length `5.8 cm`, Base `0.7 cm`, Fill `#FFFFFF` (dark canvas) or `#1E293B` (light canvas), `No Outline`, shadow `Angle: 90°, Dist: 4 pt, Blur: 8 pt, Transp: 65%`.
- **Center Pivot Cap (`Oval`):** `1.2 cm × 1.2 cm`, Fill `#38BDF8` (ring `#0F172A`, `2.5 pt` stroke), sits **on top of** the needle base.

### Exact Z-Order Stack (Back → Front)
```text
[Layer 5 — Front]   Numeric Ratio Readout Badge (placed just below pivot cap)
[Layer 4 — Mid-Hi]  Center Pivot Cap Oval (!!pivot_cap) — conceals seam cleanly
[Layer 3 — Mid]     Grouped Mirror-Counterweight Needle (!!gauge_needle)
[Layer 2 — Low]     3-Segment 180° Arc (Doughnut bottom 50% hidden OR Block Arc trio)
[Layer 1 — Back]    Soft Recessed Backing Semi-Circle + Subtle Outer Tick Marks
```

### The Hidden Mirror Counterweight Trick (Why Standard `Spin` Fails)
If you animate a single triangle needle with `Emphasis > Spin`, PowerPoint rotates it around the **triangle's own geometric center**, causing its base to break away from the dial pin!

1. **Build the 180° Segmented Arc:**
   - Option A (Chart): `Insert > Chart > Doughnut` with values `[1, 1, 1, 3]` → right-click chart → **`Format Data Series > Angle of first slice: 270°`**, **`Doughnut Hole Size: 68%`**. Set the bottom `3` slice to **`No Fill` / `No Outline`**.
   - Option B (Shapes): Place 3 `Block Arc` segments (`12 cm × 12 cm`) rotated into a clean `180°` arch with `2 pt` canvas-matched borders.
2. **Build the Balanced Needle Assembly:**
   - Draw the visible pointer triangle pointing straight **left** (`9 o'clock` = `0%` baseline), with its flat **base edge** touching the exact center pivot dot.
   - Duplicate the needle (`Ctrl+D`), go to **`Shape Format > Rotate > Flip Horizontal`**, and align its base edge **flush back-to-back** with the visible needle so it points straight **right** (`3 o'clock` = `100%`).
   - Set this duplicate counterweight twin to **`No Fill` and `No Outline`** (completely invisible!).
   - Select **both** triangles → press **`Ctrl+G` Group**! Because both halves share identical length across the base seam, the group's exact rotation center now locks **dead-on the gauge pivot dot**!
   - Rename the group **`!!gauge_needle`** in **`Selection Pane`** (`Alt+F10`).
3. **Exact Sweep Angle Formula:**
   $$\text{Rotation Angle} = 180^\circ \times \text{Target Ratio}$$
   - `25%` → **`45°`** CW | `50%` → **`90°`** CW | **`75%` → `135°` CW** | `92%` → **`165.6°`** CW.
4. **Animate or Morph:**
   - *Single-Slide Spin:* Apply **`Animations > Emphasis > Spin`**, open `Effect Options`, enter custom angle (e.g., `135°` CW), `Duration: 1.15 s`, **`Smooth End: 0.85 s`**. Pair numeric readout with `Fade` (`Delay: 0.45 s`).
   - *Multi-Slide Ratio Counter:* Duplicate slide (`Ctrl+D`), rotate `!!gauge_needle` clockwise to each milestone (`32% = 57.6°` → `68% = 122.4°` → `92% = 165.6°`), update KPI number, and apply **`Transitions > Morph`** (`0.90 s`).

- **Expected Live Motion Outcome:**
  - *What rotates:* The visible needle sweeps cleanly across the colored segments like a precision automotive tachometer—its flat base stays pinned invisibly behind the center pivot cap.
  - *What shifts/updates:* Stepping between Morph slides swings the needle forward or backward smoothly to the new target ratio while the readout updates.
  - *What stays locked:* The segmented arc, tick marks, and center cap remain rock-solid stationary.

---

## 6. 3D Glass Tube Liquid Fill Chart (Multi-Metric KPI Comparison)

Turns boring vertical column charts into 3–5 luminous glass laboratory cylinders filled with measured glowing liquids that rise synchronously out of zero baseline.

### Palette & Geometry Specs (4-Tube Executive Row)
- **Canvas Background:** `#0B1220` (dark slate makes glass sheen & liquid glow shine).
- **Tube Dimensions (Each Vessel):** Outer Glass Shell `3.0 cm × 9.2 cm` (`No Outline`), spaced evenly (`Shape Format > Align > Distribute Horizontally`).
- **Usable Liquid Track Height:** **`8.0 cm`** (`10` snapped `0.80 cm` guide blocks off-canvas → **`1 block = 10%`**!).
- **Inner Liquid Column Width:** `2.46 cm` (leaves crisp `0.27 cm` translucent glass wall margin on both sides).
- **Suggested KPI Liquid Palettes (Body Bottom → Top | Meniscus Oval Cap | Glow):**
  - Tube 1 (`Q1`): `#0284C7` → `#38BDF8` | Cap `#7DD3FC` | Glow `#0EA5E9` (`14 pt, 60% transp.`)
  - Tube 2 (`Q2`): `#059669` → `#34D399` | Cap `#6EE7B7` | Glow `#10B981` (`14 pt, 60% transp.`)
  - Tube 3 (`Q3`): `#D97706` → `#FBBF24` | Cap `#FDE68A` | Glow `#F59E0B` (`14 pt, 60% transp.`)
  - Tube 4 (`Q4`): `#7C3AED` → `#A78BFA` | Cap `#DDD6FE` | Glow `#8B5CF6` (`14 pt, 60% transp.`)
- **Glass Shell Gradient (`Linear 0°` Horizontal):** `#FFFFFF` (`74%` transp.) → `#E2E8F0` (`92%`) → `#CBD5E1` (`94%`) → `#FFFFFF` (`68%`).
- **Top & Bottom Glass Rim Ovals:** `3.0 cm × 0.72 cm`, Fill `#FFFFFF` (`86%` transp.), Line `1.25 pt #FFFFFF` (`55%` transp.).

### Exact Z-Order Stack Per Tube (Back → Front)
```text
[Layer 7 — Front]   % Metric Callout Pill + Vertical Glass Specular Streak (0.25 cm, #FFFFFF 72%→95%)
[Layer 6 — Mid-Hi]  Front Glass Wall Overlay + Open Top Rim Oval
[Layer 5 — Mid]     Liquid Meniscus Top Oval (!!liq_cap_1..4) — separate object so oval never squashes!
[Layer 4 — Mid-Lo]  Measured Liquid Column (!!liq_col_1..4) — snapped to 0.80 cm = 10% guide blocks
[Layer 3 — Low]     Back Glass Wall + Bottom Base Rim Oval
[Layer 2 — Ground]  Colored Floor Reflection Pool (Soft Edges: 22 pt, Transp: 58%)
[Layer 1 — Back]    Dark Canvas (#0B1220) + Horizontal Baseline Rule (1 pt #334155)
```

### Step-by-Step Build & Morph Reveal
1. **Create Off-Canvas `10%` Guide Ladder:** Stack `10` white outlined rectangles (`0.80 cm` height each = `8.0 cm` total) off the left edge of the slide so Smart Guides snap exact percentages without appearing in Slide Show.
2. **Build Slide 2 (Filled Target State) First:** Snap each `!!liq_col_n` column to its exact `%` height (e.g., `Q1 = 45% (3.6 cm)`, `Q2 = 62% (4.96 cm)`, `Q3 = 88% (7.04 cm)`, `Q4 = 75% (6.0 cm)`). Position each `!!liq_cap_n` meniscus oval flush over the top edge of its column. Place category labels beneath bases and bold `%` pills floating `0.6 cm` above each meniscus cap.
3. **Duplicate Backward to Slide 1 (Zero / Empty State):**
   - Compress every `!!liq_col_n` down to `0.2 cm` height flush on the tube inner base.
   - Move each `!!liq_cap_n` directly onto that `0.2 cm` lip.
   - Dim floor reflection pools (`Transp: 95%`) and hide `%` pill text (match to `#0B1220` or `0%` opacity).
4. **Apply `Transitions > Morph`** (`option="byObject"`, `Duration: 1.25 s`) to Slide 2. *(Optional multi-period story: add Slide 3 comparing Next Year targets by snapping columns directly to new heights!)*

- **Expected Live Motion Outcome:**
  - *What moves up:* All 4 glowing liquid columns rise smoothly in unison from zero to their exact calibrated heights while the glossy meniscus ovals glide upward without distortion and `%` readouts float cleanly into view.
  - *What glows/stays locked:* Glass walls, rim ovals, and specular highlight streaks remain locked in place while ambient floor glow pools brighten proportionally beneath each base.
  - *What returns:* Navigating back to Slide 1 smoothly drains every cylinder down to empty simultaneously.

---

## 7. Animated Horizontal Milestone Timeline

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

---

## 8. Bonus Infographics: Waffle Chart, 3D Stepped Ladder, Radial Spokes & Hanging Ribbons

### A. 100-Icon Waffle Chart (Pictogram — 2-Click Alignment!)
1. Insert 1 icon (`Insert > Icons`), duplicate horizontally to **`10`** → `Graphics Format > Align > Distribute Horizontally`.
2. **Group the row (`Ctrl+G`)**, duplicate vertically **9 times** → `Align > Distribute Vertically` → group all 100 (`Ctrl+G`).
3. Color target % icons (e.g., **`35`**) in brand **Accent** and remaining `65` in neutral white/gray (never a competing bright hue!). Copy timing via **`Animation Painter`**.

### B. 3D Stepped Ladder Infographic (`Oblique: Top Left`)
1. `Insert > Shapes > Rectangle` (`No Outline`, Width **`8"`**, Height **`1.25"`**).
2. `Ctrl+D` upward 4 times decreasing width by **`1"`** per step (`7"`, `6"`, `5"`, `4"`).
3. **CRITICAL:** Group **all 5 steps (`Ctrl+G`) BEFORE** applying **`Format Shape > Effects > 3-D Rotation > Oblique: Top Left`** so perspective angles stay unified!

### C. Fragmented Circle-Cutout Hub + Morph Zoom-Out
1. Align 2 concentric circles + rectangle (`Align Center`, `Align Middle`) → **`Merge Shapes > Fragment`**, delete outer scrap, apply gradient fill to ring + white center circle with shadow.
2. Carve rounded-rect arm end-caps with circles via `Fragment`, group (`Ctrl+G`), `Send to Back`.
3. Duplicate slide → enlarge center circle on Slide 1 → apply **`Transitions > Morph`** on Slide 2 for a hub zoom-out reveal.

### D. Hollow Circle + `Union` Radial Spokes (`155°` Spin + `Object Color`)
1. `Circle: Hollow` (`Ctrl+Shift`, thin rim via yellow handle) + thin rotated spoke rectangles (`Ctrl+D` + `Shift`-rotate) → select spokes (**deselect Hollow Circle**) → `Merge Shapes > Union`.
2. Hub: **`Animations > Spin`** (`On Click`, **`1.25 s`**, **`155° Clockwise`**).
3. Nodes 1–5: **`Add Animation > Emphasis > Object Color`** (`Start: With Previous`, **`0.25 s`**, staggered sequentially).

### E. 4-Step Gradient Square Badges & 3D Hanging Ribbon Infographics
- **4-Step Card:** Uniform gradient-filled squares with drop shadow + distinct colored oval step badges (`01–04`); never use 4 clashing card backgrounds.
- **3D Hanging Ribbons:** Gradient slide BG + `No Outline` rectangles rotated via **`3-D Rotation`** preset + shadow, emerging sequentially from a hanging rod.
- **2-Row Auto-Updating Doughnut Sheet:** Row 1 = `Visible` (e.g., `75`), Row 2 = `=100-B2` (invisible track), cover inactive arc with `9 cm × 9 cm` `Partial Circle` if desired.
- **Chart Restraint (*storytelling with data*):** Avoid Pie charts & raw multi-row data tables in live briefings; avoid clicking `By Element` across 20 bars. Use Top-Rounded-Corner Bars behind a `No Outline` baseline mask + **`50%` transp., `47 pt` blur, `70°` angle, `4 pt` dist.** card shadow.

> For **live-linked Excel charts**, **Bar Gantt**, **Milestone Line Charts**, **Full HD Speedometer + Scrolling Digit Strips**, and **`python-pptx` 140-slide batch chart automation**, see [`ppt-excel-linked-charts-and-batch-decks`](../../ppt-excel-linked-charts-and-batch-decks/SKILL.md).

---

<!-- ARCHIVED_FULL_SKILL_DETAILS_V7 -->
## Quick Reference Appendix (Archived Verbatim from `SKILL.md`)

# PowerPoint Data Charts & Animated Infographics

Replace cluttered bullet lists and overwhelming static graphs with **story-focused native highlighted charts**, **measured Morph bars**, **exact-angle spinning KPI donuts**, and **custom ungrouped infographics**.

---

## When to Use This Skill
- Building native PowerPoint charts via the built-in Chart Data Editor so quarterly numbers refresh cleanly.
- Isolating top performers with a **gray baseline + accent helper series** animated `By Series`.
- Animating bars cleanly **from zero baseline** using either a **measured 10% Morph grid** or a **masked Fly-In**.
- Building **270° / percentage-exact spinning Donut KPIs** (`360 × %`).
- Converting **SmartArt cycles** or **Pie/Donut charts** into custom **3D staircase** or **rotating wheel infographics**.
- Creating animated horizontal **milestone timelines** and **3D folded ribbon** callouts.

---

## Reference Guide
- [Charts, 270° Donut Counters, Ratio Gauges, Glass Tubes & Infographic Recipes](./charts-donuts-and-infographics.md) — Step-by-step embedded chart datasheet highlighting, 3 chart animation methods, exact `360 × %` donut math, Ratio Counter segmented arc + hidden mirror counterweight needle pivot trick, 3D Glass Tube liquid fill chart, `0.85 cm` 10% Morph bar grid, masked Fly-In bars, 3D folded ribbons, SmartArt cycle ungrouping, 3D staircase pie charts, and timeline timing tables.
- [Editable Vector Diagram Geometry Reference](../../../docs/guides/GAMMA_STYLE_DIAGRAMS.md) — Reference for custom editable vector diagrams and Arabic RTL mirroring only (**Zero-Template Rule (`v9.0`):** never copy uniform rounded card grids or repeated Bento card templates; compose bespoke A5/A2 native `<c:chart>` and custom infographics on a blank 16:9 canvas via `ooxml_primitives.py`).

---

## Quick Chart & Infographic Selector
| Need | Best Recipe | Key Math / Setting | Expected Visual Result |
| :--- | :--- | :--- | :--- |
| Live updating top-3 chart | Helper Series + `By Series` | Configure via **PowerPoint's built-in Chart Data Editor** | Gray context appears first; top bars pop next |
| Animated KPI % ring | Exact-Angle Donut Spin | **`Angle = 360 × Percentage`** (e.g., `75% = 270°`) | Smooth ring sweep landing cleanly on target % |
| Speedometer / Ratio gauge | Segmented Arc + Mirror Counterweight Needle | **`Needle Angle = 180° × Ratio`** (`Group` invisible twin!) | Needle sweeps cleanly around fixed center pin |
| Visual capacity comparison | 3D Glass Tube Liquid Fill Chart | Usable tube height ÷ `10` = `10%` snap block | Glowing columns rise inside fixed glass walls |
| Zero-baseline bar race | Measured Morph Grid / Masked Fly-In | `8.5 cm ÷ 10 = 0.85 cm` per `10%` block | Bars rise sharply out of baseline, never screen bottom |
| Reveal complex chart slowly | Native / Mask / Multi-Slide | `Appear` or `Fade` → **`By Series / Category`** | Audience follows your voice, never overwhelmed |
| 4–8 step process / cycle | SmartArt → Shapes → `Subtract` | `Ctrl+Shift+G` ungroup + `Morph 1.0 s` | Custom ring segments spotlight & scale per slide |
| 3D visual process diagram | Staircase Pie Infographic | Paste Special EMF → Ungroup ×2 → `Isometric Top Up` | Layered extruded 3D slices with shadows & icons |
| Horizontal roadmap | Animated Line Timeline | Line `Wipe` `0.50 s`, Circle `Zoom`, Text `Float In` | Milestones cascade sequentially left to right |

---

## Core Chart Restraint Rules
1. **Axes Before Data:** In live talks, let the X/Y axes and grid structure appear first (`With Previous`) so audiences orient before numbers land (`On Click`).
2. **Gray + 1 Accent:** Keep context neutral gray and restrict bold accent color solely to the top insight series.
3. **Never Flashy on Business Charts:** Stick strictly to **`Appear`**, subtle **`Fade`**, or **`Wipe`** on executive data charts—never `Bounce` or `Swivel`.

---

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** keep native charts editable using **PowerPoint's built-in Chart Data Editor** so `By Series` animations and data refreshes keep working.
- **ALWAYS** use the exact spin formula **`360 × %`** (e.g., `0.75 × 360 = 270°`) for animated Donut KPIs.
- **ALWAYS** place a background-matching **baseline masking rectangle** (`No Outline`) when using `Fly In (From Bottom)` on bars.
- **ALWAYS** group each icon with its infographic slice (`Ctrl+G`) *before* rotating or Morphing.
- **ALWAYS** remove chart outlines after ungrouping a `Paste Special` chart into 3D shapes.

### NEVER DO
- **NEVER** flatten native charts into **static pictures** if you need `By Series` / `By Category` animations or editable chart datasheets.
- **NEVER** animate every individual bar one click at a time on a 20-bar chart—animate **`By Series`** or group into context vs. highlight.
- **NEVER** leave a visible `Shape Outline` on a baseline-masking rectangle.
- **NEVER** click a new effect in the main Animations gallery when layering effects—always use **`Add Animation`**.

---

## Protocol & Verification Gate

Follow [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) for multilingual execution, 2-round intake (Fast-Track skip + Pre-Build Brief), and Anti-AI-Slop rules.

- **Intake focus:** Confirm (1) metric/story & real figures (`[SAMPLE]` if mock), (2) visual (Gray+1-Accent chart, `360 × %` donut, `180° × ratio` gauge, Glass Tube, SmartArt cycle, 3D staircase pie, timeline), (3) canvas/gray/1-accent HEX (`#CBD5E1`/`#64748B`), (4) locale/RTL/units, (5) trigger (`On Click`/`With Previous`), `By Series`/`By Category`, Morph `0.8–1.2 s`, `Smooth End`, zero `Bounce`, (6) editable chart/shapes/`python-pptx`/PDF.
- **RTL charts & labels:** Reverse horizontal timelines/cycles/bar order (`Values in reverse order`) right→left, set `rtl="1"`/`algn="r"`, isolate LTR tickers (`YoY +14.2%`, `Q4`), add padding for expanding/diacritic scripts, never use `byChar` on cursive labels.
- **Verify:** Exact math (`360 × %` donut, `180° × ratio` needle, `height ÷ 10` blocks), zero outline on baseline masks, grouped icon+slice (`Ctrl+G`), native editable Chart Data Editor (not dead bitmaps), restraint (`Appear`/`Fade`/`Wipe`, axes first), contrast/locale. Handoff via [`powerpoint-studio-orchestrator`](../../powerpoint-studio-orchestrator/SKILL.md).
