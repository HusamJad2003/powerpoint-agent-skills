# Power Skills Hub — AI Agent Skills for PowerPoint, 3D Motion, Power BI & Reports

**An open-source, pure-English library of 24 standalone AI Agent Skills (`SKILL.md`) across 6 domains:** executive PowerPoint design, Simple 3D Motion Graphics, cinematic Morph transitions, interactive decks and games, AI and `python-pptx`/OOXML automation, Power BI modeling and DAX, executive and academic report writing, and Excel dashboards.

> **A 24-Skill AI Agent Hub** engineered for **Antigravity, Claude Code, Codex, and any `SKILL.md`-compatible coding or productivity agent** — grounded in official Microsoft PowerPoint, Power BI, DAX, and OOXML documentation plus open-source Agent-Skill architecture patterns.

[![Skills](https://img.shields.io/badge/AI%20Agent%20Skills-24%20Standalone-0EA5E9?style=flat-square)](#complete-24-skill-catalog)
[![Domains](https://img.shields.io/badge/Domains-6-F59E0B?style=flat-square)](#complete-24-skill-catalog)
[![Language](https://img.shields.io/badge/Language-English-10B981?style=flat-square)](#)
[![License](https://img.shields.io/badge/License-MIT-64748B?style=flat-square)](LICENSE)

---

## Key Highlights

- **24 Single-Responsibility Skills:** Each skill focuses on a clear technique with a concise `SKILL.md` entry point and deep progressive-disclosure reference files under `references/`.
- **Exact Official Microsoft UI Click Paths:** Every tool instruction uses verified Microsoft 365 ribbon paths — for example, `Shape Format > Merge Shapes > Fragment` — paired with keyboard shortcuts, numeric parameters, and the **expected visual or analytical outcome**.
- **Grounded in Official Microsoft & GitHub Standards:** Directly cites `support.microsoft.com`, `learn.microsoft.com`, the `[MS-PPTX]` `p159:morph` OOXML schema, Star Schema guidance, and `PBIP/TMDL` workflows.
- **Ready-to-Use 14-Slide Showcase Deck (`16:9` + `Morph`):** Programmatically generated in Python (`python-pptx`) using **Segoe UI** LTR typography, native OOXML Morph transitions, and `1920x1080` PNG slide previews.
- **One-Command Installation:** Cross-platform installer scripts for Windows PowerShell and macOS/Linux Bash discover all 24 skills and deploy them to any compatible agent directory.

---

## Visual Preview Gallery

All preview slides below are generated programmatically from [`templates/Power_Skills_3D_Motion_Showcase.pptx`](templates/Power_Skills_3D_Motion_Showcase.pptx) using `Segoe UI` LTR typography and native `p159:morph` transitions between slides:

| Slide 01 — Hero Cover | Slide 04 — Simple 3D Motion Graphics |
| :---: | :---: |
| ![Hero Cover](docs/assets/slides/slide_01.png) | ![Simple 3D Motion Graphics](docs/assets/slides/slide_04.png) |
| **Slide 05 — 3D Morph Camera Orbit (Keyframes A -> B)** | **Slide 06 — Three-Layer Parallax & Split-Crop** |
| ![3D Morph Camera Orbit](docs/assets/slides/slide_05.png) | ![Parallax and Split-Crop](docs/assets/slides/slide_06.png) |
| **Slide 08 — Glassmorphism, Neumorphism & 270° KPI Donut** | **Slide 11 — Power BI Star Schema & DAX** |
| ![Glassmorphism and 270 Donut](docs/assets/slides/slide_08.png) | ![Power BI Star Schema and DAX](docs/assets/slides/slide_11.png) |

> For all 14 slides and step-by-step explanations of expected visual results, see the **[3D Motion Graphics & Visual Results Guide](docs/guides/3D_MOTION_GRAPHICS_AND_RESULTS.md)**.

---

## Flagship Guides & Showcase Deck

| Resource | Description |
| :--- | :--- |
| **[Showcase Presentation Deck (`.pptx`)](templates/Power_Skills_3D_Motion_Showcase.pptx)** | Executive 14-slide presentation (`16:9`, pure English LTR, `Segoe UI`, native OOXML Morph transitions) |
| **[3D Motion Graphics & Visual Results Guide](docs/guides/3D_MOTION_GRAPHICS_AND_RESULTS.md)** | Breakdown of **Simple 3D Motion Graphics**, the 5 native 3D animations, the Morph `!!` matching rule, and visual outcomes per technique |
| **[Complete Ribbon Buttons Reference](docs/guides/COMPLETE_RIBBON_BUTTONS_REFERENCE.md)** | Button-by-button guide for PowerPoint, Power BI, and Power Query with 44+ keyboard shortcuts |
| **[24-Skill Architecture Matrix](docs/guides/SKILLS_ARCHITECTURE_MATRIX.md)** | End-to-end cross-domain workflows and a quick-lookup decision table mapping tasks to all 24 skills |
| **[Official Documentation Research (`docs/research/`)](docs/research/)** | [GitHub Skills Ecosystem](docs/research/github-skills-ecosystem.md) · [PowerPoint UI Buttons](docs/research/microsoft-powerpoint-ui-buttons.md) · [3D & Morph](docs/research/microsoft-powerpoint-3d-morph-motion.md) · [Power BI & DAX](docs/research/microsoft-powerbi-ui-dax-reference.md) |

---

## Complete 24-Skill Catalog

### Domain 1: PowerPoint Design & UI Mastery (`6 Skills`)
| # | Skill | `SKILL.md` | Reference | Focus |
| :-: | :--- | :---: | :---: | :--- |
| **1** | `ppt-ribbon-buttons-and-shortcuts` | [SKILL.md](skills/ppt-ribbon-buttons-and-shortcuts/SKILL.md) | [Reference](skills/ppt-ribbon-buttons-and-shortcuts/references/ribbon-tabs-and-shortcuts.md) | All Ribbon tabs, contextual panes, layer management, and 42+ keyboard shortcuts |
| **2** | `ppt-slide-master-and-brand-themes` | [SKILL.md](skills/ppt-slide-master-and-brand-themes/SKILL.md) | [Reference](skills/ppt-slide-master-and-brand-themes/references/master-layouts-and-tokens.md) | Slide Master hierarchy, brand color palettes, theme fonts, and custom placeholders |
| **3** | `ppt-consulting-slides-and-scqa` | [SKILL.md](skills/ppt-consulting-slides-and-scqa/SKILL.md) | [Reference](skills/ppt-consulting-slides-and-scqa/references/scqa-pyramid-action-titles.md) | McKinsey `SCQA`, Pyramid Principle, Action Titles, MECE grouping, and bullet dimming |
| **4** | `ppt-merge-shapes-and-image-masking` | [SKILL.md](skills/ppt-merge-shapes-and-image-masking/SKILL.md) | [Reference](skills/ppt-merge-shapes-and-image-masking/references/merge-shapes-and-masking-recipes.md) | All 5 `Merge Shapes` boolean ops, text masking cutouts, and custom image masks |
| **5** | `ppt-glassmorphism-neumorphism-and-lighting` | [SKILL.md](skills/ppt-glassmorphism-neumorphism-and-lighting/SKILL.md) | [Reference](skills/ppt-glassmorphism-neumorphism-and-lighting/references/glass-neumorphism-and-shadows.md) | Frosted `Glassmorphism`, `Frosty Edge`, soft-UI Neumorphism, and ambient lighting |
| **6** | `ppt-data-charts-and-infographics` | [SKILL.md](skills/ppt-data-charts-and-infographics/SKILL.md) | [Reference](skills/ppt-data-charts-and-infographics/references/charts-donuts-and-infographics.md) | Consulting highlight charts, `270°` donut KPI rings, and multi-step infographics |

### Domain 2: Simple 3D Motion Graphics & Animations (`5 Skills`)
| # | Skill | `SKILL.md` | Reference / Script | Focus |
| :-: | :--- | :---: | :---: | :--- |
| **7** | `ppt-simple-3d-motion-graphics` | [SKILL.md](skills/ppt-simple-3d-motion-graphics/SKILL.md) | [Reference](skills/ppt-simple-3d-motion-graphics/references/native-3d-and-depth-tricks.md) | `.glb/.fbx` 3D models, 5 native 3D animations, and 2D-to-3D depth without Blender |
| **8** | `ppt-morph-transition-mastery` | [SKILL.md](skills/ppt-morph-transition-mastery/SKILL.md) | [Reference](skills/ppt-morph-transition-mastery/references/morph-rules-and-choreography.md) | **`!!`** Morph matching rule, Objects/Words/Characters modes, and camera orbits |
| **9** | `ppt-parallax-and-infinite-zoom` | [SKILL.md](skills/ppt-parallax-and-infinite-zoom/SKILL.md) | [Reference](skills/ppt-parallax-and-infinite-zoom/references/parallax-and-split-crop-recipes.md) | Three-layer parallax reveals, `Split-Crop` title motion, and continuous Infinite Zoom |
| **10** | `ppt-motion-paths-and-looping-animations` | [SKILL.md](skills/ppt-motion-paths-and-looping-animations/SKILL.md) | [Reference](skills/ppt-motion-paths-and-looping-animations/references/timing-physics-and-chart-animations.md) | Bouncy motion paths, waterfall delay formulas, and `Audio Bookmark` seamless loops |
| **11** | `ppt-3d-showcase-deck-generator` | [SKILL.md](skills/ppt-3d-showcase-deck-generator/SKILL.md) | [Ref](skills/ppt-3d-showcase-deck-generator/references/visual-results-explained.md) · [Script](skills/ppt-3d-showcase-deck-generator/scripts/generate_showcase_deck.py) | Programmatic 14-slide English executive deck with native `p159:morph` transitions |

### Domain 3: Interactive Presentations & Games (`3 Skills`)
| # | Skill | `SKILL.md` | Reference | Focus |
| :-: | :--- | :---: | :---: | :--- |
| **12** | `ppt-slide-zoom-and-website-navigation` | [SKILL.md](skills/ppt-slide-zoom-and-website-navigation/SKILL.md) | [Reference](skills/ppt-slide-zoom-and-website-navigation/references/zoom-and-sidebar-ux.md) | Prezi-style `Zoom` hubs, collapsible sidebar drawers, and `Hover Zoom` cards |
| **13** | `ppt-interactive-quizzes-and-assessment` | [SKILL.md](skills/ppt-interactive-quizzes-and-assessment/SKILL.md) | [Reference](skills/ppt-interactive-quizzes-and-assessment/references/triggers-and-assessment-systems.md) | Trigger-based quizzes, hidden feedback slides, branching decks, and leaderboards |
| **14** | `ppt-spinning-wheel-and-3d-games` | [SKILL.md](skills/ppt-spinning-wheel-and-3d-games/SKILL.md) | [Reference](skills/ppt-spinning-wheel-and-3d-games/references/wheel-dice-and-cards.md) | Pie-chart spinning wheels, 8-slice rotating menus, flip cards, and 3D dice games |

### Domain 4: AI Pipelines & Code Automation (`2 Skills`)
| # | Skill | `SKILL.md` | Reference | Focus |
| :-: | :--- | :---: | :---: | :--- |
| **15** | `ppt-ai-presentation-pipelines` | [SKILL.md](skills/ppt-ai-presentation-pipelines/SKILL.md) | [Reference](skills/ppt-ai-presentation-pipelines/references/ai-deck-workflows.md) | Gamma, Copilot, ChatGPT+ClassPoint, Claude HTML, Canva, and Napkin AI workflows |
| **16** | `ppt-python-ooxml-and-vba-automation` | [SKILL.md](skills/ppt-python-ooxml-and-vba-automation/SKILL.md) | [Reference](skills/ppt-python-ooxml-and-vba-automation/references/python-pptx-ooxml-vba.md) | `python-pptx`, raw OOXML Morph/3D patching, RTL shaping patterns, and VBA macros |

### Domain 5: Power BI, Power Query & DAX (`4 Skills`)
| # | Skill | `SKILL.md` | Reference | Focus |
| :-: | :--- | :---: | :---: | :--- |
| **17** | `pbi-power-query-etl-and-data-prep` | [SKILL.md](skills/pbi-power-query-etl-and-data-prep/SKILL.md) | [Reference](skills/pbi-power-query-etl-and-data-prep/references/power-query-etl-guide.md) | Data cleaning, `Unpivot`, `Merge`/`Append`, `Split Column`, and `Group By` |
| **18** | `pbi-star-schema-and-data-modeling` | [SKILL.md](skills/pbi-star-schema-and-data-modeling/SKILL.md) | [Reference](skills/pbi-star-schema-and-data-modeling/references/star-schema-and-tmdl-guide.md) | `1:*` Star Schema, gap-free `DimDate`, `_Measures`, and `PBIP/TMDL` modeling |
| **19** | `pbi-dax-measures-and-time-intelligence` | [SKILL.md](skills/pbi-dax-measures-and-time-intelligence/SKILL.md) | [Reference](skills/pbi-dax-measures-and-time-intelligence/references/dax-cookbook-and-patterns.md) | `CALCULATE`, `SUMX`, `VAR/RETURN`, Time Intelligence, and `Field Parameters` |
| **20** | `pbi-modern-ux-bookmarks-and-ai-visuals` | [SKILL.md](skills/pbi-modern-ux-bookmarks-and-ai-visuals/SKILL.md) | [Reference](skills/pbi-modern-ux-bookmarks-and-ai-visuals/references/powerbi-ux-ribbon-and-ai.md) | `Liquid Glass` UX, slicer drawer Bookmarks, `Key Influencers`, and `Decomposition Tree` |

### Domain 6: Report Writing, Workshops & Excel (`4 Skills`)
| # | Skill | `SKILL.md` | Reference | Focus |
| :-: | :--- | :---: | :---: | :--- |
| **21** | `executive-and-academic-report-writing` | [SKILL.md](skills/executive-and-academic-report-writing/SKILL.md) | [Reference](skills/executive-and-academic-report-writing/references/report-frameworks-and-templates.md) | 7-step framework, `5C` internal audit (`IIA 2400`), executive and academic reports |
| **22** | `data-storytelling-and-workshop-facilitation` | [SKILL.md](skills/data-storytelling-and-workshop-facilitation/SKILL.md) | [Reference](skills/data-storytelling-and-workshop-facilitation/references/storytelling-and-workshops.md) | 3-step data storytelling, 15-minute micro-workshops, and 2-hour `OKR` sessions |
| **23** | `excel-dashboards-pivots-and-slicers` | [SKILL.md](skills/excel-dashboards-pivots-and-slicers/SKILL.md) | [Reference](skills/excel-dashboards-pivots-and-slicers/references/excel-dashboards-and-charts.md) | `Pivot Tables`, `Slicers`, `100%` stacked trackers, and McKinsey radial bar charts |
| **24** | `excel-shortcuts-printing-macros-and-megastat` | [SKILL.md](skills/excel-shortcuts-printing-macros-and-megastat/SKILL.md) | [Reference](skills/excel-shortcuts-printing-macros-and-megastat/references/shortcuts-print-macros-megastat.md) | 20+ shortcuts, 1-page Print Area mastery, no-code macros, and `MegaStat` |

---

## Quick Installation

### 1) Clone the Repository
```bash
git clone https://github.com/hossam2003gad-lgtm/power-skills-hub.git
cd power-skills-hub
```

### 2) Windows PowerShell (`Antigravity` / `Claude Code` / `Codex`)
```powershell
# Preview without making changes (Dry-Run)
.\scripts\install-skills.ps1 -DryRun

# Antigravity (default target: ~/.gemini/config/skills)
.\scripts\install-skills.ps1

# Claude Code (overwrite existing copies)
.\scripts\install-skills.ps1 -TargetDir "$HOME\.claude\skills" -Force

# Codex
.\scripts\install-skills.ps1 -TargetDir "$HOME\.codex\skills" -Force
```

### 3) macOS / Linux Bash
```bash
chmod +x ./scripts/install-skills.sh

# Preview without making changes (Dry-Run)
./scripts/install-skills.sh --dry-run

# Antigravity (default: ~/.gemini/config/skills)
./scripts/install-skills.sh

# Claude Code / Codex
./scripts/install-skills.sh --target "${HOME}/.claude/skills" --force
./scripts/install-skills.sh --target "${HOME}/.codex/skills" --force
```

---

## Regenerate the Showcase PPTX

```bash
pip install python-pptx==1.0.2
python skills/ppt-3d-showcase-deck-generator/scripts/generate_showcase_deck.py
```

---

## License

This project is licensed under the **[MIT License](LICENSE)** © 2026.
