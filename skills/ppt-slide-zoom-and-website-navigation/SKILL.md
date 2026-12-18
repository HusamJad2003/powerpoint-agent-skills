---
name: ppt-slide-zoom-and-website-navigation
description: >-
  Designs non-linear, app-like PowerPoint presentations and executive dashboards
  using Summary, Section, and Slide Zoom (Prezi-style hubs), Infinite Zoom,
  collapsible website-style sidebar menus (Motion Path sliding drawers and Fade
  toggles), persistent Morph icon navigation bars, clickable hyperlinks with
  ScreenTips, invisible Action Button overlays, and Mouse-Over Hover Zoom cards.
  Use when converting linear decks into interactive hubs, kiosks, portfolios, or
  clickable web-style prototypes.
---

# PowerPoint Slide Zoom & Website Navigation

Transform linear slide decks into clickable, web-app-style experiences and Prezi-like zoom hubs using native PowerPoint **Zoom**, **Hyperlinks**, **Action Settings**, **Selection Pane**, **Motion Paths**, and **Morph**—zero coding required.

## When to Use This Skill
- Building non-linear **Summary Zoom**, **Section Zoom**, **Slide Zoom**, or **Guide Map** hubs for executive Q&A and workshops.
- Creating continuous, self-advancing **Infinite Zoom** camera dives.
- Designing persistent **Morph icon navigation bars** where an active indicator glides smoothly across sections.
- Adding **collapsible website-style sidebar menus** (sliding drawer or fade toggle) on top of content slides.
- Wiring **invisible Action Button overlays**, **ScreenTips**, and PDF-safe internal slide links.
- Building **Mouse-Over Hover Zoom** cards for desktop kiosks and product showcases.

## Progressive Disclosure Reference
- [Zoom Dashboards, Collapsible Sidebars & Navigation UX](./references/zoom-and-sidebar-ux.md) — Complete bilingual step-by-step builds, exact ribbon paths, XML/PDF behavior, timing specs, device warnings, and troubleshooting.

## Quick Navigation Pattern Selector
| Goal | Best Pattern | Primary Ribbon Path (EN \| AR) | Expected Visual Result |
| :--- | :--- | :--- | :--- |
| Executive Q&A / chapter hub | Summary / Section Zoom | `Insert > Zoom > Summary / Section Zoom \| إدراج > تكبير/تصغير` | Clicking a tile zooms smoothly into the chapter and returns to the hub |
| Visual map / document callouts | Slide Zoom + Custom Icon | `Insert > Zoom > Slide Zoom \| تكبير/تصغير الشريحة` → `Change Image` | Map pins dive into detail slides with zero gray border frames |
| Continuous nested dive | Infinite Zoom | `Transitions > Morph \| تحويل تدريجي` + `After: 00:00.00` | Seamless self-advancing camera dive without stalling for clicks |
| App-like section dock | Morph Icon Bar | `Ctrl + K` (link **first**) + duplicate + `Morph (0.50 s)` | Active pill glides fluidly to the selected icon while content slides in |
| Website-style drawer | Collapsible Sidebar | `Motion Paths > Lines` or `Fade` + `Trigger > On Click of` | Hamburger button slides or fades a full-height drawer open/closed |
| Grouped `Icon + Text` button | Invisible Action Overlay | `Insert > Shapes > Action Buttons > Custom \| زر إجراء: مخصص` | Entire button zone is clickable with zero underlines or color shifts |
| Desktop hover showcase | Mouse-Over Hover Zoom | `Insert > Action > Mouse Over \| تمرير الماوس` + BG reset | Hovering inflates/flips a card; moving off-card resets to resting hub |

## Core Build Workflow
1. **Plan Sections & Layers:** Group slides into named Sections (`Home > Section > Add Section | الشريط الرئيسي > مقطع`) and rename every toggle/cover shape inside `Selection Pane` (`Alt + F10`) *before* wiring triggers or actions.
2. **Lock Linear Advance:** On interactive hub/menu slides, uncheck `Transitions > Timing > Advance Slide > On Mouse Click | عند النقر بالماوس` so stray clicks cannot break flow.
3. **Link Before Duplicating:** Assign all `Ctrl + K` hyperlinks, `ScreenTips`, and `Action Settings` on Slide 1 *first*, then duplicate (`Ctrl + Shift + D` for slides / `Ctrl + D` for objects) to avoid multiplying manual edits.
4. **Cover Groups with Invisible Hit Zones:** Place a `100%` transparent solid-fill rectangle (`No Outline`) over grouped `Icon + Text` buttons instead of linking groups directly.
5. **Audit Full Navigation:** Run `Shift + F5` and test every link, hover reset, `Return to Zoom` toggle, and back-to-home corner button (and test exported PDF links if delivering a read-ahead).

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** remove the default gray frame on Zoom thumbnails (`Zoom > Zoom Border > No Outline | بدون مخطط تفصيلي`) and turn off default reflections (`Zoom Effects > Reflection > None`).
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

## Official References
- Microsoft Support — Use Zoom for PowerPoint: https://support.microsoft.com/en-us/office/use-zoom-for-powerpoint-to-bring-your-presentation-to-life-9d6c12ad-f7ea-47cf-a1fb-b1b792978935
- Microsoft Support — Morph transition tips and tricks: https://support.microsoft.com/en-us/office/morph-transition-tips-and-tricks-bc7f48ff-f152-4ee8-9081-d3121788024f
