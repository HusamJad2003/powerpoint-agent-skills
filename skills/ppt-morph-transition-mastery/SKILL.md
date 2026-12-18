---
name: ppt-morph-transition-mastery
description: >-
  Masters Microsoft PowerPoint Morph transitions across slides: Objects/Words/Characters
  modes, the !! double-exclamation object-matching rule in Selection Pane,
  staggered off-canvas Fly-In ladders, Crop-Expand photo zooms, rotating
  circular carousels and timeline wheels, object spotlights, and schema-valid
  OOXML <p159:morph> injection. Use when the user asks to design smooth Morph
  transitions, match two different shapes with !!, animate timelines with Morph,
  or inject Morph XML programmatically.
---

# PowerPoint Morph Transition Mastery

Replace jarring slide cuts with effortless cinematic motion using **Morph** (`Transitions > Morph`) in PowerPoint 2019 / 2021 / Microsoft 365.

Read [morph-rules-and-choreography.md](./references/morph-rules-and-choreography.md) for full step-by-step builds: Crop-Expand handle rules, rotating wheel geometry, Liquid-Wave Sidebar (`Edit Points`), Accordion Sliding Folder Tabs, Interlocking Z-Order Sliding Drawers, and the schema-valid OOXML `<mc:AlternateContent>` snippet.

## The 3 Official Morph Modes (`ST_TransitionMorphOption`)

Path: **`Transitions > Morph > Effect Options`**

| Mode | OOXML Value | Audience Sees | Typography Tip |
| --- | --- | --- | --- |
| **Objects** | `option="byObject"` | Smooth interpolation of position, size, rotation, crop, color & 3D angles | Always safe — default choice |
| **Words** | `option="byWord"` | Matching words glide cleanly into new headline layouts | Great for headline restructuring |
| **Characters** | `option="byChar"` | Individual letters reassemble into anagrams/new titles | Best for Latin/non-cursive display titles |

## The Golden `!!` Object-Matching Rule

1. Open **`Home > Select > Selection Pane`** (`Alt + F10`).
2. Rename the source object on **Slide A** starting with `!!` (e.g., `!!heroCard`).
3. Rename the *different* target object on **Slide B** with the **exact same literal string** (`!!heroCard`).
4. Enforce **strict `1:1` uniqueness** — never put two objects with the same `!!name` on the same slide.
5. Apply **`Transitions > Morph`** on **Slide B** (the destination slide — not Slide A!).

## Official Timing Benchmarks

| Effect | Duration | Start / Feel |
| --- | --- | --- |
| Snappy UI card morph | `0.50 – 0.80 s` | Crisp executive software feel |
| Standard presentation morph | `0.80 – 1.10 s` | Smooth, zero lag or boredom |
| Hero / 3D / Rotating Wheel | `1.00 – 1.50 s` | Cinematic focus shift |
| Dramatic spotlight / flip | `1.50 – 2.00 s` | Reserve for openers & dividers |

## Mechanical Morph Pattern Selector

| UI / Motion Pattern | Core Trick | Typical `!!` Names | Duration |
| --- | --- | --- | --- |
| **Liquid-Wave Sidebar** | `Edit Points` Bezier wave curves wrapped around active icon | `!!wave_rail`, `!!active_dot` | `0.70–0.90 s` |
| **Accordion Folder Tabs** | Offset vertical/horizontal tabs tucked behind front rail | `!!tab_1`..`!!tab_4` | `0.75–1.00 s` |
| **Interlocking Sliding Drawer** | Drawer panel sandwiched between back wall & cutout facade | `!!drawer_panel`, `!!drawer_pull` | `0.65–0.85 s` |
| **Rotating Timeline Wheel** | Grouped ring + nodes (`Ctrl + G`) counter-rotated `90°` / `45°` | `!!wheel_outer`, `!!wheel_inner` | `0.85–1.10 s` |
| **Object Spotlight** | Full grayscale photo + cropped color twin sliding lens | `!!spotlight_lens` | `0.80–1.00 s` |

## Official Microsoft References

- [Morph transition: Tips and tricks](https://support.microsoft.com/en-us/office/morph-transition-tips-and-tricks-bc7f48ff-f152-4ee8-9081-d3121788024f)
- [Use the Morph transition in PowerPoint](https://support.microsoft.com/office/use-the-morph-transition-in-powerpoint-8dd9c7bada-b74bc-4ff4-95a9-f5bf529f795e)

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** design **Slide B (Final State)** first, then press `Ctrl + D` backward to build Slide A.
- **ALWAYS** assign `!!` names *before* duplicating across a multi-slide sequence.
- **ALWAYS** move outgoing/incoming elements onto the gray off-canvas area (`Ctrl + Scroll Wheel` to zoom out).
- **ALWAYS** group (`Ctrl + G`) timeline rings + numbered nodes *before* rotating across slides.
- **ALWAYS** wrap `<p159:morph>` inside `<mc:AlternateContent>` with `<p:fade/>` fallback when generating OOXML.

### NEVER DO
- **NEVER** delete an element on Slide A instead of dragging it off-canvas — deleted objects merely fade instead of gliding.
- **NEVER** duplicate the same `!!name` twice on a single slide — breaks `1:1` matching.
- **NEVER** drag the **black crop handles** when shifting a frosted glass lens image — drag the inner picture instead.
- **NEVER** use **`Characters`** mode on cursive/ligature scripts — prefer `Objects` or `Words`.
- **NEVER** apply Morph only to the destination slide if you intend to navigate backward live during Q&A.
