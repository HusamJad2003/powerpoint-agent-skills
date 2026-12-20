---
name: ppt-slide-zoom-and-website-navigation
description: >-
  Non-linear app-like PowerPoint navigation: Summary, Section, and Slide Zoom hubs,
  Infinite Zoom, sliding/Fade sidebar drawers, persistent Morph icon bars,
  ScreenTips, invisible hit zones, Hover Zoom cards.
---

# PowerPoint Slide Zoom & Website Navigation

Transform linear slide decks into clickable, web-app-style experiences and Prezi-like zoom hubs using native PowerPoint **Zoom**, **Hyperlinks**, **Action Settings**, **Selection Pane**, **Motion Paths**, and **Morph**—zero coding required.

---

## When to Use This Skill
- Building non-linear **Summary Zoom**, **Section Zoom**, **Slide Zoom**, or **Guide Map** hubs for executive Q&A and workshops.
- Creating continuous, self-advancing **Infinite Zoom** camera dives.
- Designing persistent **Morph icon navigation bars** where an active indicator glides smoothly across sections.
- Adding **collapsible website-style sidebar menus** (sliding drawer or fade toggle) on top of content slides.
- Wiring **invisible Action Button overlays**, **ScreenTips**, and PDF-safe internal slide links.
- Building **Mouse-Over Hover Zoom** cards for desktop kiosks and product showcases.

---

## Progressive Disclosure Reference
- [Zoom Dashboards, Collapsible Sidebars & Navigation UX](./references/zoom-and-sidebar-ux.md) — Complete step-by-step builds, exact English Ribbon paths, XML/PDF behavior, timing specs, device warnings, and troubleshooting.

---

## Quick Navigation Pattern Selector
| Goal | Best Pattern | Primary Ribbon Path | Expected Visual Result |
| :--- | :--- | :--- | :--- |
| Executive Q&A / chapter hub | Summary / Section Zoom | `Insert > Zoom > Summary / Section Zoom` | Clicking a tile zooms smoothly into the chapter and returns to the hub |
| Visual map / document callouts | Slide Zoom + Custom Icon | `Insert > Zoom > Slide Zoom` → `Change Image` | Map pins dive into detail slides with zero gray border frames |
| Continuous nested dive | Infinite Zoom | `Transitions > Morph` + `After: 00:00.00` | Seamless self-advancing camera dive without stalling for clicks |
| App-like section dock | Morph Icon Bar | `Ctrl + K` (link **first**) + duplicate + `Morph (0.50 s)` | Active pill glides fluidly to the selected icon while content slides in |
| Website-style drawer | Collapsible Sidebar | `Motion Paths > Lines` or `Fade` + `Trigger > On Click of` | Hamburger button slides or fades a full-height drawer open/closed |
| Grouped `Icon + Text` button | Invisible Action Overlay | `Insert > Shapes > Action Buttons > Custom` | Entire button zone is clickable with zero underlines or color shifts |
| Desktop hover showcase | Mouse-Over Hover Zoom | `Insert > Action > Mouse Over` + BG reset | Hovering inflates/flips a card; moving off-card resets to resting hub |

---

## Core Build Workflow
1. **Plan Sections & Layers:** Group slides into named Sections (`Home > Section > Add Section`) and rename every toggle/cover shape inside `Selection Pane` (`Alt + F10`) *before* wiring triggers or actions.
2. **Lock Linear Advance:** On interactive hub/menu slides, uncheck `Transitions > Timing > Advance Slide > On Mouse Click` so stray clicks cannot break flow.
3. **Link Before Duplicating:** Assign all `Ctrl + K` hyperlinks, `ScreenTips`, and `Action Settings` on Slide 1 *first*, then duplicate (`Ctrl + Shift + D` for slides / `Ctrl + D` for objects) to avoid multiplying manual edits.
4. **Cover Groups with Invisible Hit Zones:** Place a `100%` transparent solid-fill rectangle (`No Outline`) over grouped `Icon + Text` buttons instead of linking groups directly.
5. **Audit Full Navigation:** Run `Shift + F5` and test every link, hover reset, `Return to Zoom` toggle, and back-to-home corner button (and test exported PDF links if delivering a read-ahead).

---

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** remove the default gray frame on Zoom thumbnails (`Zoom > Zoom Border > No Outline`) and turn off default reflections (`Zoom Effects > Reflection > None`).
- **ALWAYS** link navigation icons *before* duplicating slides across sections (`N` links instead of `N × N`).
- **ALWAYS** use a **100% transparent Solid Fill** rectangle (`No Outline`) over grouped `Icon + Text` cards for reliable hit-testing across all PowerPoint builds.
- **ALWAYS** rename hamburger toggles and hover cover rectangles in `Selection Pane` (`Alt + F10`) before attaching `Trigger` or `Action` links.
- **ALWAYS** add a `Mouse Over > Slide 1` reset trigger on the background behind Hover Zoom cards.
- **ALWAYS** hold **`Shift`** when dragging `Motion Paths > Lines` endpoints for collapsible drawers to prevent vertical drift.

### NEVER DO
- **NEVER** attach a hyperlink directly to a **Grouped** `Icon + Text` object (PowerPoint disables hyperlinks on groups) or rely only on exact letter strokes.
- **NEVER** leave `Return to Zoom` checked on a multi-slide section when presenters need to advance linearly through subsequent sub-slides.
- **NEVER** leave `Advance Slide: On Mouse Click` enabled on an auto-advancing **Infinite Zoom** slide or branching hub slide.
- **NEVER** rely on **`Mouse Over`** hover actions for tablets, iPads, phones, or touchscreens—build a `Mouse Click` variant instead.
- **NEVER** forget a persistent **Home / Back** button (placed on the `Slide Master` or top corner) on deep-dive slides where `Return to Zoom` is unchecked.

---

## Official References
- Microsoft Support — Use Zoom for PowerPoint: https://support.microsoft.com/en-us/office/use-zoom-for-powerpoint-to-bring-your-presentation-to-life-9d6c12ad-f7ea-47cf-a1fb-b1b792978935
- Microsoft Support — Morph transition tips and tricks: https://support.microsoft.com/en-us/office/morph-transition-tips-and-tricks-bc7f48ff-f152-4ee8-9081-d3121788024f

---

## Protocol & Verification Gate

Follow [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) for multilingual execution, 2-round intake (Fast-Track skip + Pre-Build Brief), and Anti-AI-Slop rules.

- **Intake focus:** Confirm (1) pattern (Summary/Section/Slide/Infinite Zoom, Morph icon bar, sliding/Fade drawer, Hover kiosk), (2) `4–6` sections + `Return to Zoom`, (3) desktop mouse vs. touch/tablet vs. PDF, (4) `0.50 s` Morph / `0.40 s` `Shift`-locked drawer, (5) editorial light (`#F7F8FA`) + 1 accent HEX, (6) language/RTL anchor edge/numerals.
- **RTL & cross-locale IDs:** Mirror drawers to **right edge** (invert X-offset Motion Paths), place Morph docks/Home on leading edge, flip arrows, keep `Selection Pane` IDs ASCII (`Btn_Menu`, `Drawer_Panel`, `Hit_Home`), budget `20–35%` expansion, `1.25–1.35×` CJK line height, zero `byChar` on cursive titles.
- **Verify:** `Shift+F5` test of *every* Zoom tile, drawer open/close, invisible hit-zone (`>= 44 px`), and Home/Back button; `Advance Slide > On Mouse Click` unchecked on hub slides; zero `Mouse Over` on touch decks; internal PDF links tested. Coordinate via [`powerpoint-studio-orchestrator`](../powerpoint-studio-orchestrator/SKILL.md).
