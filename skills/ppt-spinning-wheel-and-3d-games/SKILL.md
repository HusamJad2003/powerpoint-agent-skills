---
name: ppt-spinning-wheel-and-3d-games
description: >-
  Interactive PowerPoint spinning wheels and games: zero-wobble Pie-Chart Wheels of
  Fortune, custom vector wheels, 8-slice Morph menus, 3D flipping cards, 6-layer
  rotating dice, ClassPoint and web wheels.
---

# PowerPoint Spinning Wheel & 3D Games

Gamify workshops, trainings, classrooms, and interactive portfolios with **zero-wobble spinning wheels**, **8-slice rotating navigation menus**, **3D flipping cards**, and **3D tumbling dice**—built natively in PowerPoint (plus instant add-in/web options).

---

## When to Use This Skill
- Creating a **DIY Wheel of Fortune / Random Name Picker** with 12+ equal slices that starts and stops unpredictably on click.
- Building an **8-slice spinning wheel navigation menu** with animated hamburger bars and `Morph (1.00 s)`.
- Designing **3D flipping photo cards** (`180°` Morph rotation + size scale) or **rotating interactive cards** for team bios and product specs.
- Adding **interactive 3D rotating dice** (`1–6` stacked 3D models or Morph tumbling roll) for board games and icebreakers.
- Launching an instant **ClassPoint** classroom spin wheel (with Stars, Auto Pick, Emoji Cards) or **AhaSlides / Wheel of Names** fallback for 30+ live phone entries.

---

## Progressive Disclosure Reference
- [Spinning Wheels, 8-Slice Menus, 3D Cards & Rotating Dice Recipes](./references/wheel-dice-and-cards.md) — Step-by-step builds with official English Ribbon paths, exact timings/angles, wobble-fix instructions, custom shapes method, and ClassPoint/web alternatives.

---

## Quick Gamification Selector
| Deliverable | Best Technique | Critical Setting | Expected Visual Result |
| :--- | :--- | :--- | :--- |
| Fair raffle / name picker (offline) | Pie-Chart Spin Wheel | Cut & **Paste as Picture** + `Spin 0.50 s` + `Appear` brake | Centered rapid spin; second click brakes cleanly under pointer |
| Custom-branded wheel art | Custom Shapes Wheel | `4.5"` circle + `0.01"` dividers + `Ctrl + G` | Bespoke vector wheel with exact brand palette |
| 30+ live phone entries | AhaSlides / Wheel of Names | Live audience input / quiz import | Crowd adds own names live from phones in seconds |
| Zero-setup classroom picker | ClassPoint Add-in | `Name Picker` toolbar icon (desktop PPT only) | Instant wheel / Emoji Cards / Auto Pick + Stars over any slide |
| Creative 5–8 topic menu | 8-Slice Spinning Menu | `80%` transparent inactive slices + `Morph 1.00 s` | Wheel rotates active slice to pointer as hamburger morphs |
| Team bio / spec card reveal | 3D Flipping Photo Card | `180°` 3D rotation + size scale + `Morph 2.00 s` | Card pops forward & flips 180° to reveal details on back |
| Board game / icebreaker roll | 3D Rotating Dice | 6 stacked `dice 1..6` + `0.50 s` `ROLL` trigger | Snappy tumbling cycle landing cleanly on faces 1–6 |

---

## Core Build Workflow
1. **Center & Flatten Before Spinning:** Always convert live native Pie Charts to a static **Picture** (`Ctrl + X` → `Paste as Picture`) so text label widths never shift the rotation center.
2. **Rename Trigger Elements First:** Open `Selection Pane` (`Alt + F10`) and name `Btn_Spin`, `Anchor`, `Wheel_Pic`, `Btn_Roll`, `dice 1..6` before adding animations.
3. **Wire Dual Start/Brake Stacks Safely:** Apply `Emphasis > Spin` (`0.50 s`, `Repeat: Until Next Click`), then click **`Animations > Add Animation`** (never the main gallery!) to add **`Entrance > Appear`** as the brake under the **exact same Trigger**.
4. **Lock Slide Advance:** Disable `Transitions > Timing > Advance Slide > On Mouse Click` on wheel/dice slides so missed clicks never skip ahead.
5. **Test Rotation & Centering (`Shift + F5`):** Run at least 5 consecutive start/stop clicks to verify zero wobble, unpredictable stops, and clean alignment with the top pointer triangle.

---

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** enter **identical numeric values** (e.g., `1`, `15`, or `20`) in Column B of PowerPoint's built-in Chart Data Editor so every slice has equal win probability.
- **ALWAYS** **Cut & Paste as Picture** when spinning a Pie Chart—eliminates bounding-box wobble completely.
- **ALWAYS** set spinning wheel duration to **`0.50 s` (Very Fast)** with **`Repeat: Until Next Click`** so participants cannot time their stop click.
- **ALWAYS** use **`Animations > Add Animation`** when stacking the **`Appear`** brake under `Spin`.
- **ALWAYS** apply **`Transitions > Morph`** to **both** slides for 3D Flipping Photo Cards if presenters will navigate backward and forward during Q&A.
- **ALWAYS** link icons/slices on Slide 1 *before* duplicating across all 8 slides of an 8-slice spinning menu.

### NEVER DO
- **NEVER** apply a `Spin` animation directly to a live native Pie Chart (causes off-center wobble and ignores label bounding fixes).
- **NEVER** set wheel spin duration to `2.0 s`–`3.0 s` (participants can visibly track and game the stop slice).
- **NEVER** forget `Repeat: Until Next Click`—without it, the wheel stops rigidly after a single 360° turn.
- **NEVER** use the main Animations gallery to add `Appear` on top of `Spin`—it overwrites and deletes the `Spin` animation.
- **NEVER** leave ClassPoint running in PowerPoint Online—install the Windows desktop add-in.

---

## Protocol & Verification Gate

Follow [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) for multilingual execution, 2-round intake (Fast-Track skip + Pre-Build Brief), and Anti-AI-Slop rules.

- **Intake focus:** Confirm (1) mechanic (Pie-Chart Wheel, vector wheel, 8-slice Morph menu, 3D flip cards, 6-layer dice, ClassPoint Name Picker, web wheel for `30+` live users), (2) entries/`8–12` equal slices (`1` in Col B), (3) `0.50 s` `Spin` + brake / `1.00 s` Morph menu / `2.00 s` 180° flip, (4) offline desktop vs. ClassPoint/web, (5) 3–4 tone alternating palette + top pointer, (6) language/RTL/localized `SPIN`/`ROLL`/`FLIP`.
- **RTL & ASCII IDs:** Mirror 8-slice menu reading/pointer order, right-align flip-card backs (`rtl="1"`), check radial label clearance *before* `Paste as Picture`, keep `Selection Pane` IDs ASCII (`Btn_Spin`, `Wheel_Pic`, `Anchor`, `Btn_Roll`, `dice 1..6`), zero `byChar` on cursive headings.
- **Verify:** Pie chart flattened via `Cut > Paste as Picture`, `5+` `Shift+F5` spin/stop clicks (zero wobble), brake `Appear` shares exact Trigger with `Spin` (`Add Animation`), `Advance Slide > On Mouse Click` off, bidirectional `Morph` on both flip slides, `dice 1..6` cycling & projection readability. Coordinate via [`powerpoint-studio-orchestrator`](../powerpoint-studio-orchestrator/SKILL.md).
