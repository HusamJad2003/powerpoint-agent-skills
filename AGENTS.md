# AGENTS.md — powerpoint-agent-skills

Rules for AI agents (`Antigravity`, `Claude Code`, `Codex`, `Cursor`, `GitHub Copilot`).

## Mandatory PDF Deliverable
- `docs/PowerPoint_Agent_Skills_Complete_Guide_EN.pdf` is **REQUIRED** with every install, copy, clone, or download of this **v9.0** library (`29` skills on disk: `1` orchestrator + `28` specialists, including `#27 ppt-vba-macros-and-micro-interactions`, `#28 ppt-ooxml-qa-and-template-toolkit`, and `#29 ppt-compound-scenes-and-choreography-bank`).
- Always place `PowerPoint_Agent_Skills_Complete_Guide_EN.pdf` beside the installed skill folders.
- If missing locally, fetch via HTTPS: `https://raw.githubusercontent.com/HusamJad2003/powerpoint-agent-skills/main/docs/PowerPoint_Agent_Skills_Complete_Guide_EN.pdf`
- Validate `%PDF-` header and size `>10 KB`. Use `scripts/install-skills.ps1` or `scripts/install-skills.sh` (enforced automatically).

## Zero-Template Bespoke Composition Pipeline (`v9.0` · `scripts/pptx_toolkit/`)
- **ZERO Template Cloning:** Every new deck starts from a bare 16:9 (`13.333" × 7.5"`) blank canvas with Brand DNA tokens only. **NEVER** clone `.pptx`/`.potx` templates, **NEVER** call `scene_composer.py` presets (deprecated / reference-only), **NEVER** stamp repeated `add_chrome()` header/pill/footer frames, and **NEVER** repeat uniform N-card/column grids across slides or projects.
- **Brand DNA:** When a logo/brand asset exists, inspect visually (`read_file`) AND run `python scripts/pptx_toolkit/brand_dna.py <logo> --out-theme theme.json --out-dna brand_dna.json`.
- **Synthesize Idea-DNA (`830` Ideas, Schema `v2.0`):** Run `python scripts/pptx_toolkit/idea_bank.py --synthesize --topic "<q>" --slides N --mode <live|preread|kiosk> [--rtl] [--exclude-history]` (backed by `data/powerpoint_ideas_bank.json`, `830` ideas enriched with A1–A6 primitives across 7 categories).
- **Pre-Build Blueprint Gate:** Emit `blueprint.json` (unique `(A1, A2)` pairs, 2–3 synthesized idea IDs/slide spanning `>=4` categories, `content_metaphor`, `unswappable_rationale`, optional `morph_group_id`) and validate via `python scripts/pptx_toolkit/blueprint_gate.py blueprint.json` **before generating any slide code**.
- **Build From Scratch:** Use layout-agnostic OOXML/WCAG/Morph/3D/Chart/RTL utilities in `scripts/pptx_toolkit/ooxml_primitives.py` (or PptxGenJS `LAYOUT_WIDE` + `node scripts/pptx_toolkit/apply_theme.js deck.pptx theme.json`).
- **Legacy User-File Edits ONLY:** Restrict `unpack.py` → `add_slide.py` / `clean.py` → XML edit → `pack.py` strictly to editing a user-supplied existing `.pptx` (pass `--allow-edit-existing`) or intentional `!!` Morph continuity frames.
- **Hard QA Gates Before Delivery:** Run `slide_text.py --check-placeholders`, `anti_template_gate.py out.pptx --blueprint blueprint.json --record-history`, `office/validate.py --strict`, `brand_dna.py --audit-pptx --strict`, and `thumbnail.py`.

## Workflow & Context Rules
- Multi-skill decks: start with `skills/powerpoint-studio-orchestrator/SKILL.md` (5 high-impact questions, `blueprint.json` with zero repeated `(A1, A2)` topologies, any language LTR/RTL/CJK/BiDi).
- **Swarm:** Follow `docs/guides/PORTABLE_SWARM_PROTOCOL.md` (use **Mode B Sequential Role-Pass Swarm** if native `/swarm` is unavailable).
- **Motion Atlas:** See `docs/guides/COMPOUND_SCENES_AND_MOTION_ATLAS.md` (`20` compound transitions, `15` 3D, `15` motion/type, `12` delivery playbooks).
- **Tokens:** Load frontmatter only at startup (`~1,050` est. tokens across 29 skills; `~38` with `-Lean`). Read `SKILL.md` bodies and `references/` on demand.
- **Licensing:** Retain `NOTICE` when redistributing adapted Apache-2.0 toolkit components alongside the MIT License.
