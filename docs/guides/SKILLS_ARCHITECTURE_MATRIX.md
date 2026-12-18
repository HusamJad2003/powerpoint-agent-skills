# 17-Skill PowerPoint Architecture Matrix

Complete map of all **17 standalone PowerPoint AI Agent Skills** — **`1` Master Studio Orchestrator + `16` Granular `ppt-*` Specialist Skills** across **4 PowerPoint domains** — connecting every presentation deliverable to the right intake brief, script/locale adaptation, and execution workflow.

> **Universal Protocol:** Every skill follows [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md): **works natively in any human language** (LTR / RTL / CJK / Indic / BiDi), runs a **mandatory 2-round max interactive discovery interview** before building (with a fast-track *"use recommended defaults"* option), and enforces an **Anti-AI-Slop Craft & Verification Gate**.

---

## 1. Architecture Overview (1 Orchestrator + 4 PowerPoint Domains · 17 Standalone Skills)

```mermaid
flowchart TB
    ORCH["Skill #17: powerpoint-studio-orchestrator<br/>Master Creative Brief · Any-Language Intake · Motion Choreography"]
    PROTO["Universal Multilingual, Intake & Craft Protocol"]
    D1["Domain 1: Core Design & Craft (6 Skills)"]
    D2["Domain 2: 3D Motion Graphics & Animations (5 Skills)"]
    D3["Domain 3: Interactive Decks & Games (3 Skills)"]
    D4["Domain 4: AI & Code Automation (2 Skills)"]

    ORCH --- PROTO
    ORCH --> D1
    ORCH --> D2
    ORCH --> D3
    ORCH --> D4
```

---

## 2. Works in Any Language + Interactive Design & Motion Discovery

| Pillar | What Every Skill Guarantees |
| :--- | :--- |
| **Any-Language Execution** | Interviews, responds, and builds natively in **any language** (Latin, European, Cyrillic, Greek, Arabic, Hebrew, Persian, Urdu, Chinese, Japanese, Korean, Indic, Thai). Handles native RTL (`rtl="1"`, `algn="r"`, mirrored layouts), `<a:cs>`/`<a:ea>` font slots, BiDi isolation, locale dates/currencies, and safe Morph modes (never `byChar` on cursive/Indic scripts). |
| **Interactive Discovery Interview** | Asks **5–6 crisp, PowerPoint-tailored questions** (visual aesthetic, color tokens, typography, language/script, layout, exact Entry -> Move -> Rotate/Flip -> Return motion physics, interactivity, deliverables) with smart recommended defaults and a Pre-Build Confirmation Brief. Say **"use recommended defaults"** to fast-track. |
| **Master Orchestration** | Broad or multi-skill deck requests enter through **`powerpoint-studio-orchestrator`**, which locks **one** Creative & Technical Brief and passes it cleanly downstream so specialist skills never re-ask duplicate questions. |
| **Anti-AI-Slop Craft Gate** | Bans generic dark-navy neon-border bullet cards; mandates studio art direction, mechanical motion integrity, and artifact verification (OOXML/PNG inspection, GIF frame delta, ZIP validity, `!!` uniqueness, RTL check). |

---

## 3. Master Studio Orchestrator (`1 Flagship Skill`)

| # | Skill Name (`skills/<name>/`) | Core Capability | Real-World Tasks / Use When |
| :-: | :--- | :--- | :--- |
| **17** | [`powerpoint-studio-orchestrator`](../../skills/powerpoint-studio-orchestrator/SKILL.md) | 2-round agency Creative Brief interview, global script/typography matrix, Entry -> Move -> Rotate -> Return motion choreography, locked brief handoff across all 16 `ppt-*` specialists | Broad requests, multi-skill presentations, bespoke brand/motion/language direction from scratch |

---

## 4. Full 16-Skill Specialist Directory & Task Mapping

### Domain 1 — Core Design & Craft (`6 Skills`)
| # | Skill Name (`skills/<name>/`) | Core Capability | Real-World Tasks / Use When |
| :-: | :--- | :--- | :--- |
| **1** | [`ppt-ribbon-buttons-and-shortcuts`](../../skills/ppt-ribbon-buttons-and-shortcuts/SKILL.md) | Complete Ribbon button paths, Selection/Format/Animation panes, Eyedropper, Align/Distribute & 42+ shortcuts | Fast navigation, exact click paths, keyboard productivity |
| **2** | [`ppt-slide-master-and-brand-themes`](../../skills/ppt-slide-master-and-brand-themes/SKILL.md) | Slide Master architecture, 6-accent brand palettes, theme fonts (incl. `latin`/`ea`/`cs` slots), custom placeholders, dynamic rebranding | Corporate templates, locking logos/headers, rebranding decks in 1 click |
| **3** | [`ppt-consulting-slides-and-scqa`](../../skills/ppt-consulting-slides-and-scqa/SKILL.md) | McKinsey SCQA / Pyramid Principle, MECE, Dot-Dash storylining, Action Titles, Bullet Dimming | Board decks, strategy proposals, executive briefings |
| **4** | [`ppt-merge-shapes-and-image-masking`](../../skills/ppt-merge-shapes-and-image-masking/SKILL.md) | Merge Shapes (`Union`, `Combine`, `Fragment`, `Intersect`, `Subtract`), Text Masking, custom image placeholders | Cutout titles, geometric hero crops, custom icon masks |
| **5** | [`ppt-glassmorphism-neumorphism-and-lighting`](../../skills/ppt-glassmorphism-neumorphism-and-lighting/SKILL.md) | Glassmorphism (`Slide background fill` + blur), Frosty Edge, `#ECEFF1` dual-shadow Neumorphism (Elevated <-> Inset), hanging pendulum cards with reflections | Modern hero slides, tactile soft-UI panels, frosted overlays |
| **6** | [`ppt-data-charts-and-infographics`](../../skills/ppt-data-charts-and-infographics/SKILL.md) | Highlighted consulting charts, segmented ratio gauges with counterweight needle pivot, 3D glass liquid tubes, 270° donut counters, infographics | Clean KPI visuals, animated gauge & liquid-fill metrics |

### Domain 2 — 3D Motion Graphics & Animations (`5 Skills`)
| # | Skill Name (`skills/<name>/`) | Core Capability | Real-World Tasks / Use When |
| :-: | :--- | :--- | :--- |
| **7** | [`ppt-simple-3d-motion-graphics`](../../skills/ppt-simple-3d-motion-graphics/SKILL.md) | `.glb`/`.fbx` 3D Models, 5 native 3D animations, isometric glowing pedestals, 3D glass liquid tubes, editorial front/back flip cards | Product showcases, floating 3D cards, 3D liquid charts without Blender |
| **8** | [`ppt-morph-transition-mastery`](../../skills/ppt-morph-transition-mastery/SKILL.md) | Morph choreography (`A -> B -> C`), `!!` object-matching rule, liquid-wave sidebar (`Edit Points`), accordion folder tabs, Z-order sliding drawers | Smooth editorial navigation, move-out & return mechanics, flipping cards |
| **9** | [`ppt-parallax-and-infinite-zoom`](../../skills/ppt-parallax-and-infinite-zoom/SKILL.md) | Mountain cutout title reveals, 3-layer Parallax, Split-Crop title motion, Earth-to-clouds-to-postcard Infinite Zoom chains | High-impact opening sequences, cinematic storytelling |
| **10** | [`ppt-motion-paths-and-looping-animations`](../../skills/ppt-motion-paths-and-looping-animations/SKILL.md) | 3D perspective orbiting agenda ring math, rolling-wheel road journeys, bouncy Motion Paths, waterfall delays, Audio Bookmark loops | Orbiting carousels, choreographed UI cards, ambient looping lobby slides |
| **11** | [`ppt-3d-showcase-deck-generator`](../../skills/ppt-3d-showcase-deck-generator/SKILL.md) | End-to-end Python generator (`scripts/generate_showcase_deck.py`) building the 22-slide animated showcase deck with 13 `p159:morph` transitions & 8 live GIFs | Programmatic animated showcase decks & live motion previews |

### Domain 3 — Interactive Decks & Games (`3 Skills`)
| # | Skill Name (`skills/<name>/`) | Core Capability | Real-World Tasks / Use When |
| :-: | :--- | :--- | :--- |
| **12** | [`ppt-slide-zoom-and-website-navigation`](../../skills/ppt-slide-zoom-and-website-navigation/SKILL.md) | Summary/Section/Slide Zoom hubs, collapsible website-style sidebar (LTR/RTL mirrored), invisible action buttons, ScreenTips, hover zoom | Non-linear Q&A dashboards, interactive kiosks, app-like decks |
| **13** | [`ppt-interactive-quizzes-and-assessment`](../../skills/ppt-interactive-quizzes-and-assessment/SKILL.md) | Trigger color feedback, hidden feedback slides (`Last Slide Viewed`), leaderboards, click-to-reveal guessing games | Live training assessments, self-guided branching quizzes |
| **14** | [`ppt-spinning-wheel-and-3d-games`](../../skills/ppt-spinning-wheel-and-3d-games/SKILL.md) | DIY Pie-Chart Spin Wheel, 8-slice spinning navigation menu, rotating interactive cards, 3D dice, interactive spin wheels | Classroom/workshop icebreakers, fair random participant pickers |

### Domain 4 — AI & Code Automation (`2 Skills`)
| # | Skill Name (`skills/<name>/`) | Core Capability | Real-World Tasks / Use When |
| :-: | :--- | :--- | :--- |
| **15** | [`ppt-ai-presentation-pipelines`](../../skills/ppt-ai-presentation-pipelines/SKILL.md) | Deep Research + LLM + Gamma, Copilot, ChatGPT + ClassPoint, Claude HTML Slides, Canva, Kimi, PopAI, Napkin AI | Drafting structured decks fast, turning prose into editable slide diagrams |
| **16** | [`ppt-python-ooxml-and-vba-automation`](../../skills/ppt-python-ooxml-and-vba-automation/SKILL.md) | `python-pptx`, raw OOXML Morph/3D injection, native RTL/CJK/Indic shaping (`rtl="1"`, `lang`, font slots), batch VBA macros, agent-skill patterns | Recurring automated reporting decks, batch export & styling |

---

## 5. Top 4 PowerPoint End-to-End Workflows (Starting from Skill #17)

### Workflow A — Executive Consulting Presentation
0. Lock audience, language/script, palette, typography, and brief with **`powerpoint-studio-orchestrator`**.
1. Outline the storyline with **`ppt-consulting-slides-and-scqa`** (SCQA, Pyramid Principle, Action Titles).
2. Lock brand palette, fonts & placeholders with **`ppt-slide-master-and-brand-themes`**.
3. Build visual polish & charts with **`ppt-glassmorphism-neumorphism-and-lighting`** + **`ppt-data-charts-and-infographics`**.
4. Optionally draft initial copy via **`ppt-ai-presentation-pipelines`** or generate programmatically via **`ppt-python-ooxml-and-vba-automation`**.

### Workflow B — Cinematic 3D Motion Graphics Showcase
0. Lock motion choreography (Entry -> Move -> Rotate/Flip -> Return, timing, easing, language/script) with **`powerpoint-studio-orchestrator`**.
1. Layer hero depth & 3D motion via **`ppt-simple-3d-motion-graphics`**, **`ppt-morph-transition-mastery`**, **`ppt-parallax-and-infinite-zoom`**, and **`ppt-motion-paths-and-looping-animations`**.
2. Cut custom silhouettes, photo masks, and lighting via **`ppt-merge-shapes-and-image-masking`** + **`ppt-glassmorphism-neumorphism-and-lighting`**.
3. Generate the 22-slide animated showcase deck and inspect the 8 live GIF demos via **`ppt-3d-showcase-deck-generator`** (see [`3D_MOTION_GRAPHICS_AND_RESULTS.md`](3D_MOTION_GRAPHICS_AND_RESULTS.md)).

### Workflow C — Interactive App-Style Deck, Quiz or Classroom Game
0. Lock audience, device/kiosk setup, language/script, and theme with **`powerpoint-studio-orchestrator`**.
1. Build hub navigation & collapsible sidebar via **`ppt-slide-zoom-and-website-navigation`** (mirrored for RTL when needed).
2. Wire trigger-based feedback, hidden slides, and branching via **`ppt-interactive-quizzes-and-assessment`**.
3. Add fair pie-chart spin wheels, 8-slice menus, flip cards, or 3D dice via **`ppt-spinning-wheel-and-3d-games`**.

### Workflow D — Automated Multilingual Deck Pipeline (Code + OOXML)
0. Lock script slots (`latin`/`ea`/`cs`), RTL/LTR rules, palette, and output formats with **`powerpoint-studio-orchestrator`**.
1. Structure narrative outlines or diagram drafts with **`ppt-ai-presentation-pipelines`**.
2. Build reusable `.pptx` generators, raw `<p159:morph>` / `<a:scene3d>` patches, and batch VBA macros via **`ppt-python-ooxml-and-vba-automation`**.
3. Verify exact Ribbon fallback instructions and final manual polish steps with **`ppt-ribbon-buttons-and-shortcuts`**.

---

## 6. Quick-Lookup Decision Table

| User Request | Primary Skill | Companion Skill |
| :--- | :--- | :--- |
| "Help me plan a full branded deck from scratch in my language" | `powerpoint-studio-orchestrator` | Routed `ppt-*` chain |
| "Where do I find Merge Shapes or Selection Pane and what are their exact click paths?" | `ppt-ribbon-buttons-and-shortcuts` | `ppt-merge-shapes-and-image-masking` |
| "Set up a reusable corporate Slide Master with multilingual fonts" | `ppt-slide-master-and-brand-themes` | `ppt-consulting-slides-and-scqa` |
| "Turn raw bullet points into a McKinsey board deck with Action Titles" | `ppt-consulting-slides-and-scqa` | `ppt-data-charts-and-infographics` |
| "Make sleek frosted glass or dual-shadow Neumorphic slides" | `ppt-glassmorphism-neumorphism-and-lighting` | `ppt-morph-transition-mastery` |
| "Build animated ratio gauges, 270° donuts, or 3D glass liquid tubes" | `ppt-data-charts-and-infographics` | `ppt-simple-3d-motion-graphics` |
| "Make a sleek 3D rotating showcase with smooth Morph transitions" | `ppt-simple-3d-motion-graphics` | `ppt-morph-transition-mastery` |
| "Create a mountain cutout parallax or infinite zoom opener" | `ppt-parallax-and-infinite-zoom` | `ppt-morph-transition-mastery` |
| "Build a 3D perspective orbiting carousel or seamless loop" | `ppt-motion-paths-and-looping-animations` | `ppt-3d-showcase-deck-generator` |
| "Build a spinning wheel quiz game for my class" | `ppt-spinning-wheel-and-3d-games` | `ppt-interactive-quizzes-and-assessment` |
| "Turn my linear deck into a clickable website-style Zoom hub" | `ppt-slide-zoom-and-website-navigation` | `ppt-morph-transition-mastery` |
| "Generate a polished animated deck automatically from Python" | `ppt-python-ooxml-and-vba-automation` | `ppt-3d-showcase-deck-generator` |
