# 24-Skill Architecture Matrix

Complete map of all **24 standalone AI Agent Skills** organized into **6 domains** — connecting every real-world deliverable directly to the right skill(s) and end-to-end execution workflows.

---

## 1. Architecture Overview (6 Domains · 24 Standalone Skills)

```mermaid
flowchart TB
    HUB["Power Skills Hub — 24 AI Agent Skills"]
    D1["Domain 1: PowerPoint Design & UI (6 Skills)"]
    D2["Domain 2: 3D Motion & Animations (5 Skills)"]
    D3["Domain 3: Interactive Decks & Games (3 Skills)"]
    D4["Domain 4: AI & Code Automation (2 Skills)"]
    D5["Domain 5: Power BI, Power Query & DAX (4 Skills)"]
    D6["Domain 6: Reports, Workshops & Excel (4 Skills)"]

    HUB --> D1
    HUB --> D2
    HUB --> D3
    HUB --> D4
    HUB --> D5
    HUB --> D6
```

---

## 2. Full 24-Skill Directory & Task Mapping

### Domain 1 — PowerPoint Design & Visual Craft (`6 Skills`)
| # | Skill Name (`skills/<name>/`) | Core Capability | Real-World Tasks / Use When |
| :-: | :--- | :--- | :--- |
| **1** | [`ppt-ribbon-buttons-and-shortcuts`](../../skills/ppt-ribbon-buttons-and-shortcuts/SKILL.md) | Complete Ribbon button paths, Selection/Format/Animation panes, Eyedropper, Align/Distribute & 42+ shortcuts | Fast navigation, exact click paths, keyboard productivity |
| **2** | [`ppt-slide-master-and-brand-themes`](../../skills/ppt-slide-master-and-brand-themes/SKILL.md) | Slide Master architecture, 6-accent brand palettes, theme fonts, custom placeholders, dynamic rebranding | Corporate templates, locking logos/headers, rebranding decks in 1 click |
| **3** | [`ppt-consulting-slides-and-scqa`](../../skills/ppt-consulting-slides-and-scqa/SKILL.md) | McKinsey SCQA / Pyramid Principle, MECE, Dot-Dash storylining, Action Titles, Bullet Dimming | Board decks, strategy proposals, executive briefings |
| **4** | [`ppt-merge-shapes-and-image-masking`](../../skills/ppt-merge-shapes-and-image-masking/SKILL.md) | Merge Shapes (`Union`, `Combine`, `Fragment`, `Intersect`, `Subtract`), Text Masking, custom image placeholders | Cutout titles, geometric hero crops, custom icon masks |
| **5** | [`ppt-glassmorphism-neumorphism-and-lighting`](../../skills/ppt-glassmorphism-neumorphism-and-lighting/SKILL.md) | Glassmorphism (`Slide background fill` + blur), Frosty Edge, `#ECEFF1` dual-shadow Neumorphism (Elevated ↔ Inset), hanging pendulum cards with reflections | Modern hero slides, tactile soft-UI panels, frosted overlays |
| **6** | [`ppt-data-charts-and-infographics`](../../skills/ppt-data-charts-and-infographics/SKILL.md) | Highlighted consulting charts, segmented ratio gauges with counterweight needle pivot, 3D glass liquid tubes, 270° donut counters, infographics | Clean KPI visuals, animated gauge & liquid-fill metrics |

### Domain 2 — Simple 3D Motion Graphics & Animations (`5 Skills`)
| # | Skill Name (`skills/<name>/`) | Core Capability | Real-World Tasks / Use When |
| :-: | :--- | :--- | :--- |
| **7** | [`ppt-simple-3d-motion-graphics`](../../skills/ppt-simple-3d-motion-graphics/SKILL.md) | `.glb`/`.fbx` 3D Models, 5 native 3D animations, isometric glowing pedestals, 3D glass liquid tubes, editorial front/back flip cards | Product showcases, floating 3D cards, 3D liquid charts without Blender |
| **8** | [`ppt-morph-transition-mastery`](../../skills/ppt-morph-transition-mastery/SKILL.md) | Morph choreography (`A -> B -> C`), `!!` object-matching rule, liquid-wave sidebar (`Edit Points`), accordion folder tabs, Z-order sliding drawers | Smooth editorial navigation, move-out & return mechanics, flipping cards |
| **9** | [`ppt-parallax-and-infinite-zoom`](../../skills/ppt-parallax-and-infinite-zoom/SKILL.md) | Mountain cutout title reveals, 3-layer Parallax, Split-Crop title motion, Earth-to-clouds-to-postcard Infinite Zoom chains | High-impact opening sequences, cinematic storytelling |
| **10** | [`ppt-motion-paths-and-looping-animations`](../../skills/ppt-motion-paths-and-looping-animations/SKILL.md) | 3D perspective orbiting agenda ring math, rolling-wheel road journeys, bouncy Motion Paths, waterfall delays, Audio Bookmark loops | Orbiting carousels, choreographed UI cards, ambient looping lobby slides |
| **11** | [`ppt-3d-showcase-deck-generator`](../../skills/ppt-3d-showcase-deck-generator/SKILL.md) | End-to-end Python generator (`scripts/generate_showcase_deck.py`) building the 22-slide animated showcase deck with 13 `p159:morph` transitions & 8 live GIFs | Programmatic animated showcase decks & live motion previews |

### Domain 3 — Interactive PowerPoint & Games (`3 Skills`)
| # | Skill Name (`skills/<name>/`) | Core Capability | Real-World Tasks / Use When |
| :-: | :--- | :--- | :--- |
| **12** | [`ppt-slide-zoom-and-website-navigation`](../../skills/ppt-slide-zoom-and-website-navigation/SKILL.md) | Summary/Section/Slide Zoom hubs, collapsible website-style sidebar, invisible action buttons, ScreenTips, hover zoom | Non-linear Q&A dashboards, interactive kiosks, app-like decks |
| **13** | [`ppt-interactive-quizzes-and-assessment`](../../skills/ppt-interactive-quizzes-and-assessment/SKILL.md) | Trigger color feedback, hidden feedback slides (`Last Slide Viewed`), leaderboards, click-to-reveal guessing games | Live training assessments, self-guided branching quizzes |
| **14** | [`ppt-spinning-wheel-and-3d-games`](../../skills/ppt-spinning-wheel-and-3d-games/SKILL.md) | DIY Pie-Chart Spin Wheel, 8-slice spinning navigation menu, rotating interactive cards, 3D dice, ClassPoint wheel | Classroom/workshop icebreakers, fair random participant pickers |

### Domain 4 — AI Presentation Pipelines & Code Automation (`2 Skills`)
| # | Skill Name (`skills/<name>/`) | Core Capability | Real-World Tasks / Use When |
| :-: | :--- | :--- | :--- |
| **15** | [`ppt-ai-presentation-pipelines`](../../skills/ppt-ai-presentation-pipelines/SKILL.md) | Deep Research + LLM + Gamma, Copilot, ChatGPT+ClassPoint/AIPRM, Claude HTML Slides, Canva, Kimi, PopAI, Napkin AI | Drafting structured decks fast, turning prose into editable diagrams |
| **16** | [`ppt-python-ooxml-and-vba-automation`](../../skills/ppt-python-ooxml-and-vba-automation/SKILL.md) | `python-pptx`, raw OOXML Morph/3D injection, RTL shaping patterns, batch VBA macros, agent-skill patterns | Recurring automated reporting decks, batch export & styling |

### Domain 5 — Power BI, Power Query & DAX (`4 Skills`)
| # | Skill Name (`skills/<name>/`) | Core Capability | Real-World Tasks / Use When |
| :-: | :--- | :--- | :--- |
| **17** | [`pbi-power-query-etl-and-data-prep`](../../skills/pbi-power-query-etl-and-data-prep/SKILL.md) | Import/DirectQuery/Composite, `Transform data`, `Unpivot`, `Merge`/`Append`, `Split`, `Group By`, folder combine | Cleaning messy CSV/Excel/SQL extracts before modeling |
| **18** | [`pbi-star-schema-and-data-modeling`](../../skills/pbi-star-schema-and-data-modeling/SKILL.md) | Star Schema (`1:*` Single), role-playing dates, dynamic gap-free `DimDate`, `_Measures`, disable `Auto date/time`, PBIP/TMDL | Fixing slow/broken multi-table models, Git-ready semantic models |
| **19** | [`pbi-dax-measures-and-time-intelligence`](../../skills/pbi-dax-measures-and-time-intelligence/SKILL.md) | `CALCULATE`, `SUMX`/`AVERAGEX`, `SWITCH(TRUE())`, `LOOKUPVALUE`, `VAR/RETURN`, `TOTALYTD`/`SAMEPERIODLASTYEAR`/`DATESINPERIOD`, Field Parameters, Visual Calcs | Dynamic KPIs, YoY/MoM/rolling metrics, single-chart metric switchers |
| **20** | [`pbi-modern-ux-bookmarks-and-ai-visuals`](../../skills/pbi-modern-ux-bookmarks-and-ai-visuals/SKILL.md) | Power BI Ribbon (`Home`–`Optimize`), `1280×720` PowerPoint/Figma backgrounds, Liquid Glass nav, `Card (new)`, Matrix bars/icons, Bookmarks slicer panel, Key Influencers, Decomposition Tree, BPA | Executive Power BI dashboards, root-cause exploration, speed audits |

### Domain 6 — Report Writing, Workshops & Excel (`4 Skills`)
| # | Skill Name (`skills/<name>/`) | Core Capability | Real-World Tasks / Use When |
| :-: | :--- | :--- | :--- |
| **21** | [`executive-and-academic-report-writing`](../../skills/executive-and-academic-report-writing/SKILL.md) | 7-Step process, Business/Executive structure, 5C Internal Audit (`IIA 2400`), University/Scientific reports, workshop reports, 11 writing steps | Management memos, audit observations, academic papers |
| **22** | [`data-storytelling-and-workshop-facilitation`](../../skills/data-storytelling-and-workshop-facilitation/SKILL.md) | 3-Step Data Storytelling (`Plot -> Twist -> Ending`), Exploratory vs. Explanatory, 15-min micro-workshop, 2-hr OKR workshop, 7-file training package | Persuasive executive briefings, team alignment & training facilitation |
| **23** | [`excel-dashboards-pivots-and-slicers`](../../skills/excel-dashboards-pivots-and-slicers/SKILL.md) | Pivot Tables, Calculated Items, Slicers, `100%` stacked-bar Activity Tracker, McKinsey radial bar, custom sidebar, split-screen, stock control | Refreshable Excel dashboards & visual task/inventory trackers |
| **24** | [`excel-shortcuts-printing-macros-and-megastat`](../../skills/excel-shortcuts-printing-macros-and-megastat/SKILL.md) | 20+ Excel shortcuts, 1-page Print Mastery & Print Area, no-code Macro Recorder forms (`.xlsm`), Office Scripts, MegaStat add-in (`STAT 110`) | Print-perfect PDFs, automated data-entry forms, university stats |

---

## 3. Top 4 Cross-Domain End-to-End Workflows

### Workflow A — Executive Consulting Presentation
1. Outline the storyline with **`ppt-consulting-slides-and-scqa`** (SCQA, Pyramid Principle, Action Titles).
2. Lock brand palette, fonts & placeholders with **`ppt-slide-master-and-brand-themes`**.
3. Build visual polish & charts with **`ppt-glassmorphism-neumorphism-and-lighting`** + **`ppt-data-charts-and-infographics`**.
4. Optionally draft initial copy via **`ppt-ai-presentation-pipelines`** or generate programmatically via **`ppt-python-ooxml-and-vba-automation`**.

### Workflow B — Cinematic Interactive 3D Showcase
1. Build hub navigation via **`ppt-slide-zoom-and-website-navigation`**.
2. Layer hero depth & 3D motion via **`ppt-simple-3d-motion-graphics`**, **`ppt-morph-transition-mastery`**, **`ppt-parallax-and-infinite-zoom`**, and **`ppt-motion-paths-and-looping-animations`**.
3. Add audience engagement with **`ppt-interactive-quizzes-and-assessment`** or **`ppt-spinning-wheel-and-3d-games`**.
4. Generate the 22-slide animated showcase deck and inspect the 8 live GIF demos via **`ppt-3d-showcase-deck-generator`** (see [`3D_MOTION_GRAPHICS_AND_RESULTS.md`](3D_MOTION_GRAPHICS_AND_RESULTS.md)).

### Workflow C — Production Power BI Dashboard
1. Connect, clean, and unpivot raw sources using **`pbi-power-query-etl-and-data-prep`**.
2. Model a `1:*` Star Schema + gap-free `DimDate` + `.pbip`/TMDL with **`pbi-star-schema-and-data-modeling`**.
3. Author `_Measures`, iterators, `VAR/RETURN`, Time Intelligence & Field Parameters using **`pbi-dax-measures-and-time-intelligence`**.
4. Design `1280×720` backgrounds, `Card (new)` KPIs, Slicer Drawer Bookmarks, AI visuals & audit speed via **`pbi-modern-ux-bookmarks-and-ai-visuals`**.

### Workflow D — Data-Backed Report & Alignment Workshop
1. Build KPIs, trackers, and clean print-ready exhibits via **`excel-dashboards-pivots-and-slicers`** + **`excel-shortcuts-printing-macros-and-megastat`** (and MegaStat if statistical testing is required).
2. Draft the executive, 5C audit, or academic report using **`executive-and-academic-report-writing`**.
3. Distill insights into a `Plot -> Twist -> Ending` briefing and run a 15-min micro-workshop or 2-hr OKR session with **`data-storytelling-and-workshop-facilitation`**.

---

## 4. Quick-Lookup Decision Table

| User Request | Primary Skill | Companion Skill |
| :--- | :--- | :--- |
| "Where do I find Merge Shapes or Selection Pane and what are their exact click paths?" | `ppt-ribbon-buttons-and-shortcuts` | `ppt-merge-shapes-and-image-masking` |
| "Make a sleek 3D rotating showcase with smooth transitions" | `ppt-simple-3d-motion-graphics` | `ppt-morph-transition-mastery` |
| "Build a spinning wheel quiz game for my class" | `ppt-spinning-wheel-and-3d-games` | `ppt-interactive-quizzes-and-assessment` |
| "Generate a polished executive deck automatically from Python" | `ppt-python-ooxml-and-vba-automation` | `ppt-3d-showcase-deck-generator` |
| "Clean monthly Excel folders and unpivot months in Power BI" | `pbi-power-query-etl-and-data-prep` | `pbi-star-schema-and-data-modeling` |
| "Fix wrong totals & write YoY % and Rolling 3M DAX" | `pbi-dax-measures-and-time-intelligence` | `pbi-star-schema-and-data-modeling` |
| "Add a pop-out slicer drawer without resetting filters" | `pbi-modern-ux-bookmarks-and-ai-visuals` | — |
| "Write a 5C internal audit finding or university lab report" | `executive-and-academic-report-writing` | `data-storytelling-and-workshop-facilitation` |
| "Run a 15-minute alignment exercise or quarterly OKR session" | `data-storytelling-and-workshop-facilitation` | — |
| "Fit a wide Excel dashboard onto 1 PDF page & run MegaStat" | `excel-shortcuts-printing-macros-and-megastat` | `excel-dashboards-pivots-and-slicers` |
