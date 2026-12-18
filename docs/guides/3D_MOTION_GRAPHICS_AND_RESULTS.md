# Simple 3D Motion Graphics, Morph Choreography & Visual Results Guide

> A practical, visually illustrated English guide covering how to build **simple 3D motion graphics** and cinematic **Morph** transitions directly inside Microsoft PowerPoint (no Blender or After Effects required) — featuring **real slide previews**, exact Ribbon click paths, numeric parameters, and clear descriptions of what the audience sees on screen.

---

## Main Preview: Complete Executive Showcase Deck (14 Slides / 16:9 HD)

![Hero Cover — Power Skills Hub 24 Agent Skills](../assets/slides/slide_01.png)

- **Ready-to-Run Deck:** `templates/Power_Skills_3D_Motion_Showcase.pptx` (includes real `<p159:morph option="byObject"/>` transitions across Slides 2–14 and crisp `Segoe UI` LTR typography).
- **Programmatic Generator:** [`skills/ppt-3d-showcase-deck-generator/scripts/generate_showcase_deck.py`](../../skills/ppt-3d-showcase-deck-generator/scripts/generate_showcase_deck.py)

---

## 1. The 24-Skill Ecosystem Across 6 Specialized Domains

![24-Skill Architecture across 6 Domains](../assets/slides/slide_02.png)

The five skills dedicated to 3D motion graphics and visual transitions:

| # | Skill (`skills/`) | Core Focus |
| --- | --- | --- |
| 07 | [`ppt-simple-3d-motion-graphics`](../../skills/ppt-simple-3d-motion-graphics/SKILL.md) | `.glb`/`.fbx` models, the 5 native 3D animations, 2D-to-3D tricks without Blender, Flip & Neumorphic cards |
| 08 | [`ppt-morph-transition-mastery`](../../skills/ppt-morph-transition-mastery/SKILL.md) | Selection Pane `!!` rule, `byObject`/`byWord`/`byChar` modes, rotating wheels, OOXML injection |
| 09 | [`ppt-parallax-and-infinite-zoom`](../../skills/ppt-parallax-and-infinite-zoom/SKILL.md) | 3-layer parallax (`Remove Background` + PNG clouds), Split-Crop title reveals, Infinite Zoom |
| 10 | [`ppt-motion-paths-and-looping-animations`](../../skills/ppt-motion-paths-and-looping-animations/SKILL.md) | Bounce physics, Waterfall formulas, `270°` Donut counters, Audio Bookmark Hack, chart narration |
| 11 | [`ppt-3d-showcase-deck-generator`](../../skills/ppt-3d-showcase-deck-generator/SKILL.md) | `python-pptx` deck generation, `1920×1080 PNG` export, and visual result breakdowns |

---

## 2. PowerPoint Ribbon & Secret Buttons Map

![PowerPoint Ribbon & Secret Buttons Map](../assets/slides/slide_03.png)

| Tool | Exact Ribbon Path | Why It Matters for 3D Motion |
| --- | --- | --- |
| **Selection Pane** | `Home > Select > Selection Pane` (`Alt+F10`) | Rename mismatched shapes with `!!` so Morph pairs them `1:1` |
| **3D Model Views** | `3D Model Format > 3D Model Views` | Preset camera angles prevent wobble across slides |
| **Animation Pane** | `Animations > Animation Pane` | Precision control over `Delay`, `Bounce End`, and Triggers |
| **Merge Shapes** | `Shape Format > Merge Shapes` | Build custom frosted-glass lenses and photo masks |
| **Crop & Remove Bg** | `Picture Format > Crop / Remove Background` | Isolate foreground cutouts for parallax and control crop handles |

---

## 3. Simple 3D Motion Graphics (5 Native Animations + Depth Without Blender)

![Simple 3D Motion Graphics — 5 Native 3D Animations](../assets/slides/slide_04.png)

### The 5 Native 3D Model Animations (`Animations > 3D`)

| # | Animation | Category | Recommended Settings | Audience-Eye Result |
| --- | --- | --- | --- | --- |
| 1 | **Arrive** | Entrance | `1.00–1.50 s`, `With Previous` | Model glides cleanly into view with soft rotational settling |
| 2 | **Turntable** | Emphasis | `Continuous`, `6–12 s`, `Repeat: Until End of Slide` | Smooth 360° showroom spin highlighting every angle |
| 3 | **Swing** | Emphasis | `Small`, `2.0–3.0 s`, `Repeat` | Subtle pendulum sway that draws focus without distraction |
| 4 | **Jump & Turn** | Emphasis | `1.25–1.75 s`, `On Click` | Energetic hop + full spin to spotlight a key milestone |
| 5 | **Leave** | Exit | `0.75–1.00 s`, `After Previous` | Graceful spin-away exit clearing space for the next point |

### Flat 2D-to-3D Conversion Recipe (Zero Blender)
1. `Format Shape > Effects > 3-D Format`:
   - **Top Bevel:** `Circle` (`Width: 6 pt`, `Height: 4 pt`)
   - **Depth:** `12 pt` to `36 pt` (15–25% darker than base fill)
   - **Material:** `Plastic` or `Matte` | **Lighting:** `Three Point` (`Angle: 30°–45°`)
2. `3-D Rotation`: `Isometric Top Up` (`X=35°, Y=325°`).
3. **Official `.glb` Guidelines:** Prefer `.glb` files under `5–15 MB` with `1024×1024` textures for smooth 60 FPS playback. Trigger embedded animation scenes with **`Spacebar`** and switch scenes using **`Ctrl+Tab`**.

---

## 4. Visual Results Explained: 3D Camera Orbit (`Slide A → Morph → Slide B`)

![3D Morph Camera Orbit Keyframe Breakdown](../assets/slides/slide_05.png)

```text
┌───────────────────────────┐                      ┌───────────────────────────┐
│ SLIDE A (Establishing)    │   Morph  1.00–1.50s  │ SLIDE B (Detail Orbit)    │
│   [3D Model] Front-Iso    │ ──────────────────►  │  [3D Model] Y:+45°..+75°  │
│   Scale: 100%  BG: 100%   │   option="byObject"  │  Scale: 135–140% BG:112%  │
│   Callout: Off-right      │                      │  Callout: Glides in       │
└───────────────────────────┘                      └───────────────────────────┘
```

- **What the audience sees:** The camera orbits smoothly around the 3D model while the background pushes forward slightly (`108%–115%` dolly-zoom feel) and the spec card glides in cleanly from the right edge with zero harsh jump cuts.
- **Golden Rule:** Keep **`Bring to Front`** enabled on the 3D model across every slide, and avoid stacking multiple heavy active `.glb` models on one transition.

---

## 5. 3-Layer Parallax & Split-Crop Title Reveal

![3-Layer Parallax & Split-Crop Title Motion](../assets/slides/slide_06.png)

- **The Secret to Authentic Parallax:** Every depth layer must travel at a different speed and scale (`BG: 1.0×` → `Title: 1.6×` → `FG Cutout: 2.2×`). Identical motion across layers destroys the depth illusion.
- **Mandatory Z-Order Stack (Back → Front):** `[Full Photo] → [Title Text] → [Cutout Foreground] → [4 PNG Clouds]`.
- **Split-Crop Title Reveal:** PowerPoint cannot crop live editable text boxes. Copy text and **`Paste as Picture`**, **hide** (never delete) the original text box in Selection Pane for future edits, and set `Transitions > Advance Slide > After: 00:00.00` with **`On Mouse Click` unchecked**.

---

## 6. The `!!` Rule, Waterfall Bounce Timing & Audio Bookmark Hack

![Morph !! Rule & Bouncy Waterfall Timing](../assets/slides/slide_07.png)

- **Official `!!` Matching Rule:** To morph two completely different shapes or photos into one another, rename both using the exact same `!!`-prefixed identifier (e.g., `!!badge`) with strict `1:1` uniqueness per slide.
- **Easing Constraints (`Smooth Start / Smooth End / Bounce End`):** `Smooth start + Smooth end` (or `Bounce end`) must never exceed total `Duration`, and never pair `Smooth end` with `Bounce end` on the same effect.
- **Audio Bookmark Hack for Multi-Step Loops:** To loop a synchronized multi-step sequence, insert a silent audio file whose length equals `Sequence Duration + Rest Pause` (e.g., `5.0 s + 2.0 s = 7.0 s`), enable **`Loop until Stopped`** and **`Hide During Show`**, add a bookmark at `00:00.00`, and assign all animations to **`Trigger > On Bookmark 1`**.

---

## 7. Glassmorphism, Neumorphism & `270°` Donut KPI Rings

![Glassmorphism, Neumorphism & 270° Donut KPI Cards](../assets/slides/slide_08.png)

- **Donut Counter Formula:** `Spin Angle = 360° × Percentage` (`75% = 270°`, `85% = 306°`, `50% = 180°`). Use `Emphasis > Spin` with `1.00 s` duration and `Smooth End: 0.75 s`.
- **Floating Neumorphic Loop:** `Motion Paths > Lines (Down)`, `Duration: 2.00 s`, `Smooth Start/End: 1.00 s`, **`Auto-reverse: ON`**, staggered delays (`0.0 / 0.2 / 0.4 / 0.8 s`).

---

## 8. Remaining Showcase Deck Previews (Slides 09–14)

| Slide | Key Topic |
| --- | --- |
| ![Interactive Decks & Sidebar Mockup](../assets/slides/slide_09.png) | **Slide 09:** Interactive decks, `Slide Zoom`, triggers, and collapsible sidebar mockup |
| ![AI & python-pptx Automation Pipeline](../assets/slides/slide_10.png) | **Slide 10:** AI presentation pipeline, `python-pptx`, and OOXML Morph injection |
| ![Power BI Star Schema & DAX](../assets/slides/slide_11.png) | **Slide 11:** Star Schema architecture and core DAX measure patterns |
| ![Power BI Modern UX & AI Visuals](../assets/slides/slide_12.png) | **Slide 12:** Modern Power BI UX, Bookmarks, and AI visuals |
| ![Executive Reports & 15-Min Workshops](../assets/slides/slide_13.png) | **Slide 13:** Executive reporting (`7-Step` / `5C`), data storytelling, and `15-min` workshops |
| ![Quick-Start & 24-Skill Map](../assets/slides/slide_14.png) | **Slide 14:** One-command installation for all 24 skills on PowerShell & Bash |

---

## 9. Official Documented References

- [Morph transition: Tips and tricks — Microsoft Support](https://support.microsoft.com/en-us/office/morph-transition-tips-and-tricks-bc7f48ff-f152-4ee8-9081-d3121788024f)
- [Use the Morph transition in PowerPoint — Microsoft Support](https://support.microsoft.com/office/use-the-morph-transition-in-powerpoint-8dd9c7bada-b74bc-4ff4-95a9-f5bf529f795e)
- [Get creative with 3D models — Microsoft Support](https://support.microsoft.com/office/get-creative-with-3d-models-b4923a10-f0ae-4ab6-b258-ba5e13d2a45d)
- [3D animation effects in PowerPoint — Microsoft Support](https://support.microsoft.com/office/3d-animation-effects-in-powerpoint-744319d6-5cfa-4ebf-8461-8d070bdaff96)
- Complete `[MS-PPTX]` specification details for `CT_MorphTransition` under `http://schemas.microsoft.com/office/powerpoint/2015/09/main` are documented in [`docs/research/microsoft-powerpoint-3d-morph-motion.md`](../research/microsoft-powerpoint-3d-morph-motion.md).
