# Timing Physics, Looping Hacks, Timelines & Chart Animations

Full operational cookbook for **Motion Paths**, **Waterfall Delays**, **270° Donut Counters**, **Audio Bookmark Seamless Loops**, **Masked Typography**, and **Granular Chart Animations**.

---

## 1. Bouncy Motion Paths (`Smooth Start`, `Smooth End`, `Bounce End`)

- **Path:** `Animation Pane > Double-click Effect > Effect Tab`

### Step-by-Step Build
1. Group each card/icon pair (`Ctrl + G`) in its **final resting position**.
2. Go to **`Animations > Add Animation > Motion Paths > Lines`**.
3. Hover over the **red endpoint dot** until the cursor shows a **double-headed arrow** (never drag the whole path line!) and drag it to the starting origin.
4. Click **`Effect Options > Reverse Path Direction`** so objects travel *from* origin *to* resting position.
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
2. Select audio icon -> **`Playback`**:
   - Check **`Loop until Stopped`**.
   - Check **`Hide During Show`**.
   - Set **`Start: Automatically`**.
3. Move scrubber to `00:00.00` and click **`Add Bookmark`** -> **`Bookmark 1`**.
4. Select **all animations** in your sequence inside Animation Pane -> **`Animations > Trigger > On Bookmark > Bookmark 1`**.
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
2. Apply **`Animations > Emphasis > Spin`**.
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

## 6. 3D Perspective Orbiting Circular Agenda (Parametric Ring Math)

Arranges 4–6 agenda items along a foreshortened 3D oval orbit around a central hero icon/badge—rotating smoothly between slides with foreground enlargement and rear depth dimming.

### Parametric Ellipse Coordinates Formula
For a 16:9 canvas centered at `(cx = 16.9 cm, cy = 10.2 cm)` with horizontal semi-axis **`a = 9.0 cm`** and foreshortened vertical semi-axis **`b = 2.75 cm`** (`~3.3:1` perspective tilt ratio):

$$x(\theta) = c_x + a \cos(\theta), \qquad y(\theta) = c_y + b \sin(\theta)$$

*(Where `θ = 90°` is **Front-Center Closest**, `θ = 270°` is **Back-Center Farthest**, `θ = 0°` is **Right**, and `θ = 180°` is **Left**.)*

| Orbit Position (6-Node Example) | Angle `θ` | `x` (cm) | `y` (cm) | Scale | Opacity / Color | Z-Order Layer |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Node 1 — Active Front** | **`90°`** | `16.9` | `12.95` | **`115%`** | `100%` (`#38BDF8` accent, Glow `16 pt`) | **Front** (in front of hero!) |
| **Node 2 — Front-Right** | `30°` | `24.69` | `11.58` | `90%` | `85%` (`#1E293B`) | Mid-Front |
| **Node 3 — Back-Right** | `330°` | `24.69` | `8.83` | `72%` | `55%` (dimmed `#334155`) | **Back** (behind hero!) |
| **Node 4 — Rear Center** | **`270°`** | `16.9` | `7.45` | **`62%`** | `40%` (subtle `#475569`) | **Back** (behind hero!) |
| **Node 5 — Back-Left** | `210°` | `9.11` | `8.83` | `72%` | `55%` (dimmed `#334155`) | **Back** (behind hero!) |
| **Node 6 — Front-Left** | `150°` | `9.11` | `11.58` | `90%` | `85%` (`#1E293B`) | Mid-Front |

### Exact Z-Order Stack (Back → Front)
```text
[Layer 5 — Front]   Front Orbit Half-Arc (!!orbit_front) + Front Nodes (θ between 0° and 180°)
[Layer 4 — Mid-Hi]  Central Hero Object / Glowing Sphere / 3D Badge (!!orbit_center)
[Layer 3 — Mid]     Back Orbit Half-Arc (!!orbit_back) + Back Nodes (θ between 180° and 360°)
[Layer 2 — Low]     Soft Ambient Pedestal Glow beneath !!orbit_center (#0284C7, Soft Edges 38 pt)
[Layer 1 — Back]    Deep Studio Canvas (#060B17 radial to #0F172A)
```

### Step-by-Step Build & Step-Orbit Morph
1. Draw a thin `Oval` (`18.0 cm × 5.5 cm`, `No Fill`, `1.5 pt` stroke `#38BDF8`, `45%` transp.). Duplicate or slice it cleanly across the horizontal centerline (`y = 10.2 cm`) with **`Shape Format > Merge Shapes > Fragment`** into **`!!orbit_back`** and **`!!orbit_front`**.
2. Place `!!orbit_center` cleanly between those two arcs in **`Selection Pane`** (`Alt + F10`).
3. Create 6 identical circular/pill node groups (`Ctrl + G` icon + badge title) and name them **`!!node_1`**..**`!!node_6`**. Position each at its exact `(x, y)` coordinate and depth scale above; set crisp shadow (`Angle: 90°, Dist: 8 pt, Blur: 16 pt, Transp: 60%`) only on front-row nodes.
4. **Duplicate Slide (`Ctrl + D`) per Agenda Topic:**
   - Shift every node **one slot clockwise** (Node 2 moves to `90°` Front-Center `115%` scale + `Bring to Front`; Node 1 shrinks to `90%` Front-Left; Node 4 pushes behind center).
   - Swap the active topic headline banner cleanly from off-canvas right.
   - *(Tip: Because PowerPoint interpolates straight-line motion between Morph slides, keep step increments at `60°` for 6 nodes or `72°` for 5 nodes so every node hugs the oval rim closely!)*
5. Apply **`Transitions > Morph`** (`option="byObject"`, `Duration: 0.90 s`) across all agenda slides.

- **Expected Live Motion Outcome:**
  - *What rotates/moves out:* The previously highlighted front badge recedes gracefully leftward into smaller scale and dimmed opacity behind the core while the next badge swings forward and blooms to `115%` with bright cyan glow.
  - *What stays locked:* The split elliptical orbit track and central glowing emblem stay fixed while depth occlusion flips seamlessly from back to front.
  - *What returns:* Stepping backward reverses every node counter-clockwise along the exact same elliptical slots.

---

## 7. Rolling Wheel Journey Mechanic (Continuous Spin + Moving Road + Passing Signs)

Creates an endlessly smooth side-scrolling journey scene—zero wheel skidding, zero awkward motion easing pauses!

### Palette & Geometry Specs
- **Sky Canvas:** `#E0F2FE` → `#F8FAFC` linear top-to-bottom gradient (or dusk `#0F172A` → `#1E3A8A`).
- **Distant Skyline / Hills (`0.3×` parallax):** `#CBD5E1` (or `#1E293B`), `No Outline`.
- **Asphalt Road Strip:** Full-width `Rectangle` (`33.867 cm × 3.2 cm`), `#1E293B`, `No Outline`, anchored at bottom edge (`Y = 15.85 cm`).
- **Scrolling Dashed Lane Line:** Straight horizontal `Line` (`Width: 68 cm` = `2×` slide width!), `Weight: 5 pt`, **`Dash Type: Long Dash`**, Color `#FACC15` (amber) or `#F8FAFC`, centered vertically inside asphalt.
- **Wheel Rig (`1:1` Perfect Circle!):** Outer Tire `Oval` (`3.2 cm × 3.2 cm`, `#0F172A`), Inner Rim (`2.0 cm × 2.0 cm`, `#94A3B8`), plus **4 crisp spokes** (crossed rectangles/lines) — **must** group all spokes + tire together (`Ctrl + G`) and name **`!!wheel_front`** / **`!!wheel_rear`**.

### No-Skid Speed Sync Formula
To ensure the rolling tire matches the road speed realistically without sliding on ice:
$$v_{\text{road}} = \frac{\pi \cdot D_{\text{wheel}}}{T_{\text{spin}}}$$
- **Example:** Tire diameter `D = 3.2 cm` → circumference `π × D ≈ 10.05 cm`.
- If **`Spin` Duration `T = 1.00 s`** (`360°` clockwise), the road dashes and foreground road signs **must** travel **`10.05 cm/s`** (e.g., **`30.15 cm`** across a `3.00 s` linear travel cycle!).

### Exact Z-Order Stack (Back → Front)
```text
[Layer 6 — Front]   Foreground Milestone Road Signs (1.0× linear speed, right→left)
[Layer 5 — Mid-Hi]  Vehicle Chassis Group (subtle 0.10 cm vertical bump loop, No Spin!)
[Layer 4 — Mid]     Rolling Wheels (!!wheel_rear, !!wheel_front — continuous 360° Spin!)
[Layer 3 — Mid-Lo]  Moving Dashed Lane Strip (1.0× linear right→left) + Asphalt Base
[Layer 2 — Low]     Mid-Ground Trees / Lamp Posts (0.65× linear right→left)
[Layer 1 — Back]    Distant Skyline / Hills (0.30× linear right→left) + Sky Gradient
```

### Step-by-Step Build (Seamless Constant-Speed Rig)
1. **Lock Wheels (`Spin` Continuous):**
   - Select **`!!wheel_front`** and **`!!wheel_rear`** → **`Animations > Emphasis > Spin`**.
   - `Effect Options`: **`360° Clockwise`**, **`Smooth Start: 0.00 s`**, **`Smooth End: 0.00 s`** *(critical—easing causes stutter!)*.
   - `Timing`: `Start: With Previous`, `Duration: 1.00 s`, **`Repeat: Until End of Slide`**.
2. **Animate Chassis Suspension Bounce (Separate Object!):**
   - Group body separately from wheels (`!!car_body`). Apply **`Animations > Motion Paths > Lines (Up, 0.12 cm)`**, `Duration: 0.45 s`, `Smooth Start/End: 0.20 s`, **`Auto-reverse: Checked`**, `Repeat: Until End of Slide`.
3. **Animate Moving Dashed Road (`Linear Motion Path`):**
   - Align the `68 cm` dashed line flush along the left edge (`X = 0 cm`, extending off-canvas right to `X = 68 cm`).
   - Apply **`Animations > Motion Paths > Lines (Left)`**. Drag its **red endpoint dot** precisely **`30.15 cm` left** (or exactly one full repeating dash-period multiple so loop snap is invisible!).
   - **`Effect Options`**: **`Smooth Start: 0.00 s`**, **`Smooth End: 0.00 s`** *(100% linear!)*.
   - **`Timing`**: `Start: With Previous`, `Duration: 3.00 s`, **`Repeat: Until End of Slide`**.
4. **Animate Passing Road Signs & Parallax Hills:**
   - Place Milestone Sign 1 off-canvas **right** (`X = 35 cm`) with its vertical post anchored to the asphalt top edge.
   - Apply **`Motion Paths > Lines (Left)`**, drag red endpoint dot past off-canvas **left** (`X = -5 cm`, total travel `40 cm` → `Duration = 40 / 10.05 ≈ 3.98 s` to match road speed!). Set **`Smooth Start/End: 0.00 s`**, `Start: With Previous`, **`Repeat: Until End of Slide`**.
   - Apply slower linear paths to mid-ground trees (`~6.0 s`) and distant hills (`~13.0 s`) for authentic parallax speed separation.
   - *(Multi-Stop Story Variant: instead of infinite looping, put each milestone sign in the frame center across consecutive slides using **`Transitions > Morph` (`1.20 s`)** and spin the wheels **`+360°`** per slide!)*

- **Expected Live Motion Outcome:**
  - *What rotates:* Both spoked wheels turn continuously at constant velocity without lurching while the vehicle chassis absorbs subtle micro-suspension bounce.
  - *What moves out/across:* Yellow asphalt dashes and foreground milestone road signs sweep past from right to left at exact matching tire speed, while trees and distant hills lag behind in layered parallax.
  - *What returns:* On multi-slide Morph stops, stepping backward rewinds road signs rightward and spins wheels counter-clockwise back to the prior milestone.

---

## 8. Granular Chart Animations (3 Executive Methods)

### Method A: Native Granular Sequence
1. Select chart -> **`Animations > Wipe (From Bottom)`** or **`Appear`**.
2. Click **`Effect Options > Sequence`**:
   - **`By Series`**: Product 1 across all quarters, then Product 2.
   - **`By Category`**: Q1, then Q2, then Q3, then Q4.
   - **`By Element in Series / Category`**: Individual bar-by-bar (use sparingly).
3. Expand chart in **Animation Pane**: set **background/axes = `With Previous`**, each **series = `On Click`**.

### Method B: Helper "Top-3 Highlight" Series
1. Style base chart series in neutral **Gray** inside PowerPoint's built-in Chart Data Editor.
2. Add helper series: `=IF(val>=LARGE(range,3), val, NA())` in brand **Accent** color, `Series Overlap = 100%`.
3. Copy -> Paste into PowerPoint using **`Keep Source Formatting & Link Data`**.
4. Animate **`By Series`**: neutral baseline loads first, Top-3 bars highlight on presenter click!

### Method C: Measured Morph Bar Chart
1. Build a temporary reference stack of `10` guide rectangles (`0.85 cm` height each = `8.5 cm` total = `100%`).
2. Slide A: bars at `0%` behind a background-colored baseline mask (`No Outline`), labels matched to background.
3. Slide B: Shift-drag bars to exact snapped heights (`90%`, `55%`, `40%`), restore label colors, apply **`Morph (1.25 s)`**.

---

## 9. Extra Micro-Loops, Kinetic Recipes & Timing Presets

- **Rapid `0.10 s` Mechanical Vibration Loop:** Emphasis wobble/shake, **`Duration: 0.10 s`**, `Start: With Previous`, `Repeat: Until End of Slide` *(turns slow wobble into crisp process-diagram buzz — never leave default `2.0 s`!)*.
- **Seamless Edge-to-Edge Motion Path Loop:** `Motion Paths > Line (Right)`, **`Duration: 5.0 s`**, **`Smooth Start: 0.0 s`**, **`Smooth End: 0.0 s`**, red endpoint dragged off-slide right, `Repeat: Until End of Slide` over full-screen BG.
- **Gentle Sticker Sway:** `Spin`, **`0.50 s`**, **`45°`**, **`Auto-reverse: ON`**, `Smooth Start/End: 0.25 s`.
- **Floating Image Dual-Loop:** `Fade` (`With Previous`, `0.5 s`) + **`Motion Paths > Shapes > Circle`** (`With Previous`, `6.0 s`) + **`Spin`** (`With Previous`, `3.0 s`, **`5°` CW**, `Smooth Start/End: 1.0 s`, `Auto-reverse: ON`, `Repeat: Until End of Slide`).
- **Tactile `90%` Button Press Feedback:** `Grow/Shrink` **`90%`**, `Smooth Start/End: 0.10 s`, **`Auto-reverse: ON`** — mimics a physical UI key click on open/close!
- **Ken Burns Slow Photo Zoom (`110%`):** `Grow/Shrink` **`110%`**, **`Smooth End`**, `Start: With Previous` (subtle, never jarring `150%`!).
- **Uniform `1.25 s` Stacked Line Reveals:** Align cards off-canvas → `Motion Paths > Lines (Right)`, **`Duration: 1.25 s`** across elements 1–4 for clean rhythmic slide-ins.
- **Spoked Vector Bicycle Wheel:** `Hollow Circle` (thin rim via yellow handle) + duplicate inner hub + thin white spoke rectangles (`Ctrl+D` + **`Shift`-rotate** evenly) → `Appear` (`With Previous`) + `Motion Path: Line (Right, 0.75 s, After Previous)`.
- **Off-Screen Story Character Rule:** **NEVER** apply **`Appear`** to characters parked outside slide boundaries — use **`Motion Paths`** or **`Fly In`**!
- **Mobile/Desktop Pill Toggle Timing:** Circle `Line (Right, 1.0 s)` + Pill `Wipe (From Left, 1.0 s, With Previous)` + Text `Wipe (From Left, 1.0 s, Delay: 0.50 s)`.
- **Scrolling 15-Column Grid Backdrop:** Slide-height rectangle aligned left → duplicate **14 times (`15` columns total)** → animate continuous horizontal scroll.
- **Soft-Landing `Fly In`:** `From Top`, `With Previous`, **`2.00 s`**, **`Smooth End: Maximum`**.

---

<!-- ARCHIVED_FULL_SKILL_DETAILS_V7 -->
## Quick Reference Appendix (Archived Verbatim from `SKILL.md`)

# Motion Paths, Easing Physics, Looping Hacks & Chart Animations

Replace robotic slide animations with organic physics, synchronized infinite loops, mathematically exact KPI rings, and executive-ready progressive chart narration.

Read [timing-physics-and-chart-animations.md](./timing-physics-and-chart-animations.md) for full easing formulas, the silent Audio Bookmark loop build, 3D Perspective Orbiting Circular Agenda ring math, Rolling Wheel + moving dashed road + passing road-signs journey rig, masked text entrances, animated timelines, and helper-series chart recipes.

---

## Quick Physics & Timing Table

| Pattern | Core Mechanism | Key Settings |
| --- | --- | --- |
| **Rapid Executive Reveal** | Waterfall `With Previous` | `Duration: 0.45 s`, `Delay = i × 0.08 s` |
| **Smooth Cascade Cards** | Waterfall `With Previous` | `Duration: 0.65 s`, `Delay = i × 0.12 s`, `Smooth End: 0.45 s` |
| **Snappy Bouncy Entrance** | `Motion Paths > Lines` (Reversed) | `Duration: 1.00–1.50 s`, `Bounce End: 0.25–0.40 s`, `Appear` on top |
| **Dramatic Bubble Bounce** | `Motion Paths > Lines` (Reversed) | `Duration: 8.00 s`, `Bounce End: 7.33 s` |
| **Floating Neumorphic Loop** | `Motion Paths > Lines (Down)` | `2.00 s`, `Smooth Start/End: 1.00 s`, **`Auto-reverse: ON`**, `Repeat` |
| **270° Donut KPI Ring** | `Emphasis > Spin` | Angle = `360 × %` (`75% = 270°`), `1.00 s`, `Smooth End: 0.75 s` |
| **Multi-Step Seamless Loop** | **Audio Bookmark Hack** | Silent audio = sequence + pause, `Loop until Stopped`, `Trigger > On Bookmark 1` |
| **3D Orbiting Agenda Ring** | Parametric ellipse + Z-split front/back | `x=cx+a·cos(θ)`, `y=cy+b·sin(θ)`, Front `115%` / Back `62%` |
| **Rolling Wheel Journey Rig** | Linear dashed road + synced wheel `Spin` | `v = π·D / T`, `Smooth Start/End = 0` on road & signs |
| **Progressive Chart Story** | `Wipe` / `Appear` + `Effect Options` | `By Series` or `By Category`; Axes `With Previous`, Series `On Click` |

---

## Official Easing Rule (`Animation Pane > Double-Click Effect > Effect Tab`)

- **`Smooth start`:** Ease-in (`0.10–0.25 s`).
- **`Smooth end`:** Ease-out (`0.25–0.50 s` — cleanest executive stop).
- **`Bounce end`:** Elastic landing (`0.20–0.40 s` for cards/games).
- **Constraint:** `Smooth start + Smooth end` (or `Smooth start + Bounce end`) **must not exceed total `Duration`**, and never combine `Smooth end` with `Bounce end` on the same effect.

---

## Official Microsoft Reference

- [3D animation effects in PowerPoint](https://support.microsoft.com/office/3d-animation-effects-in-powerpoint-744319d6-5cfa-4ebf-8461-8d070bdaff96)

---

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** click **`Animations > Add Animation`** when stacking effects.
- **ALWAYS** check **`Auto-reverse`** on single-object looping motion paths.
- **ALWAYS** use the **Audio Bookmark Hack** whenever looping 2+ sequential animations.
- **ALWAYS** drag **only the red endpoint dot** (wait for two-headed arrow!) when offsetting a reversed Motion Path origin.
- **ALWAYS** place an `Appear (With Previous)` animation at the top of Animation Pane to hide bouncy objects prior to launch.
- **ALWAYS** double-click **Animation Painter** to stamp consistent timing across multiple cards in one pass.

### NEVER DO
- **NEVER** apply `Repeat: Until End of Slide` to multiple sequential animations — they desynchronize immediately.
- **NEVER** drag the entire motion path line when shifting a start point — it shifts the final resting position.
- **NEVER** leave a thin `Shape Outline` on a masking rectangle hiding text or chart bars.
- **NEVER** paste native charts as static pictures if you need `By Series` animation or live datasheet updates.
- **NEVER** animate charts with `Bounce` or `Fly In` — stick strictly to `Appear`, `Fade`, or `Wipe`.

---

## Protocol & Verification Gate

Follow [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) for multilingual execution, 2-round intake (Fast-Track skip + Pre-Build Brief), and Anti-AI-Slop rules.

- **Intake focus:** Confirm (1) objective (waterfall, bouncy card, float loop, `360 × %` donut, Audio Bookmark loop, 3D ellipse, rolling-wheel rig, chart reveal), (2) canvas/neutral/1-accent HEX, (3) language/RTL & object count `i`, (4) path/duration/stagger (`0.08 s` rapid / `0.12 s` smooth) + easing (`Smooth End: 0.25–0.50 s` vs. `Bounce End: 0.25–0.40 s`), (5) `On Click`/`With Previous`/`Auto-reverse`/Audio Bookmark `Loop until Stopped`, (6) native chart vs. shapes, Desktop 365/print fallback.
- **RTL & typography:** Mirror horizontal Motion Paths, waterfall delays, road scroll, masked line splits, and `By Category` wipes right→left; pad masked text for Arabic/Indic diacritics & CJK height; never use `byChar` on cursive scripts.
- **Verify:** `Smooth start + Smooth/Bounce end <= Duration` (never combine `Smooth end` + `Bounce end`), stack via `Add Animation` with `Appear (With Previous)` pre-hide, move only the **red endpoint dot** when reversing paths, use Audio Bookmark Hack (not unsynced `Repeat`), set `Smooth Start/End = 0` on `v = π·D / T` road rigs, test `Shift+F5`. Handoff via [`powerpoint-studio-orchestrator`](../../powerpoint-studio-orchestrator/SKILL.md).


---

## Wave 3 Addendum — Verified Motion Loops & Kinetic Type Index (`v8.2`)

Cross-reference all **15 Motion Graphics, Loops & Kinetic Type Recipes** inside [`COMPOUND_SCENES_AND_MOTION_ATLAS.md`](../../../docs/guides/COMPOUND_SCENES_AND_MOTION_ATLAS.md) and `ppt-compound-scenes-and-choreography-bank` (Skill #29).

| Verified Video ID | Creator | Motion / Loop / Kinetic Technique |
| :--- | :--- | :--- |
| `[4jlAjHT06Eg]` | PowerPoint School | Motion Graphics & Kinetic Typography |
| `[0Rz4iRjk33I]` | Abhinav Rawal | Flat Minimalist Kinetic Typography Titles |
| `[-hmbycbiVNc]` | Dr. Saeed Faal | Overlapped Editorial Text Effect in PowerPoint |
| `[riZEeXvjknA]` | — | Best Ways to Create Seamless Looping Animations |
| `[aALLMMBXJaY]` | PowerPoint World | Whiteboard Hand-Writing Stroke Animation |
| `[i68a6M5FFBc]` | Wienot Films | Whiteboard Explainer Presentation Animation |
| `[HIvWVFZK5m8]` | PowerPoint World | Character Motion-Design Staging |
| `[t5Kb5f_Fldg]` | — | Rotating Wheel Effects in PowerPoint |
| `[4JQ_YHcn4m8]` | — | Animated Wheel Mechanics (AR) |
| `[1J1E8QRMffY]` | One Skill PPT | Animated Roadmap Infographics |
| `[ZtQTMWVTFMw]` | One Skill PPT | Animated Image Brush Mask Reveal |
| `[MoidpS7oop0]` | PowerPoint World | Quad-Hub Triggers + `90%` Auto-Reverse Button Press |

**Bespoke `v9.0` Workflow:** Run `python scripts/pptx_toolkit/idea_bank.py --synthesize --topic "<topic>" --slides N` to pull from the 71 motion/loop bank ideas, validate `blueprint.json` (`blueprint_gate.py`), author `<p:timing>` paths and triggers from scratch with `scripts/pptx_toolkit/ooxml_primitives.py` (using Brand DNA tokens and WCAG `>= 4.5:1` contrast), and pass `anti_template_gate.py` + `office/validate.py --strict`. *(Never call deprecated `scene_composer.py` presets.)*
