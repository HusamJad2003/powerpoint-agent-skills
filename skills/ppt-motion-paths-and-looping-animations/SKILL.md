---
name: ppt-motion-paths-and-looping-animations
description: >-
  Precision PowerPoint animations: bouncy Motion Paths (Smooth Start/End, Bounce
  End), Waterfall Delays, 270-degree Donut KPI counters (360 × %), masked line
  splits, Audio Bookmark loops, chart reveals.
---

# Motion Paths, Easing Physics, Looping Hacks & Chart Animations

Replace robotic slide animations with organic physics, synchronized infinite loops, mathematically exact KPI rings, and executive-ready progressive chart narration.

Read [timing-physics-and-chart-animations.md](./references/timing-physics-and-chart-animations.md) for full easing formulas, the silent Audio Bookmark loop build, 3D Perspective Orbiting Circular Agenda ring math, Rolling Wheel + moving dashed road + passing road-signs journey rig, masked text entrances, animated timelines, and helper-series chart recipes.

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

Follow [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) for multilingual execution, 2-round intake (Fast-Track skip + Pre-Build Brief), and Anti-AI-Slop rules.

- **Intake focus:** Confirm (1) objective (waterfall, bouncy card, float loop, `360 × %` donut, Audio Bookmark loop, 3D ellipse, rolling-wheel rig, chart reveal), (2) canvas/neutral/1-accent HEX, (3) language/RTL & object count `i`, (4) path/duration/stagger (`0.08 s` rapid / `0.12 s` smooth) + easing (`Smooth End: 0.25–0.50 s` vs. `Bounce End: 0.25–0.40 s`), (5) `On Click`/`With Previous`/`Auto-reverse`/Audio Bookmark `Loop until Stopped`, (6) native chart vs. shapes, Desktop 365/print fallback.
- **RTL & typography:** Mirror horizontal Motion Paths, waterfall delays, road scroll, masked line splits, and `By Category` wipes right→left; pad masked text for Arabic/Indic diacritics & CJK height; never use `byChar` on cursive scripts.
- **Verify:** `Smooth start + Smooth/Bounce end <= Duration` (never combine `Smooth end` + `Bounce end`), stack via `Add Animation` with `Appear (With Previous)` pre-hide, move only the **red endpoint dot** when reversing paths, use Audio Bookmark Hack (not unsynced `Repeat`), set `Smooth Start/End = 0` on `v = π·D / T` road rigs, test `Shift+F5`. Handoff via [`powerpoint-studio-orchestrator`](../powerpoint-studio-orchestrator/SKILL.md).
