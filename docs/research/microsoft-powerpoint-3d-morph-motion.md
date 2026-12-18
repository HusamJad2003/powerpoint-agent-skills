# Microsoft PowerPoint 3D Motion Graphics, Morph & Choreography Reference

> **Document Type:** Official 3D & Morph Technical Reference  
> **Scope:** Microsoft 365 PowerPoint — all 5 native 3D animations, Effect Options, Morph camera orbits, the `!!` object-matching rule, motion-path easing, triggers, waterfall timing formulas, and `.glb/.fbx` asset guidelines.

---

## 1. The 5 Native 3D Animations

These animations appear automatically under **`Animations > 3D`** whenever a 3D model (`.glb`, `.glTF`, `.fbx`, `.obj`) is selected:

| # | Animation | Category | Visual Behavior | Best Use Case |
|---|---|---|---|---|
| 1 | **Arrive** | Entrance | Smoothly rotates the model into the scene from off-axis perspective | Revealing a product or hero object on an opening slide |
| 2 | **Turntable** | Emphasis | Spins the model around its axis (optionally `Continuous`) for a full 360° showcase | Products, hardware, architectural models, or 3D logos |
| 3 | **Swing** | Emphasis | Rocks the model gently left/right (or forward/back) like a pendulum | Subtle ambient motion for globes, icons, or focal mascots |
| 4 | **Jump & Turn** | Emphasis | Lifts the model upward, completes a mid-air spin, and lands back in place | Celebratory moments, key callouts, or interactive game feedback |
| 5 | **Leave** | Exit | Rotates and fades the model gracefully out of the 3D scene | Clearing the stage without a jarring hard cut |

---

## 2. 3D Animation Effect Options

After applying any 3D animation, open **`Animations > Effect Options`** to configure:

- **Direction / Axis:**
  - Rotate around the **Y-axis (vertical axis — horizontal spin)** for classic `Turntable` showcases.
  - Rotate around the **X-axis (horizontal axis — forward/back tilt)** to reveal top or bottom details.
  - Rotate around the **Z-axis (depth axis)** for radial tilting.
  - Directional presets **In Place / Up / Down / Left / Right** on `Arrive`, `Leave`, and `Jump & Turn`.
- **Rotation Amount / Intensity:**
  - **`Small` / `Strong`** on `Swing` and `Jump & Turn`.
  - **`Half Spin` / `Full Spin` / `Continuous`** on `Turntable` (tune `Duration` between `2.0s` and `12.0s` for calm cinematic pacing).
- **Combining 3D Animations with Morph:**
  1. Slide 1: Large centered model with continuous `Turntable`.
  2. Slide 2 (duplicated with `Ctrl+Shift+D`): Model scaled down, repositioned left, rotated to a new angle, plus **`Transitions > Morph`**.
  3. On advance, the model glides, scales, and orbits smoothly (`0.8s–1.2s`), and a `Jump & Turn` emphasis can fire after Morph completes.

---

## 3. Morph Transition, Camera Orbit & The `!!` Naming Rule

### A) Three Morph Modes (`ST_TransitionMorphOption`)
Path: **`Transitions > Morph > Effect Options`**

| UI Mode | OOXML Value (`p159:morph`) | Audience Sees |
|---|---|---|
| **Objects** | `option="byObject"` | Shapes, photos, cards, and 3D models smoothly glide, scale, and rotate (default) |
| **Words** | `option="byWord"` | Shared words travel to their new locations while unique words fade in/out |
| **Characters** | `option="byChar"` | Individual letters detach and rearrange into new words (ideal for anagrams and kinetic headlines) |

### B) The `!!` Custom Object-Matching Rule
Per Microsoft's official documentation (*Morph transition: Tips and tricks*):
- PowerPoint automatically matches identical objects copied between consecutive slides.
- **When do you need `!!`?** Whenever you want to **force two visually different shapes** to morph into one another (e.g., a circle on Slide 1 morphing into a rounded card or polygon on Slide 2, or swapping two images inside the same frame).
- **Mandatory Rules:**
  1. Open **`Home > Select > Selection Pane`** (`Alt+F10`).
  2. Rename the object on Slide **A** with a `!!` prefix and unique ID (e.g., `!!heroCard`).
  3. Rename the target object on Slide **B** to the **exact same string** (`!!heroCard` — matching is case-sensitive).
  4. **Unique `1:1` pairing:** Never assign the same `!!name` to two different shapes on the same slide.
  5. **Compatible object types:** Keep pairs within the same class (shape-to-shape, picture-to-picture) for reliable interpolation.
  6. Apply **`Transitions > Morph`** to Slide **B** (never Slide A).

### C) Simulating a 3D Camera Orbit via Morph
```mermaid
flowchart LR
  A["Slide A — Keyframe 1<br/>Model: Scale 100%, Y=0°, X=10°<br/>BG: Slight zoom 100%"] -->|"Transitions > Morph<br/>Duration: 1.00s | byObject"| B["Slide B — Keyframe 2<br/>Model: Scale 135%, Y=45°, X=22°<br/>BG: Zoom 112% + Shift Left"]
  B -->|"Transitions > Morph<br/>Duration: 0.90s | byObject"| C["Slide C — Keyframe 3<br/>Model: Scale 65% (Left), Y=-30°<br/>Content Card Enters from Right"]
```
- **Cinematic depth secret (Parallax + Dolly Zoom):** Never animate only the foreground object. Scale the backdrop to `108%–115%` or shift three depth layers at staggered ratios (`BG` at `1x`, `Mid` at `1.6x`, `FG` at `2.2x`) on Slide B to create genuine camera parallax.

---

## 4. Official OOXML Schema for Morph (`[MS-PPTX]`)
Per Microsoft's **`[MS-PPTX]`** Open Specification:
- **Namespace:** `http://schemas.microsoft.com/office/powerpoint/2015/09/main` (prefix `p159`)
- **Complex Type:** `CT_MorphTransition` with required attribute `option` of type `ST_TransitionMorphOption` (`byObject` | `byWord` | `byChar`).
- Always wrap inside `<mc:AlternateContent>` with `<mc:Fallback><p:transition><p:fade/></p:transition></mc:Fallback>` for backwards compatibility with older viewers.

---

## 5. Motion Paths, Smooth Start/End, Bounce End & Triggers

Configure via: **`Animation Pane > Double-Click Effect > Effect Tab`**

| Setting | Physics Behavior | Recommended Values |
|---|---|---|
| **Smooth start** | Gradual acceleration (ease-in) that removes robotic snapping | `0.10s – 0.25s` (15–25% of duration) |
| **Smooth end** | Elegant deceleration before landing (ease-out) — gold standard for executive decks | `0.25s – 0.50s` (50–70% of duration) |
| **Bounce end** | Elastic spring bounce upon reaching the destination | `0.20s – 0.40s` (great for UI cards and games; avoid in rigid board memos) |

> **Technical Constraint:** `Smooth start + Smooth end` (or `Smooth start + Bounce end`) **must not exceed total `Duration`**. Do not combine `Smooth end` and `Bounce end` on the same animation because they govern mutually exclusive landing curves.

### Triggers
Path: **`Animations > Trigger > On Click of`**
- Fires object `B`'s animation when the user clicks object `A` without advancing the slide.
- Essential for collapsible navigation drawers, popup modal cards, self-paced quizzes with hidden feedback, and `Bookmark Triggers` synced to audio/media cues.

---

## 6. Waterfall Delay Choreography Formulas

Use staggered delays instead of simultaneous entrances for KPI cards, icons, and process steps:

| Pattern | `Duration` | Cumulative `Delay` for item `i` (`i = 0,1,2, ...`) | `Start` Mode | Audience Feel |
|---|---:|---|---|---|
| **Rapid Executive Reveal** | `0.45s` | `i × 0.08s` (`0.00, 0.08, 0.16, 0.24s`) | `With Previous` | Crisp, modern, and confident (McKinsey / keynote pacing) |
| **Smooth Cascade Cards** | `0.65s` | `i × 0.12s` (`0.00, 0.12, 0.24, 0.36s`) | `With Previous` | Fluid and refined when paired with `Smooth end: 0.45s` |
| **Hero Focus Sequence** | `0.80s` | Headline `0.00s` -> Hero Card `0.20s` -> Details `0.45s` | `With Previous` | Guides visual hierarchy intentionally across the slide |
| **Morph Transition** | `0.80s – 1.10s` | — (slide transition) | `On Click` or `After 0.0s` | Seamless state shift without sluggish waiting |

> **Pacing Tip:** Avoid transitions or motion paths longer than `1.5s` in executive presentations (except continuous ambient `Turntable` loops).

---

## 7. Lightweight 3D Asset Guidelines (`.glb` / `.glTF` / `.fbx`)

| Criterion | Official Guideline | Why |
|---|---|---|
| **Best File Format** | **`.glb`** (Binary glTF 2.0) | Recommended by Microsoft; bundles geometry, textures, and animations in one compact file |
| **`.fbx` Status** | Use cautiously or convert to `.glb` | Supports skeletal animation, but modern Office security policies may restrict embedded `.fbx` content |
| **Static Formats** | `.obj`, `.3mf`, `.stl`, `.ply` | Supported for static geometry; `.stl` and `.ply` do not carry colors or textures |
| **File Size Target** | No hard official limit, but target **`< 5–15 MB`** per model | Models embed directly inside the `.pptx`; oversized assets cause sluggish Morph frames |
| **Embedded Animations** | Up to **~18 animation clips** per file | Play/pause via **`Spacebar`**; cycle clips via **`Ctrl+Tab`** or the `Scenes` menu |
| **Polycount & Textures** | Decimate to low-poly and size textures to `1024×1024` or `512×512` | Keeps playback fluid at 60fps on standard business laptops |

---

## 8. Official References

- Morph transition: Tips and tricks: https://support.microsoft.com/en-us/office/morph-transition-tips-and-tricks-bc7f48ff-f152-4ee8-9081-d3121788024f
- Use the Morph transition in PowerPoint: https://support.microsoft.com/office/use-the-morph-transition-in-powerpoint-8dd9c7bada-b74bc-4ff4-95a9-f5bf529f795e
- Get creative with 3D models: https://support.microsoft.com/office/get-creative-with-3d-models-b4923a10-f0ae-4ab6-b258-ba5e13d2a45d
- 3D animation effects in PowerPoint: https://support.microsoft.com/office/3d-animation-effects-in-powerpoint-744319d6-5cfa-4ebf-8461-8d070bdaff96
- Microsoft OpenSpecs `[MS-PPTX]` Reference (via Microsoft Learn documentation for `CT_MorphTransition` & `ST_TransitionMorphOption` in namespace `http://schemas.microsoft.com/office/powerpoint/2015/09/main`).
