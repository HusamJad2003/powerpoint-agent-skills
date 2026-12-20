---
name: ppt-glassmorphism-neumorphism-and-lighting
description: >-
  Native PowerPoint Glassmorphism frosted cards (Slide background fill + Blur),
  Neumorphic soft UI, 45-degree specular glows, Morph lenses, dark scrims, ambient
  glows, and elevation shadow presets.
---

# Glassmorphism, Neumorphism & UI Lighting in PowerPoint

Elevate flat slides into modern translucent, tactile UI surfaces using native **`Artistic Effects > Blur`**, **`Slide background fill`**, **`Inside` shadows**, **specular gradient rims**, and **calibrated drop-shadow depth**.

---

## When to Use This Skill
- Designing translucent **Glassmorphic KPI cards** over vibrant hero photography where text must stay crisp.
- Building movable/Morph-able **frosted-glass spotlight lenses** drifting across bold typography.
- Crafting soft, tactile **Neumorphic cards** with dual opposing highlights and shadows on neutral canvases.
- Balancing busy photographic backgrounds using **dark scrim gradients**, **ambient outer glows**, and **clean card elevation**.

*(Skip heavy blur/glass aesthetics for dense financial spreadsheets or printouts requiring maximum black-on-white contrast.)*

---

## Reference Guide
- [Glassmorphism, Frosty Edge, Neumorphism & Shadow Specs](./references/glass-neumorphism-and-shadows.md) — Exact numeric recipes for dynamic `Slide background fill` glass cards, specular `45°` white gradient rims, Morph-able frosted lenses, exact `#ECEFF1` Elevated & Inset dual-shadow Neumorphism, Hanging Pendulum Cards with top-rail + vertical strings + floor reflection, dark scrim overlays, and calibrated shadow presets with expected live motion outcomes.

---

## Surface Recipe Quick Matrix
| Aesthetic Surface | Core Mechanism | Key Numeric Spec | Expected Visual Result |
| :--- | :--- | :--- | :--- |
| **Dynamic Glass Card** | Blurred BG in `Format Background > Clipboard` + `Slide background fill` | Blur radius **`30–100`** (`40` ideal) | Real-time frosted blur adapts when dragged |
| **Frosty Glass Edge** | `Shadow > Inside Top/Center` + `45°` gradient rim | White `#FFFFFF`, **`0%` transp.**, **`20 pt` blur** | Subtle icy specular rim catching light |
| **Morph Frosted Lens** | Blurred screenshot + circle → `Merge Shapes > Intersect` | `1 pt` white rim (`20%` transp.), `!!lens1` | Gliding glass magnifying circle across slides |
| **Neumorphic Elevated (`#ECEFF1`)** | Canvas-matched `#ECEFF1` + dual opposite `Outer` shadows | Light `225°` `#FFFFFF` + dark `45°` `#B0BEC5` | Tactile convex card extruded cleanly upward |
| **Neumorphic Inset (`#ECEFF1`)** | Canvas-matched `#ECEFF1` + dual opposite `Inside` shadows | Dark `Inside Top Left` `#B0BEC5` + white `Inside Bottom Right` | Recessed concave well / pressed toggle button |
| **Hanging Pendulum Card** | Top rail + vertical strings + mirror pivot + floor reflection | Sway `±4°–8°`, reflection `72–82%` transp. | Gallery card swings from rail with floor sheen |
| **Photo Contrast Scrim** | Black rectangle / 2-stop gradient above photo | `40–60%` transp. (or `40% → 100%` left→right) | Vivid photo with effortless white-text legibility |
| **Elevated Modern Card** | Soft diffused Outer Shadow (never harsh default!) | Blur **`10–22 pt`**, Dist **`5–20 pt`**, Transp. **`50–80%`** | Crisp floating elevation, zero muddy black halos |

---

## Core Dynamic Glass Workflow (6 Fast Steps)
1. Crop hero photo to `16:9` (`Picture Format > Crop > Aspect Ratio > 16:9`).
2. Duplicate photo (`Ctrl+D`) → apply `Picture Format > Artistic Effects > Blur` (**Radius `40`**; up to `100` for ultra-soft frost).
3. Cut blurred twin (`Ctrl+X`) → right-click canvas → **`Format Background > Fill > Picture or texture fill > Clipboard`**.
4. Center the original sharp photo on top.
5. Draw a Rounded Rectangle (`No Outline`) → set **`Format Shape > Fill > Slide background fill`**.
6. Add white **`Inside`** shadow (`0%` transparency, `20 pt` blur) + optional duplicate `45°` white gradient sheen (`White 1 pt, 50% transparency` outline).

---

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** paste the blurred background copy into **`Format Background > Clipboard`** so `Slide background fill` tracks pixels dynamically as cards move.
- **ALWAYS** pair translucent cards with crisp high-contrast typography and generous internal padding.
- **ALWAYS** use soft, high-blur, high-transparency shadows (`50–80%` transparency, `10–22 pt` blur) instead of harsh default Office shadows.
- **ALWAYS** rename Morph-able glass lenses with **`!!`** (`!!lens1`) in `Selection Pane` before duplicating slides.

### NEVER DO
- **NEVER** leave the blurred photo sitting on the slide canvas instead of setting it as the Slide Background (makes `Slide background fill` appear solid white!).
- **NEVER** drag the **black crop handles** when moving a Morph-able frosted lens on Slide 2—drag the inner shape so refraction stays aligned!
- **NEVER** apply heavy frosted blur under tiny low-contrast body text (`<12 pt`) or dense tabular reports.
- **NEVER** mix pure harsh `#000000` drop shadows at `0–20%` transparency onto light UI slides.

---

## Protocol & Verification Gate

Follow [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) for multilingual execution, 2-round intake (Fast-Track skip + Pre-Build Brief), and Anti-AI-Slop rules.

- **Intake focus:** Confirm (1) style (Glassmorphism, `#ECEFF1` Neumorphic, Morph `!!lens`, Hanging Pendulum, dark-scrim cards), (2) canvas/ink/1-accent HEX, (3) language/RTL & card count (`3–4` max, `>= 14 pt`), (4) calibration (`Blur 30–100`, scrim `40–60%`, `20 pt` inner rim, shadow `50–80%` transp. / `10–22 pt` blur), (5) static vs. `0.7–1.0 s` `!!lens` Morph / pendulum `±4°–8°`, (6) screen vs. PDF/print (blur flattens poorly).
- **RTL & legibility:** Flip contrast scrims (`40%→100%`) right→left for RTL heroes, mirror padding/numbering/specular rims while keeping one global light source; use stronger strokes (`>= 12 pt`, semi-bold CJK, `1.2–1.35×` line spacing).
- **Verify:** Blurred twin lives in `Format Background > Clipboard` (not stacked), WCAG AA `>= 4.5:1` over brightest photo pixel, opposing Neumorphic shadows (`225°` light / `45°` dark), zero black crop-handle drag on `!!lens`, and `Shift+F5` playback. Handoff via [`powerpoint-studio-orchestrator`](../powerpoint-studio-orchestrator/SKILL.md).
