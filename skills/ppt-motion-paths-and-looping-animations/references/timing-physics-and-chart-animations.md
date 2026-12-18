# Timing Physics, Looping Hacks, Timelines & Chart Animations

Full operational cookbook for **Motion Paths**, **Waterfall Delays**, **270° Donut Counters**, **Audio Bookmark Seamless Loops**, **Masked Typography**, and **Granular Chart Animations**.

---

## 1. Bouncy Motion Paths (`Smooth Start`, `Smooth End`, `Bounce End`)

- **EN:** `Animation Pane > Double-click Effect > Effect Tab`
- **AR:** `جزء الحركة > نقر مزدوج على التأثير > تبويب التأثير`

### Step-by-Step Build
1. Group each card/icon pair (`Ctrl + G`) in its **final resting position**.
2. Go to **`Animations > Add Animation > Motion Paths > Lines`**.
3. Hover over the **red endpoint dot** until the cursor shows a **double-headed arrow** (never drag the whole path line!) and drag it to the starting origin.
4. Click **`Effect Options > Reverse Path Direction`** (`عكس اتجاه المسار`) so objects travel *from* origin *to* resting position.
5. Open **`Effect Options...`** dialog:
   - **Snappy Executive Bounce:** `Duration: 1.20 s`, `Smooth Start: 0.00 s`, `Smooth End: 0.00 s`, **`Bounce End: 0.35 s`**.
   - **Dramatic Multi-Bubble Showcase:** `Duration: 8.00 s`, **`Bounce End: 7.33 s`**.
6. **Hide-Before-Bounce Trick:** Add `Appear` to all groups, drag them to the **very top** of Animation Pane, and set `Start: With Previous`.
7. Add grounded shadow: `Transparency: 50%`, `Blur: 22 pt`, `Distance: 20 pt`.

---

## 2. Waterfall Delay Timing Formulas

| Pattern | Formula (`i = 0, 1, 2…`) | 4-Item Example | Feel / Audience Impact |
| --- | --- | --- | --- |
| **Rapid Executive** | `i × 0.08 s` (`Dur 0.45 s`) | `0.00, 0.08, 0.16, 0.24 s` | Crisp McKinsey / Keynote tempo |
| **Smooth Cascade** | `i × 0.12 s` (`Dur 0.65 s`) | `0.00, 0.12, 0.24, 0.36 s` | Fluid with `Smooth End: 0.45 s` |
| **Standard Card Row** | `i × 0.20 s` (`Dur 0.90 s`) | `0.00, 0.20, 0.40, 0.60 s` | Clear sequential reading |
| **Floating Wave** | Non-linear asymmetric | `0.00, 0.20, 0.40, 0.80 s` | Organic levitation |
| **Quiz Option Cadence** | `1.00 + (i × 0.50 s)` | `1.00, 1.50, 2.00, 2.50 s` | Question `Wipe 0.50 s` first |

> **Executive Pace Limit:** Keep entrance/transition durations under **`1.50 s`** (except continuous background `Turntable` or idle float loops).

---

## 3. Seamless Multi-Step Looping — Audio Bookmark Hack

Standard `Repeat: Until End of Slide` works **strictly for one standalone animation**. Multiple sequential items immediately drift out of sync.

### Exact Steps
1. Insert a **silent audio file** (`.wav` / `.mp3`): **`Insert > Audio > Audio on My PC`**.
   - **Rest-Pause Math:** `Audio Duration = Total Animation Sequence + Desired Rest Pause`
   - *Example:* `5.0 s` animation + `2.0 s` calm pause = **`7.0 s` silent audio file**.
2. Select audio icon -> **`Playback`** (`تشغيل`):
   - Check **`Loop until Stopped`** (`تكرار حتى الإيقاف`).
   - Check **`Hide During Show`** (`إخفاء أثناء العرض`).
   - Set **`Start: Automatically`** (`تلقائياً`).
3. Move scrubber to `00:00.00` and click **`Add Bookmark`** (`إضافة إشارة مرجعية`) -> **`Bookmark 1`**.
4. Select **all animations** in your sequence inside Animation Pane -> **`Animations > Trigger > On Bookmark > Bookmark 1`** (`مشغل > عند الإشارة المرجعية`).
5. **Result:** Every loop re-triggers the complete synchronized multi-step sequence forever with zero drift.

---

## 4. 270° Animated Donut KPI Counter

$$\text{Spin Angle} = 360^\circ \times \text{Target Percentage}$$

| KPI % | Exact Spin Angle |
| --- | --- |
| `25%` | `90°` |
| `50%` | `180°` |
| `75%` | **`270°`** |
| `85%` | `306°` |
| `92%` | `331.2°` |

1. Draw a `Partial Circle` (`9 cm × 9 cm`, `No Outline`) over a muted track ring (or `Insert > Chart > Doughnut`).
2. Apply **`Animations > Emphasis > Spin`** (`توكيد > برم`).
3. Open `Effect Options`, enter exact angle (e.g., `270°` CW), `Duration: 1.00 s`, `Smooth End: 0.75 s`.
4. Fade center KPI label (`0.50 s`, `Delay: 0.40 s`).

---

## 5. Masked Text Entrance & Animated Timelines

### Masked Line-Split Text Reveal
1. Place bold headline text next to a crisp vertical line (`Weight: 4.5 pt`).
2. Cover the off-stage travel zone with a **background-matched masking rectangle** (`No Outline` — never leave a border!).
3. Animate: Line **`Entrance > Split (Horizontal Out)`** -> Text **`Fly In (From Left, 1.00 s, Smooth End = Max)`** -> Line **`Add Animation > Exit > Split (Horizontal In, After Previous)`**.

### Animated Horizontal Line Timeline
1. Draw horizontal connector line (`Shift`-drag, `1.5 pt` weight), milestone circles (`Ctrl + D` to duplicate), vertical stems, and text groups (`Ctrl + G`).
2. Sequence per node in Animation Pane:
   - Horizontal line: `Wipe (From Left)`, `On Click`, `0.50 s`
   - Milestone circle: `Zoom`, `With Previous`, `0.50 s`, `Delay: 0.25 s`
   - Vertical stem: `Wipe (From Top)`, `After Previous`
   - Text callout: `Float In (Down)`, `With Previous`, `0.50 s`
3. Apply **`Transitions > Push (From Right)`** across consecutive timeline slides for continuous horizontal scrolling.

---

## 6. Granular Chart Animations (3 Executive Methods)

### Method A: Native Granular Sequence
1. Select chart -> **`Animations > Wipe (From Bottom)`** or **`Appear`**.
2. Click **`Effect Options > Sequence`**:
   - **`By Series`** (`حسب السلسلة`): Product 1 across all quarters, then Product 2.
   - **`By Category`** (`حسب الفئة`): Q1, then Q2, then Q3, then Q4.
   - **`By Element in Series / Category`**: Individual bar-by-bar (use sparingly).
3. Expand chart in **Animation Pane**: set **background/axes = `With Previous`**, each **series = `On Click`**.

### Method B: Excel Helper "Top-3 Highlight" Series
1. Style base Excel series in neutral **Gray**.
2. Add helper series: `=IF(val>=LARGE(range,3), val, NA())` in brand **Accent** color, `Series Overlap = 100%`.
3. Copy -> Paste into PowerPoint using **`Keep Source Formatting & Link Data`**.
4. Animate **`By Series`**: neutral baseline loads first, Top-3 bars highlight on presenter click!

### Method C: Measured Morph Bar Chart
1. Build a temporary reference stack of `10` guide rectangles (`0.85 cm` height each = `8.5 cm` total = `100%`).
2. Slide A: bars at `0%` behind a background-colored baseline mask (`No Outline`), labels matched to background.
3. Slide B: Shift-drag bars to exact snapped heights (`90%`, `55%`, `40%`), restore label colors, apply **`Morph (1.25 s)`**.
