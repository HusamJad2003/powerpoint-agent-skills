# Compound Transitions, 16 Executable Scene Blueprints & 12 Delivery Playbooks (`v8.2`)

Operational engineering recipes for **`ppt-compound-scenes-and-choreography-bank` (Skill #29)**. Every cited video ID comes strictly from `all_powerpoint_673_urls.csv` or `NEW_IDEAS_EXPANSION_2026.md`.

---

## 1. Twenty Compound Transitions (`2–4` Chained Native Mechanics)

| # | Compound Transition | Chained Mechanics | Exact Layer Stack (Back → Front) & `!!` IDs | Timing & Easing | RTL Mirror Rule | Common Failure Mode |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | **Cutout Mask Morph Zoom** | Merge Shapes Cutout + `Crop` White Handles + `Morph` | `photo_bg` → `!!cutout_mask` → `title_copy` | `1.10 s` `byObject` | Title shifts right-aligned; mask anchor mirrors | Dragging black crop frame instead of white image handle |
| 2 | **Bento Grid Card Explosion** | Asymmetric 6-Card Grid + `!!` Scale + Dimmed Siblings | `bg` → `!!bento_1..6` → `!!detail_copy` | `0.85 s` `byObject` | Mirror grid column order R→L | Unmatched `!!bento_X` duplicates on same slide |
| 3 | **3D Flip Midpoint Swap** | `<a:scene3d>` + `Y=90°` Knife-Edge + `After 00:00` | `shadow` → `!!card_front` (`Y=0→90°`) / `!!card_back` (`270→0°`) | `0.40 s` + `0.45 s` auto | Back face content right-aligned, never mirrored! | Rotating single box `0→180°` yields backwards text |
| 4 | **Exploded 3D Layer Stack** | Isometric `Top Up` + `Depth 12–36 pt` + Callout Slide-In | `shadow` → `!!layer_1..4` → `!!spec_1..4` | `1.15 s` `byObject` | Callouts enter from off-canvas **left** | Grouping 2D text onto a `.glb` model strips 3D |
| 5 | **3-Layer Differential Parallax** | BG `1.05×` + Mid `1.20×` + FG Blurred Leaf `1.50×` + `Morph` | `!!bg_far` → `!!mid_subject` → `!!fg_leaf` | `1.20 s` `byObject` | Pan direction reverses R→L | All layers shifted same distance = flat pan |
| 6 | **Liquid Glass Lens Glide** | Specular Rim + `15–30%` Fill + Inner Picture Offset + `Morph` | `mesh_bg` → `!!kpi_track` → `!!glass_lens` | `0.80 s` `byObject` | Lens sweeps right→left across milestones | Moving crop frame instead of shifting inner fill |
| 7 | **Split-Screen Contrast Shift** | `50/50` → `22/78` Dual Panels + Content Cross-Fade | `!!panel_problem` + `!!panel_solution` | `0.90 s` `byObject` | Problem anchors right (`22%`), Solution expands left | Clipped narrow text box during `22%` squeeze |
| 8 | **5-Node 3D Ellipse Orbit** | Parametric Oval + Z-Split Front/Back Arc + `Morph` | `!!orbit_back` → `!!orbit_center` → `!!orbit_front` + `!!node_1..5` | `0.90 s` `byObject` | Rotate **counter-clockwise** for RTL reading flow | Skipping Z-order swap breaks front/back occlusion |
| 9 | **Counterweight KPI Gauge Sweep** | Partial Ring + Pivot Group + `Morph` Rotation + Fade Value | `track_ring` → `!!needle_pivot` (invisible counterweight!) | `1.00 s` `byObject` | Mirror `0%→100%` arc if localized gauge expects R→L | Missing counterweight makes needle wobble off center |
| 10 | **3D Glass Liquid Tube Rise** | Glass Gradient Shell + Independent Meniscus + Floor Glow | `floor_glow` → `back_wall` → `!!liq_body` → `!!liq_cap` → `front_rim` | `1.15 s` `byObject` | Labels placed left of tubes / right-aligned headers | Grouping `!!liq_body`+`!!liq_cap` squashes ellipse |
| 11 | **Accordion Folder Spine Slide** | `Merge Shapes > Union` Ears + Stepped Left/Right Docks | `bg` → `!!folder_1` → `!!folder_2` → `!!folder_3` → `!!folder_4` | `0.85 s` `byObject` | Active spine docks on **right** edge, pulls left | Deleting inactive tab instead of tucking off-stage |
| 12 | **Interlocking Z-Order Drawer** | Cutout Facade Wall + Inner Seam Shadow + Pull Pill | `!!hero_anchor` → `seam_shadow` → `!!drawer_panel` → `!!facade_wall` | `0.70 s` `byObject` | Drawer emerges leftward from hero's left seam | Leaving drawer *above* facade wall ruins pocket |
| 13 | **Newspaper Macro Camera Zoom** | Multi-Column Spread + `70%` Dimmed Siblings + Crop Zoom | `!!spread_bg` → `!!article_hero` → `!!hl_pill` | `1.25 s` `byObject` | Start zoom on top-right Arabic column | Low-DPI text raster blurs when zoomed `200%` |
| 14 | **Panoramic Off-Canvas Camera** | Wide Strip (`2–3×` W) + Staggered Card Speeds + `Morph` | `!!pano_strip` → `!!beat_1..4` → `!!track_dot` | `1.10 s` `byObject` | Track advances right→left across milestones | Exceeding `3×` canvas width makes panning dizzy |
| 15 | **Quad-Hub Zoom + Dual Trigger** | `80%` Transp. Quadrants + Hidden `Slide Zoom` + `90%` Press | `zoom_cards` → `hub_ring` → `quadrant_btns` | `0.70 s` zoom + `0.20 s` press | Mirror quadrant order clockwise from top-right | Forgetting `Return to Zoom` strands presenter |
| 16 | **Click-Proof Video BG + Section Zoom** | `4s 1080p` Loop + `100%` Transp. Blocker Rect + `After 00:00` | `video_loop` → `blocker_rect` → `section_zoom` | `1.50 s` `Flip`/Morph | Mirror zoom pill stack right→left | Audience click pauses looping video unintentionally |
| 17 | **Liquid-Wave Sidebar (`Edit Points`)** | Same-Vertex Bezier Curve + Active Dot + Panel Swap | `bg` → `!!wave_rail` → `!!wave_dot` → `!!icon_1..4` | `0.75 s` `byObject` | Dock rail flush along **right** slide edge | Adding/deleting vertex points breaks Morph curve |
| 18 | **3D Moon/Planet Z-Order Text** | Outlined Display Text + `.glb`/Sphere + Front/Back Swap | `space_bg` → `!!text_back` → `!!planet` → `!!text_front` | `1.20 s` `byObject` | Use `byObject` (never `byChar`!) on Arabic titles | Placing scrim rectangle over `.glb` kills PBR sheen |
| 19 | **Shrinking-Circle KPI Focus** | Oversized Circle (`>100%` canvas) → Snaps to KPI + `Morph` | `bg_slide` → `kpi_target` → `!!focus_ring` | `0.85 s` `byObject` | Align callout badge left of highlighted KPI | Leaving stroke outline too thin hides shrink cue |
| 20 | **Hover-Pill Mouse-Over Nav** | `Blur=50` BG + Frosted Pill + `Mouse Over` Slide Reset | `blur_bg` → `reset_backdrop` → `!!active_pill` | `0.75 s` `byObject` | Right-to-left tab order; **NO `byChar` in AR!** | Missing backdrop reset traps active tab state |

*Verified source anchors:* `[MoidpS7oop0]`, `[NZWyn-APYRU]`, `[aQlTPUvVH5E]`, `[QZq3iaq7Q_8]`, `[RN3SQIMPmu4]`, `[R7OEfXxjd_0]`, `[cpJHJoen1uQ]`, `[T3gf6MlkcbE]`, `[Uxv3HTHG1JQ]`, `[0eas9rkqFC0]`, `[d3M4vx-iFkM]`, `[rd6IIUy_mUI]`, `[RJDpRUKwaNo]`.

---

## 2. All 16 `scene_composer.py` Executable Scene Blueprints

| # | Exact Scene ID | Slides | Primary Motion & XML Contract | Brand DNA Hook | RTL Mirror Behavior |
| :-: | :--- | :---: | :--- | :--- | :--- |
| 1 | `cinematic_title_cutout` | 2 | Cutout hero mask → zoom-in `byObject` Morph | Primary banner + `geometry_hints` radius | Title right-aligned, hero cutout left |
| 2 | `panoramic_morph_timeline` | 2 | Off-canvas camera track shifting milestone strip | Tinted lane + primary stroke line | Milestones flow right→left |
| 3 | `bento_morph_drilldown` | 2 | 6-card Bento → 1 card expands, 5 dim | Hue-tinted `8%` cards + `14%` border | Columns reversed right→left |
| 4 | `3d_perspective_flip` | 2 | `<a:scene3d>` + `<a:sp3d>` tilt showcase → flip | Primary solid card + bevel depth | Copy `rtl="1"` right-aligned |
| 5 | `3d_exploded_layers` | 2 | Stacked 3D layers → vertical explosion + specs | Layered primary/secondary/accent ramp | Callouts anchored left side |
| 6 | `parallax_depth_scroll` | 2 | 3-layer differential scale (`bg`/`mid`/`fg`) | Hue-tinted depth planes | Parallax shifts right→left |
| 7 | `liquid_glass_lens` | 2 | Frosted glass lens gliding across KPI track | Translucent brand tint + specular edge | Lens glides right→left |
| 8 | `split_before_after` | 2 | `50/50` → `22/78` contrast reveal | Neutral slate vs brand accent hero | Problem `22%` right, Solution `78%` left |
| 9 | `radial_orbit_carousel` | 2 | 5-node 3D ellipse orbit spotlight rotation | Active node accent + muted rear nodes | Active index advances CCW |
| 10 | `counterweight_kpi_gauges` | 2 | Segmented gauge + counterweight needle sweep | Brand ramp + colorblind-safe status | Labels mirrored R→L |
| 11 | `3d_glass_liquid_tubes` | 2 | Translucent cylinders + rising liquid columns | Primary/secondary/accent liquid gradients | Column labels R→L |
| 12 | `accordion_workspace_tabs` | 2 | Full-height spines sliding open active panel | Stacked brand tint spines | Spine rail docked on right edge |
| 13 | `interlocking_drawers` | 2 | Z-order masked drawers sliding out of anchor | Anchor dark/primary + crisp drawer | Drawer slides leftward |
| 14 | `newspaper_macro_zoom` | 2 | Multi-column editorial spread → hero zoom | Editorial muted bg + accent highlight | Top-right column prioritized |
| 15 | `scqa_executive_decision` | 1–2 | Action Title + native chart + recommendation | Zero stock Office blue; WCAG `>=4.5:1` | Chart & summary card mirrored |
| 16 | `interactive_hub_closing` | 1 | Multi-tile navigation hub + crisp CTA | Brand banner + clear contrast tiles | Tile grid reads R→L |

---

## 3. Twelve Presentation Delivery & Stage Craft Playbooks

1. **5-Second Silence Launch:** Square stance, silent eye contact `5+ s`, deliver memorized `<= 25`-word hook *before* self-intro.
2. **5 Hook Archetypes:** Question, Provocative Stat, Shocking Visual, Controlled Silence, 20-second Micro-Story.
3. **SCQA + Pyramid Principle** (`[CY1Y367KEko]`, `[Qe00Ldpq8wA]`): Lead with Answer/Recommendation first, group `3` MECE pillars beneath.
4. **Consulting Action Titles** (`[ZXslsi3jK6Y]`, `[cAORw6XkjS4]`, `[5zw5HWXGFAE]`): Every title states the *"so-what"* insight (`18–24 pt` bold, max 2 lines).
5. **Dot-Dash Storyboard Discipline** (`[Qv3mrOtFMzM]`, `[MbwFt8wWilU]`): Write all Action Titles sequentially on paper — verify narrative flows cleanly with zero slide graphics.
6. **Live vs Pre-Read Word Budget:** Live spoken = `5×5` visual anchors (`<= 30` words); Silent pre-read = concise self-contained Action Titles + annotated charts.
7. **Vocal Pacing & Micro-Pauses:** Drop pitch slightly at key conclusions; embed `[PAUSE 2s]` cues right after chart reveals.
8. **Stage Fright Reset (`[_me4DPQjwXw]`):** Memorize **only** Opening Hook + 5 subtopic anchors (never full script!); ground breath before pressing `F5`.
9. **Handling Skeptics & Q&A:** Press `B` (black screen) for intense questions; jump invisibly to appendix slides via `<N> + Enter`.
10. **Live Demo Checkpoints:** Pre-record backup MP4 inside deck; verify `Return to Zoom` and click-proof overlay before stepping on stage.
11. **Presenter View & Screen-Share Safety:** Test `Alt + F5`; on Zoom/Teams share *only* the Slide Show window, never Presenter View notes!
12. **Speaker Coach & ARCS Rehearsal (`[JSdaLD77bts]`):** Rehearse aloud (`Rehearse Timings` → uncheck `Use Timings` before live talk!); run Speaker Coach for filler words (`um`/`ah`), pacing, and pitch variation (`EXP-046`).


---

## 4. `v8.3` Permanent Quality Laws (Learned from Production Decks)

1. **Complete Sequence Traversal Law (`check_morph_sequence_completeness`):**
   - Whenever a Morph sequence introduces a multi-node sibling family (`!!orbit_`, `!!lens_`, `!!tab_`, `!!drawer_`, `!!acc_`, `!!card_` with `>= 3` siblings), include **one Morph slide per sibling** so *every* item is traversed (e.g., 5 grants -> 5 orbit slides, 4 quarters -> 4 lens slides, 3 tracks -> 3 accordion slides, 4 drawer tabs -> 4 drawer slides).
   - Never showcase a 5-item carousel or 4-drawer hub and stop halfway unless every omitted item has an explicit `ppaction://hlinksldjump` hyperlink.
2. **Run-Level `lang="en-US"` vs `"ar-SA"` BiDi Rule:**
   - Mixed Latin acronyms, negative/hyphenated codes (`TRK-A`, `P01-P12`, `G1-G5`, `$242,000`), or equations inside a `lang="ar-SA"` run can still visually flip inside PowerPoint even when `rtl="0"`! Split mixed paragraphs into separate runs: **`lang="en-US"`** for ASCII/digits/formulas/codes and **`lang="ar-SA"`** for Arabic prose.
3. **Chart Axis Arabic Parentheses Guard (`check_chart_bidi_parentheses`):**
   - Never mix Arabic text with ASCII parentheses `(...)` inside `<c:cat>/<c:pt><c:v>` chart axis category labels — PowerPoint renders them flipped as `((`. Replace with **` · `** or **` — `** (e.g., `"الربع الأول · ش1–3"`, `"أساسي · 100%"`).
4. **Symbolic Parametric Financial Storytelling:**
   - When exact unit prices, cohort sizes, or donor assumptions are not finalized, define clear symbolic variables (`R`, `N`, `K`, `H`, `C_tr`, `C_log`, `α`, `F`, `p`), display the governing equations (`B_cohort = R × N`, `Cost_cohort = H·C_tr + N·C_log`, `K_BE = ⌈F / CM_cohort⌉`), walk through **one concrete worked example**, and attach an **`R × N` 2-way sensitivity matrix**.
