# 29-Skill PowerPoint Architecture Matrix (`v8.2`)

Complete map of all **29 standalone PowerPoint AI Agent Skills** — **`1` Master Studio Orchestrator + `28` Granular `ppt-*` Specialist Skills** across **5 PowerPoint domains** — connecting every presentation deliverable to **Brand DNA extraction (`brand_dna.py`)**, **830 pure-PowerPoint ideas (`idea_bank.py`)**, **16 executable EN/RTL scenes (`scene_composer.py`)**, and **automated OOXML/XSD/RTL-Morph QA (`scripts/pptx_toolkit/`)**.

> **Universal Protocol:** Every skill follows [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md): **works natively in any human language** (LTR / RTL / CJK / Indic / BiDi), runs a **mandatory 2-round max interactive discovery interview** before building (with a fast-track *"use recommended defaults"* option), and enforces an **Anti-AI-Slop Craft & Verification Gate**.

---

## 1. Architecture Overview (1 Orchestrator + 5 PowerPoint Domains · 26 Standalone Skills)

```mermaid
flowchart TB
    ORCH["Skill #23: powerpoint-studio-orchestrator<br/>Master Creative Brief · Any-Language Intake · Motion Choreography"]
    PROTO["Universal Multilingual, Intake & Craft Protocol"]
    D1["Domain 1: Core Design & Craft (9 Skills)"]
    D2["Domain 2: 3D Motion, Typography & Multimedia (7 Skills)"]
    D3["Domain 3: Interactive Decks & Games (3 Skills)"]
    D4["Domain 4: AI, Linked Data & Code Automation (3 Skills)"]
    D5["Domain 5: Delivery, Strategy Decks & Mobile (3 Skills)"]

    ORCH --- PROTO
    ORCH --> D1
    ORCH --> D2
    ORCH --> D3
    ORCH --> D4
    ORCH --> D5
```

---

## 2. Works in Any Language + Interactive Design & Motion Discovery

| Pillar | What Every Skill Guarantees |
| :--- | :--- |
| **Any-Language Execution** | Interviews, responds, and builds natively in **any language** (Latin, European, Cyrillic, Greek, Arabic, Hebrew, Persian, Urdu, Chinese, Japanese, Korean, Indic, Thai). Handles native RTL (`rtl="1"`, `algn="r"`, mirrored layouts), `<a:cs>`/`<a:ea>` font slots, BiDi isolation, locale dates/currencies, and safe Morph modes (never `byChar` or `By letter` on cursive/Indic scripts). |
| **Interactive Discovery Interview** | Asks **5–6 crisp, PowerPoint-tailored questions** (visual aesthetic, color tokens, typography, language/script, layout, exact Entry -> Move -> Rotate/Flip -> Return motion physics, interactivity, deliverables) with smart recommended defaults and a Pre-Build Confirmation Brief. Say **"use recommended defaults"** to fast-track. |
| **Master Orchestration** | Broad or multi-skill deck requests enter through **`powerpoint-studio-orchestrator`**, which locks **one** Creative & Technical Brief and passes it cleanly downstream so specialist skills never re-ask duplicate questions. |
| **Anti-AI-Slop Craft Gate** | Bans generic dark-navy neon-border bullet cards; mandates studio art direction, mechanical motion integrity, and artifact verification (OOXML/PNG inspection, GIF frame delta, ZIP validity, `!!` uniqueness, RTL check). |

---

## 3. Master Studio Orchestrator (`1 Flagship Skill`)

| # | Skill Name (`skills/<name>/`) | Core Capability | Real-World Tasks / Use When |
| :-: | :--- | :--- | :--- |
| **23** | [`powerpoint-studio-orchestrator`](../../skills/powerpoint-studio-orchestrator/SKILL.md) | 2-round agency Creative Brief interview, global script/typography matrix, Entry -> Move -> Rotate -> Return motion choreography, locked brief handoff across all 25 `ppt-*` specialists | Broad requests, multi-skill presentations, bespoke brand/motion/language direction from scratch |

---

## 4. Full 25-Skill Specialist Directory & Task Mapping

### Domain 1 — Core Design & Craft (`9 Skills`)
| # | Skill Name (`skills/<name>/`) | Core Capability | Real-World Tasks / Use When |
| :-: | :--- | :--- | :--- |
| **1** | [`ppt-ribbon-buttons-and-shortcuts`](../../skills/ppt-ribbon-buttons-and-shortcuts/SKILL.md) | Complete Ribbon paths, panes, `Alt+4`/`F4`/`Replace Fonts`, 2010 `Merge Shapes` fix, `BrightSlide`/`Slideroom` notes & 48+ shortcuts | Fast navigation, exact click paths, keyboard productivity |
| **2** | [`ppt-slide-master-and-brand-themes`](../../skills/ppt-slide-master-and-brand-themes/SKILL.md) | Slide Master hierarchy, `Template OS`, 12-slot themes, multilingual font slots, Master-embedded motion, `1.5 cm`/12-col grids & custom placeholders | Corporate templates, locking logos/headers, rebranding decks in 1 click |
| **3** | [`ppt-consulting-slides-and-scqa`](../../skills/ppt-consulting-slides-and-scqa/SKILL.md) | McKinsey `SCQA`, empirical 1,000-slide benchmarks, Panel Slides, 3 Action Title rules, MECE, Dot-Dash & bullet dimming | Board decks, strategy proposals, executive briefings |
| **4** | [`ppt-merge-shapes-and-image-masking`](../../skills/ppt-merge-shapes-and-image-masking/SKILL.md) | All 5 `Merge Shapes` ops, text masking cutouts, `Rome` zoom-through, SVG `Convert to Shape`, photo compositing & custom image placeholders | Cutout titles, geometric hero crops, custom icon masks |
| **5** | [`ppt-glassmorphism-neumorphism-and-lighting`](../../skills/ppt-glassmorphism-neumorphism-and-lighting/SKILL.md) | Glassmorphism (`Slide background fill` + blur), frosted lens, `#ECEFF1`/`#E7E8ED` dual-shadow Neumorphism, `40 pt` Soft Edges glows & hanging cards | Modern hero slides, tactile soft-UI panels, frosted overlays |
| **6** | [`ppt-data-charts-and-infographics`](../../skills/ppt-data-charts-and-infographics/SKILL.md) | 100-icon waffle charts, 3D stepped ladders, `155°` spoke hubs, ratio gauges, 3D glass tubes, `270°` donuts & timelines | Clean KPI visuals, animated gauge & liquid-fill metrics |
| **24** | [`ppt-color-theory-and-palettes`](../../skills/ppt-color-theory-and-palettes/SKILL.md) | 60-30-10 balance, 6 harmonies, 10 light/editorial WCAG-verified palettes, Okabe-Ito/Viridis colorblind-safe ramps, logo k-means extraction & 12-slot `<a:clrScheme>` XML | Building accessible brand palettes, fixing low contrast & chart readability |
| **25** | [`ppt-typography-and-font-pairing`](../../skills/ppt-typography-and-font-pairing/SKILL.md) | 12 LTR/Arabic-RTL/CJK/Indic pairings, 4 modular `16:9` `pt` scales, leading/tracking/measure, embedding & `<a:latin>/<a:ea>/<a:cs>` XML (static editorial vs kinetic titles) | Crisp readable body & display type across scripts and devices |
| **26** | [`ppt-layout-grids-and-visual-hierarchy`](../../skills/ppt-layout-grids-and-visual-hierarchy/SKILL.md) | Exact `16:9` 12/6/4/3-col `cm`/`in` grids, Golden Ratio/Thirds, 8 Bento layouts, `>=30–40%` whitespace, 5 hierarchy levers, RTL-mirrored F/Z flow & 10-pt clutter audit | Structuring balanced editorial/Bento slides with zero clutter |

### Domain 2 — 3D Motion, Typography & Multimedia (`8 Skills`)
| # | Skill Name (`skills/<name>/`) | Core Capability | Real-World Tasks / Use When |
| :-: | :--- | :--- | :--- |
| **7** | [`ppt-simple-3d-motion-graphics`](../../skills/ppt-simple-3d-motion-graphics/SKILL.md) | `.glb`/`.fbx` models, Vectary 3D laptop + `7-Zip` glare fix, window doors, page flips, photo cubes, glowing pedestals & Turntable | Product showcases, floating 3D cards, 3D liquid charts without Blender |
| **8** | [`ppt-morph-transition-mastery`](../../skills/ppt-morph-transition-mastery/SKILL.md) | Morph choreography, `!!` matching, 6 mechanics, 5 archetypes, liquid-wave sidebar, accordion tabs, Z-order drawers & buffer slides | Smooth editorial navigation, move-out & return mechanics, flipping cards |
| **9** | [`ppt-parallax-and-infinite-zoom`](../../skills/ppt-parallax-and-infinite-zoom/SKILL.md) | Lazy/Sticky Scroll parallax, mountain cutouts, `5.0 s` differential scale, universal motion-path parallax, `13 pt` postcards & intro-video Infinite Zoom | High-impact opening sequences, cinematic storytelling |
| **10** | [`ppt-motion-paths-and-looping-animations`](../../skills/ppt-motion-paths-and-looping-animations/SKILL.md) | 3D perspective orbit ring math, rolling-wheel journeys, `Bounce End` paths, `0.1 s` vibration, `110%` Ken Burns & `Audio Bookmark` loops | Orbiting carousels, choreographed UI cards, ambient looping lobby slides |
| **11** | [`ppt-3d-showcase-deck-generator`](../../skills/ppt-3d-showcase-deck-generator/SKILL.md) | End-to-end Python generator (`scripts/generate_showcase_deck.py`) building the 22-slide animated showcase deck with 13 `p159:morph` transitions & 8 live GIFs | Programmatic animated showcase decks & live motion previews |
| **12** | [`ppt-creative-typography-and-kinetic-text`](../../skills/ppt-creative-typography-and-kinetic-text/SKILL.md) | Typewriter (`0.03 s`), Cyber `Swivel`, Neon Glow, Arcade flicker, Glitch fill+outline, multi-column kerning, Split-Crop & pencil-tip pivots | Motion-graphic cover slides, glowing intros, precision typography |
| **13** | [`ppt-multimedia-video-and-mp4-export`](../../skills/ppt-multimedia-video-and-mp4-export/SKILL.md) | Video-in-Text cutouts, letterbox intros, Video Trim, `Lordicon` GIFs, JPEG-to-PNG logos, `Ensure Fit` A4 resize & `MP4`/`PPSX` export | Video openers, narrated MP4 exports, clean transparent PNG assets |
| **29** | [`ppt-compound-scenes-and-choreography-bank`](../../skills/ppt-compound-scenes-and-choreography-bank/SKILL.md) | 20 compound transitions, 16 executable `scene_composer.py` blueprints, 12 delivery playbooks & `idea_bank.py --recommend` routing | Multi-slide cinematic choreography & non-repeating EN/RTL scene decks |

### Domain 3 — Interactive Decks & Games (`3 Skills`)
| # | Skill Name (`skills/<name>/`) | Core Capability | Real-World Tasks / Use When |
| :-: | :--- | :--- | :--- |
| **14** | [`ppt-slide-zoom-and-website-navigation`](../../skills/ppt-slide-zoom-and-website-navigation/SKILL.md) | Corkboard/gallery/carousel `Slide Zoom`, `7 pt` roadmap hubs, collapsible sidebars, kiosk dropdown menus & `Hover Zoom` | Non-linear Q&A dashboards, interactive kiosks, app-like decks |
| **15** | [`ppt-interactive-quizzes-and-assessment`](../../skills/ppt-interactive-quizzes-and-assessment/SKILL.md) | Trigger feedback, 4-door Zoom & Treasure Island games, `-100%` silhouette reveals, `Last Slide Viewed` branching & ClassPoint CSV leaderboards | Live training assessments, self-guided branching quizzes |
| **16** | [`ppt-spinning-wheel-and-3d-games`](../../skills/ppt-spinning-wheel-and-3d-games/SKILL.md) | Pie & `4.5"` fragmented wheels, `Value From Cells`, 8-slice menus, 6-layer 3D dice, flashlight reveal games & AhaSlides/ClassPoint pickers | Classroom/workshop icebreakers, fair random participant pickers |

### Domain 4 — AI, Linked Data & Code Automation (`5 Skills`)
| # | Skill Name (`skills/<name>/`) | Core Capability | Real-World Tasks / Use When |
| :-: | :--- | :--- | :--- |
| **17** | [`ppt-ai-presentation-pipelines`](../../skills/ppt-ai-presentation-pipelines/SKILL.md) | Deep Research + LLM + Gamma 3.0/5, Copilot Brand Kits, Claude `Sonnet 4.6` + Higgsfield MCP, GLM 4.7, Perceptis, Decki, Skywork, Kimi K2, Napkin & Julius AI | Drafting structured decks fast, turning prose/sketches into editable slides |
| **18** | [`ppt-python-ooxml-and-vba-automation`](../../skills/ppt-python-ooxml-and-vba-automation/SKILL.md) | `python-pptx`, raw OOXML Morph/3D injection, `marimo` decks, `7-Zip` `.glb` fix, RTL/CJK/Indic shaping, Grok/ChatGPT VBA & agent-skill patterns | Recurring automated reporting decks, batch export & styling |
| **19** | [`ppt-excel-linked-charts-and-batch-decks`](../../skills/ppt-excel-linked-charts-and-batch-decks/SKILL.md) | Live-linked Excel charts, Top-3 `By Series` helper series, Bar Gantt / Milestone Line charts, Speedometer scrolling digits, Copilot cloud Excel & `140+` batch `python-pptx` | Refreshable KPI decks, survey batch chart decks |
| **27** | [`ppt-vba-macros-and-micro-interactions`](../../skills/ppt-vba-macros-and-micro-interactions/SKILL.md) | `.pptm`/`.ppam`, `customUI14.xml`, `WithEvents`, Arabic `ChrW$`/`ADODB.Stream`, `90%` press, live RTL progress bars & `modQuizEngine` | Interactive macro-driven decks, timers & live leaderboards |
| **28** | [`ppt-ooxml-qa-and-template-toolkit`](../../skills/ppt-ooxml-qa-and-template-toolkit/SKILL.md) | PptxGenJS structured decks + `apply_theme.js`, `unpack`/`add_slide`/`clean`/`pack`, XSD + `pptx_rtl_morph.py`, `brand_dna.py --audit-pptx` & COM fallback | Automated deck creation, safe template edits & production QA gates |

### Domain 5 — Delivery, Strategy Decks & Mobile (`3 Skills`)
| # | Skill Name (`skills/<name>/`) | Core Capability | Real-World Tasks / Use When |
| :-: | :--- | :--- | :--- |
| **20** | [`ppt-presenter-delivery-and-speaker-notes`](../../skills/ppt-presenter-delivery-and-speaker-notes/SKILL.md) | `5×5` rule, `5-Second Silence`, 5 opening hooks, scannable Speaker Notes, `Presenter View`, `ARCS` pacing, demo-class checkpoints & Gamma live shortcuts | Live talks, executive readouts, speaker notes, workshops & demos |
| **21** | [`ppt-pitch-decks-and-company-profiles`](../../skills/ppt-pitch-decks-and-company-profiles/SKILL.md) | 12-slide investor pitch & 10-slide company profile arcs, `Slide Sorter` pruning, `Use Destination Theme` hygiene, template vetting & `Template OS` | Startup pitch decks, business plans, company profiles & template packs |
| **22** | [`ppt-mobile-tablet-and-web-decks`](../../skills/ppt-mobile-tablet-and-web-decks/SKILL.md) | Phone PowerPoint authoring, tablet fixed icon rails (RTL mirrored), Android/iPad pill toggles, `PowerPoint.new` add-in fallback & Canva mobile spin wheels | Decks edited or presented on smartphones, iPads & browsers |

---

## 5. Top 5 PowerPoint End-to-End Workflows (Starting from Skill #23)

### Workflow A — Executive Consulting, Pitch Deck or Company Profile
0. Lock audience, language/script, palette, typography, and brief with **`powerpoint-studio-orchestrator`**.
1. Outline & structure via **`ppt-consulting-slides-and-scqa`** + **`ppt-pitch-decks-and-company-profiles`**.
2. Lock brand palette, fonts & placeholders with **`ppt-slide-master-and-brand-themes`**.
3. Build visual polish & charts with **`ppt-glassmorphism-neumorphism-and-lighting`**, **`ppt-data-charts-and-infographics`**, and **`ppt-excel-linked-charts-and-batch-decks`**.
4. Prepare Speaker Notes & live delivery cues via **`ppt-presenter-delivery-and-speaker-notes`**.

### Workflow B — Cinematic 3D Motion Graphics, Kinetic Type & MP4 Video
0. Lock motion choreography (Entry -> Move -> Rotate/Flip -> Return, timing, easing, script-safe mode) with **`powerpoint-studio-orchestrator`**.
1. Layer hero depth & 3D motion via **`ppt-simple-3d-motion-graphics`**, **`ppt-morph-transition-mastery`**, **`ppt-parallax-and-infinite-zoom`**, and **`ppt-motion-paths-and-looping-animations`**.
2. Add kinetic headlines, Video-in-Text & custom cutouts via **`ppt-creative-typography-and-kinetic-text`**, **`ppt-multimedia-video-and-mp4-export`**, and **`ppt-merge-shapes-and-image-masking`**.
3. Generate the 22-slide animated showcase deck and live GIF previews via **`ppt-3d-showcase-deck-generator`** (see [`3D_MOTION_GRAPHICS_AND_RESULTS.md`](3D_MOTION_GRAPHICS_AND_RESULTS.md)).

### Workflow C — Interactive App-Style Deck, Quiz, Game or Tablet Hub
0. Lock audience, device/kiosk setup, language/script, and theme with **`powerpoint-studio-orchestrator`**.
1. Build hub navigation & collapsible sidebar via **`ppt-slide-zoom-and-website-navigation`** (mirrored for RTL + touch-safe tap rails via **`ppt-mobile-tablet-and-web-decks`**).
2. Wire trigger-based feedback, hidden slides, and branching via **`ppt-interactive-quizzes-and-assessment`**.
3. Add fair pie/fragmented spin wheels, 8-slice menus, flip cards, or 3D dice via **`ppt-spinning-wheel-and-3d-games`**.

### Workflow D — Automated Multilingual Deck & Batch Chart Pipeline
0. Lock script slots (`latin`/`ea`/`cs`), RTL/LTR rules, palette, and output formats with **`powerpoint-studio-orchestrator`**.
1. Structure narrative outlines or AI drafts with **`ppt-ai-presentation-pipelines`**.
2. Generate `140+` standardized chart slides or raw `<p159:morph>` / `<a:scene3d>` patches via **`ppt-excel-linked-charts-and-batch-decks`** and **`ppt-python-ooxml-and-vba-automation`**.
3. Verify exact Ribbon fallback instructions and manual polish steps with **`ppt-ribbon-buttons-and-shortcuts`**.

### Workflow E — Mobile / Tablet / Web-First Presentation
0. Lock target devices, cloud-safe fonts, and touch-safe rule (zero `Mouse Over`) via **`powerpoint-studio-orchestrator`**.
1. Build mobile/tablet layouts, fixed tap rails, or `PowerPoint.new` fallback workflows via **`ppt-mobile-tablet-and-web-decks`**.
2. Add scannable mobile Speaker Notes and subtle uniform transitions via **`ppt-presenter-delivery-and-speaker-notes`**.

---

## 6. Quick-Lookup Decision Table

| User Request | Primary Skill | Companion Skill |
| :--- | :--- | :--- |
| "Help me plan a full branded deck from scratch in my language" | `powerpoint-studio-orchestrator` | Routed `ppt-*` chain |
| "Where do I find Merge Shapes or Selection Pane and their exact shortcuts?" | `ppt-ribbon-buttons-and-shortcuts` | `ppt-merge-shapes-and-image-masking` |
| "Set up a reusable corporate Slide Master or Template OS" | `ppt-slide-master-and-brand-themes` | `ppt-pitch-decks-and-company-profiles` |
| "Turn raw bullet points into a McKinsey board deck with Action Titles" | `ppt-consulting-slides-and-scqa` | `ppt-data-charts-and-infographics` |
| "Build a startup pitch deck or adapt a downloaded Company Profile pack" | `ppt-pitch-decks-and-company-profiles` | `ppt-consulting-slides-and-scqa` |
| "Make sleek frosted glass or dual-shadow Neumorphic slides" | `ppt-glassmorphism-neumorphism-and-lighting` | `ppt-morph-transition-mastery` |
| "Build animated waffle charts, ratio gauges, 270° donuts, or liquid tubes" | `ppt-data-charts-and-infographics` | `ppt-simple-3d-motion-graphics` |
| "Link live Excel charts or generate 140 chart slides from Python" | `ppt-excel-linked-charts-and-batch-decks` | `ppt-python-ooxml-and-vba-automation` |
| "Make a sleek 3D rotating showcase or custom 3D laptop mockup" | `ppt-simple-3d-motion-graphics` | `ppt-morph-transition-mastery` |
| "Create Neon Glow, Glitch, Typewriter, or Split-Crop kinetic headlines" | `ppt-creative-typography-and-kinetic-text` | `ppt-morph-transition-mastery` |
| "Build a Video-in-Text opener, letterbox intro, or export 1080p MP4" | `ppt-multimedia-video-and-mp4-export` | `ppt-merge-shapes-and-image-masking` |
| "Create a mountain cutout parallax, postcard zoom, or infinite zoom" | `ppt-parallax-and-infinite-zoom` | `ppt-morph-transition-mastery` |
| "Build a 3D perspective orbiting carousel or seamless Audio Bookmark loop" | `ppt-motion-paths-and-looping-animations` | `ppt-3d-showcase-deck-generator` |
| "Build a spinning wheel quiz game for my class" | `ppt-spinning-wheel-and-3d-games` | `ppt-interactive-quizzes-and-assessment` |
| "Turn my linear deck into a clickable website-style Zoom hub" | `ppt-slide-zoom-and-website-navigation` | `ppt-morph-transition-mastery` |
| "Write my Speaker Notes, opening hook, and Presenter View game plan" | `ppt-presenter-delivery-and-speaker-notes` | `ppt-consulting-slides-and-scqa` |
| "Design a deck for iPad/phone presenting or PowerPoint.new browser use" | `ppt-mobile-tablet-and-web-decks` | `ppt-slide-zoom-and-website-navigation` |
| "Pick the best AI slide tool (Gamma, Perceptis, GLM 4.7, Kimi, Copilot, Claude)" | `ppt-ai-presentation-pipelines` | `ppt-python-ooxml-and-vba-automation` |
| "Pick a WCAG-accessible light/editorial color palette & Okabe-Ito chart colors" | `ppt-color-theory-and-palettes` | `ppt-slide-master-and-brand-themes` |
| "Pair Display/Body fonts & modular pt scales for LTR, Arabic RTL, or CJK" | `ppt-typography-and-font-pairing` | `ppt-slide-master-and-brand-themes` |
| "Fix cluttered slide spacing with a 12-col grid, Bento layout & RTL F/Z flow" | `ppt-layout-grids-and-visual-hierarchy` | `ppt-consulting-slides-and-scqa` |
| "Generate a polished animated deck automatically from Python / OOXML / VBA" | `ppt-python-ooxml-and-vba-automation` | `ppt-3d-showcase-deck-generator` |
