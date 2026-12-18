# Master Creative Brief & Motion Choreography Interview

Reference guide for **`power-skills-studio-orchestrator`**. Conduct this structured intake **in the user's own language** before invoking specialist skills.

---

## 1. Round 1 — Compact Studio Intake (6 Questions)

Send all 6 questions together in **one clean, scannable message**. Keep each question concise, offer concrete options, and clearly mark one **`(Recommended)`** default so users can reply in seconds (e.g., *"1B, 2 default, 3C, 4 #0F766E, 5 Morph 1.2s, 6 PPTX + GIF"*).

```markdown
Before I start building, let's lock the creative and technical direction (reply with short choices, or say **"use recommended defaults"** to fast-track):

1. **Goal & Audience:** What are we building, who is it for, and what is the desired outcome?
   - Options: Board/Executive Deck · Client Proposal · 3D Motion Showcase · Interactive Hub/Quiz/Game · Power BI Dashboard · Excel Workbook · Formal Report/Workshop
   - *(Recommended: state best guess from the user's request)*

2. **Language, Script & Locale:** Which output language, script direction (LTR / RTL / CJK / Indic / BiDi), numeral style, date/currency format, and fiscal year start should I use?
   - *(Recommended: match your prompt language, Western digits `0-9`, ISO/local date format, Jan FY start)*

3. **Visual Aesthetic & Surface Style:** Choose one signature art direction:
   - **A.** Editorial Swiss Print (crisp grid, high-contrast typography, light paper canvas)
   - **B.** Consulting Gray-plus-One-Accent (clean executive white/neutral canvas + 1 focal accent)
   - **C.** Vibrant Studio Color-Wash (bold full-bleed color chapters, editorial hero motion)
   - **D.** Soft-UI Neumorphism (`#ECEFF1` dual opposite outer/inner shadows)
   - **E.** Frosted Glassmorphism (`Slide background fill` + blur + subtle specular edge)
   - **F.** Architectural Warm-Minimal (stone/sand/charcoal refined palette)
   - **G.** Intentional Dark Obsidian (rich dark surface, warm/metallic accent — never neon borders)
   - *(Recommended: B for executive/BI, C for showcases, A for reports/academic)*

4. **Color Palette & Typography:** Do you have exact brand hex codes and font families to lock?
   - *(Recommended: curated accessible WCAG AA `>= 4.5:1` palette + script-safe font pairing for your chosen language)*

5. **Layout, Motion & 3D Choreography:** Aspect ratio / page size (`16:9`, `16:10`, `4:3`, `1280×720`, `A4`) and motion preference?
   - Static / Print-ready · Subtle Editorial Morph · Full 3D Motion Showcase (orbit, gauges, flip cards, glass tubes) · Parallax / Infinite Zoom · Click-triggered Drawers
   - *(If animated, specify any preferred **Entry → Move → Rotate/Flip → Return** behavior, duration, and easing — Recommended: `byObject` Morph, `1.0–1.4s`, Smooth Start/End)*

6. **Interactivity, Data & Deliverables:** Source files/data available, interactive features needed (Zoom hubs, quizzes, spinning wheels, Power BI bookmarks/RLS, Excel macros), and final output format(s)?
   - Formats: `.pptx` · Looping `.gif` · Keyframe `.png` · `.pbip`/`.pbix` plan · `.xlsx`/`.xlsm` · `.md` report
```

---

## 2. Round 2 — Conditional Deep-Dive Banks (Max 3 Questions)

Trigger **only** the single block that matches unresolved details from Round 1:

### A. Motion & 3D Choreography Spec Sheet
1. **Per-Slide Choreography:** For each hero sequence, confirm:
   - **Entry state:** off-canvas left/right/bottom, scaled down, inset shadow, or folded spine?
   - **Active move:** slide-out drawer, Bezier wave glide, 3D ellipse orbit, needle sweep, liquid fill, or Zoom pan?
   - **Rotation / Depth:** flat 2D, isometric tilt, `<a:scene3d>` X/Y card flip, or `.glb` Turntable?
   - **Return / Reset:** stay open, retract to collapsed rail, return to hub, or loop seamlessly?
2. **Timing & Playback:** Auto-advance (`advTm="1200..1800"` for kiosks/GIFs) or click-to-advance for live presenting? Waterfall stagger delay (`0.1–0.2s`)?
3. **Export Specs:** Need automated PowerPoint COM export to hero PNGs (`1920×1080`) or two-pass palette looping GIFs (`800px`, `12 fps`, `< 2.5 MB`)?

### B. Power BI / Data Engineering Spec Sheet
1. **Source & Storage Mode:** CSV/Excel folder, SQL, API, or Fabric? Import, DirectQuery, or Composite?
2. **Grain & Key Measures:** Exact fact table grain (one row per what?), core KPIs, Time Intelligence (`YTD`/`YoY`/`MoM`/rolling), and role-playing date columns?
3. **UX & Governance:** Need `1280×720` custom background, collapsible Bookmark slicer drawer, Field Parameters, Row-Level Security (RLS), or `PBIP/TMDL` Git-ready structure?

### C. Executive Report, Audit & Workshop Spec Sheet
1. **Framework:** McKinsey `SCQA`, `5C` Internal Audit (`IIA 2400`), Scientific/Academic (`IMRaD` + APA/IEEE), or Post-Workshop Summary?
2. **Tone & Citations:** Formal boardroom, regulatory neutral, academic rigorous, or persuasive narrative (`Plot → Twist → Ending`)? Citation style required?
3. **Facilitation Constraints:** If workshop — total duration (`15 min` micro / `2 hr` OKR / full day), attendee count, remote/hybrid/in-person, and required handout package?

### D. Multilingual / Dual-Language Spec Sheet
1. **Single vs. Bilingual Deck:** Monolingual output, side-by-side bilingual layout, or separate mirrored LTR/RTL files?
2. **Localized UI Hints:** Does the user's PowerPoint / Power BI / Excel interface run in a non-English language (so we should show localized menu names alongside canonical English paths)?
3. **Regional Conventions:** Eastern vs. Western numerals, dual calendar requirement, and localized currency formatting?

---

## 3. Curated Studio Aesthetic Presets (Non-Generic, Anti-AI-Slop)

| Preset | Canvas | Surface | Primary | Focal Accent | Text | Best For |
| --- | --- | --- | --- | --- | --- | --- |
| **Editorial Swiss Print** | `#FAF9F6` | `#FFFFFF` | `#18181B` | `#C2410C` | `#18181B` | Research decks, executive narratives, academic reviews |
| **Consulting Gray + Accent** | `#FFFFFF` | `#F4F5F7` | `#1E293B` | `#0F766E` | `#0F172A` | Boardroom SCQA decks, Power BI executive pages, Excel dashboards |
| **Studio Color-Wash** | `#D8256A` → `#FAD05A` → `#0F766E` | `#FFFFFF` | `#111827` | `#FAD05A` | `#FFFFFF` / `#111827` | Live Morph showcases, liquid sidebars, accordion tabs |
| **Soft-UI Neumorphism** | `#ECEFF1` | `#ECEFF1` | `#37474F` | `#0284C7` | `#1E293B` | Product feature cards, tactile toggles, modern KPI panels |
| **Architectural Warm Minimal** | `#F5F2EB` | `#EAE4D7` | `#2C2A29` | `#9A5B32` | `#2C2A29` | Real estate, luxury, strategy, keynote storytelling |
| **Refined Obsidian (Explicit Only)** | `#141619` | `#1F2329` | `#F4F4F5` | `#D4AF37` | `#F8FAFC` | Hardware launches, evening keynotes (no neon glow borders!) |

---

## 4. Locked Pre-Build Confirmation Brief Template

Fill every line before calling specialist skills. When Fast-Track is invoked, emit this filled block once and immediately proceed.

```markdown
### Confirmed Creative & Technical Brief
- **Deliverable & Audience:** [artifact type, target audience, primary goal]
- **Language / Script / Locale:** [language · LTR/RTL/CJK/Indic · numerals · date/currency · FY start]
- **Visual Aesthetic:** [named preset or custom direction]
- **Color Tokens:** Canvas `#______` · Surface `#______` · Primary `#______` · Accent `#______` · Text `#______` (WCAG AA checked)
- **Typography:** Display `[font]` · Body `[font]` · OOXML Slots: `latin`=`[font]`, `ea`=`[font]`, `cs`=`[font]`
- **Layout & Density:** [aspect ratio/canvas · column grid · sidebar edge · max words/KPIs]
- **Motion / 3D Choreography:** [technique · entry → move → rotate/flip → return · duration · easing · advTm/click]
- **Interactivity / Data / Constraints:** [triggers · bookmarks · data grain · print/macro rules]
- **Outputs & Verification:** [files to generate + exact verification checks]
- **Routed Skill Sequence:**
  1. `[skill-name-1]` — [scope, inherits locked brief]
  2. `[skill-name-2]` — [scope, inherits locked brief]
```

---

## 5. Downstream Handoff Instruction

When invoking any specialist skill after brief approval, attach the Confirmed Brief and state:
> *"The Master Creative & Technical Brief is confirmed above. Skip duplicate discovery questions already answered here; ask only if a strictly missing technical parameter blocks your step, and enforce your Craft & Verification Gate."*
