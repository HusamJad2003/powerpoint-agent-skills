# AGENTS.md — powerpoint-agent-skills

Rules for AI agents (`Antigravity`, `Claude Code`, `Codex`, `Cursor`, `GitHub Copilot`).

## Mandatory PDF Deliverable
- `docs/PowerPoint_Agent_Skills_Complete_Guide_EN.pdf` is **REQUIRED** with every install, copy, clone, or download of this **v8.2** library (`29` skills on disk: `1` orchestrator + `28` specialists, including `#27 ppt-vba-macros-and-micro-interactions`, `#28 ppt-ooxml-qa-and-template-toolkit`, and `#29 ppt-compound-scenes-and-choreography-bank`).
- Always place `PowerPoint_Agent_Skills_Complete_Guide_EN.pdf` beside the installed skill folders.
- If missing locally, fetch via HTTPS: `https://raw.githubusercontent.com/HusamJad2003/powerpoint-agent-skills/main/docs/PowerPoint_Agent_Skills_Complete_Guide_EN.pdf`
- Validate `%PDF-` header and size `>10 KB`. Use `scripts/install-skills.ps1` or `scripts/install-skills.sh` (enforced automatically).

## Brand DNA, 830-Idea Bank, 16-Scene Composer & QA Toolkit (`scripts/pptx_toolkit/`)
- When a logo/brand asset exists: inspect visually (`read_file`) AND run `python scripts/pptx_toolkit/brand_dna.py <logo> --out-theme theme.json --out-dna brand_dna.json` (zero blind preset menus!).
- Plan non-repeating decks: `python scripts/pptx_toolkit/idea_bank.py --recommend --sector <sector> --mode <live|preread|kiosk> --slides N [--rtl]` (backed by `data/powerpoint_ideas_bank.json`, `830` pure-PPT ideas / `753` verified video IDs).
- Compose executable EN/RTL scenes: `python scripts/pptx_toolkit/scene_composer.py --scenes <ids> --brand-dna brand_dna.json [--rtl] -o deck.pptx` (`16` scenes, `31` demo slides).
- For new PptxGenJS decks: run `node scripts/pptx_toolkit/apply_theme.js deck.pptx theme.json`.
- For template edits: `unpack.py` → `add_slide.py` / `clean.py` → XML edit → `pack.py` (never bash `zip -XrDy`).
- Before delivery: run `slide_text.py --check-placeholders`, `office/validate.py [--original]`, `brand_dna.py --audit-pptx [--brand-dna]`, and `thumbnail.py`.

## Workflow & Context Rules
- Multi-skill decks: start with `skills/powerpoint-studio-orchestrator/SKILL.md` (5 high-impact questions, context-adaptive storyboard with zero consecutive layout repeats, any language LTR/RTL/CJK/BiDi).
- **Swarm:** Follow `docs/guides/PORTABLE_SWARM_PROTOCOL.md` (use **Mode B Sequential Role-Pass Swarm** if native `/swarm` is unavailable).
- **Motion Atlas:** See `docs/guides/COMPOUND_SCENES_AND_MOTION_ATLAS.md` (`20` compound transitions, `18` scene archetypes, `15` 3D, `15` motion/type, `12` delivery playbooks).
- **Tokens:** Load frontmatter only at startup (`1,046` est. tokens across 29 skills; `38` with `-Lean`). Read `SKILL.md` bodies and `references/` on demand.
- **Licensing:** Retain `NOTICE` when redistributing adapted Apache-2.0 toolkit components alongside the MIT License.
