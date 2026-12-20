---
name: ppt-data-charts-and-infographics
description: >-
  Editable PowerPoint data charts and animated infographics: Gray+1-Accent helper
  series, By Series/Category reveals, 270-degree spinning donuts (360 × %), Morph
  bars, masked Fly-In, 3D ribbons, staircase pies, timelines.
---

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
- [Charts, 270° Donut Counters, Ratio Gauges, Glass Tubes & Infographic Recipes](./references/charts-donuts-and-infographics.md) — Step-by-step embedded chart datasheet highlighting, 3 chart animation methods, exact `360 × %` donut math, Ratio Counter segmented arc + hidden mirror counterweight needle pivot trick, 3D Glass Tube liquid fill chart, `0.85 cm` 10% Morph bar grid, masked Fly-In bars, 3D folded ribbons, SmartArt cycle ungrouping, 3D staircase pie charts, and timeline timing tables.
- [Gamma-Style Visual Cards & Smart Diagrams](../../docs/guides/GAMMA_STYLE_DIAGRAMS.md) — Fluid `12–16 pt` rounded card grids, split `40/60`, pastel KPI tiles, Bento mosaics, 6 editable vector diagrams, and Arabic RTL mirroring.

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

Follow [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) for multilingual execution, 2-round intake (Fast-Track skip + Pre-Build Brief), and Anti-AI-Slop rules.

- **Intake focus:** Confirm (1) metric/story & real figures (`[SAMPLE]` if mock), (2) visual (Gray+1-Accent chart, `360 × %` donut, `180° × ratio` gauge, Glass Tube, SmartArt cycle, 3D staircase pie, timeline), (3) canvas/gray/1-accent HEX (`#CBD5E1`/`#64748B`), (4) locale/RTL/units, (5) trigger (`On Click`/`With Previous`), `By Series`/`By Category`, Morph `0.8–1.2 s`, `Smooth End`, zero `Bounce`, (6) editable chart/shapes/`python-pptx`/PDF.
- **RTL charts & labels:** Reverse horizontal timelines/cycles/bar order (`Values in reverse order`) right→left, set `rtl="1"`/`algn="r"`, isolate LTR tickers (`YoY +14.2%`, `Q4`), add padding for expanding/diacritic scripts, never use `byChar` on cursive labels.
- **Verify:** Exact math (`360 × %` donut, `180° × ratio` needle, `height ÷ 10` blocks), zero outline on baseline masks, grouped icon+slice (`Ctrl+G`), native editable Chart Data Editor (not dead bitmaps), restraint (`Appear`/`Fade`/`Wipe`, axes first), contrast/locale. Handoff via [`powerpoint-studio-orchestrator`](../powerpoint-studio-orchestrator/SKILL.md).
