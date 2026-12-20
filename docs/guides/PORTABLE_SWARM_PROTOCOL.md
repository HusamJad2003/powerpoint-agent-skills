# Portable Swarm Protocol (Works With or Without `/swarm`)

Run studio-grade multi-role PowerPoint execution on **any AI tool** — whether it provides native parallel subagents (e.g., `/swarm`, Task tools, parallel agents) or runs in a **single-agent chat/CLI session** (ChatGPT, Codex, GitHub Copilot, standard Cursor, Gemini, Claude web/CLI).

> **Required Companion Manual:** Always keep [`docs/PowerPoint_Agent_Skills_Complete_Guide_EN.pdf`](../PowerPoint_Agent_Skills_Complete_Guide_EN.pdf) alongside installed skills as the canonical end-to-end human & agent guide.

---

## Mode A — Native Parallel Swarm (When `/swarm` or Subagents Exist)

Use true parallel workers whenever the task splits cleanly into **independent files** or **needs separate author vs. verifier contexts**:

1. **Strict File Ownership:** Assign every worker non-overlapping paths (e.g., `builder` owns `deck.pptx` / `build_deck.py`; `visuals` owns `assets/*.png`; `docs` owns `README.md`). Never allow two agents to edit the same file.
2. **Recommended 4-Role Topology (PowerPoint Deck):**
   - `brief-architect` — Runs 2-round intake (or fast-track defaults), locks palette, typography, script direction, slide outline, and skill route.
   - `deck-builder` — Generates native `.pptx`, Slide Master, Morph `!!` pairs, charts, or VBA/OOXML scripts.
   - `visual-assets` — Produces bespoke illustrations, chart plates, masks, or exported demo frames (distinct folder).
   - `qa-verifier` — Cold-eye independent check: ZIP/XML integrity, `<p159:morph>` counts, normalized angles, RTL/BiDi shaping, PNG inspection.
3. **Direct Peer Handoffs:** Tag only the next actor (`@qa-verifier`, `@deck-builder`) on handoffs. Avoid CC'ing the coordinator on intermediate chatter.
4. **Independent Verification Gate:** Authors report build completion; `qa-verifier` reports `[HIGH]/[MED]/[LOW]` defects; authors fix and re-submit once before final delivery.

---

## Mode B — Sequential Role-Pass Swarm (Single-Agent Tools Without `/swarm`)

When the AI tool has **no native `/swarm` or subagent spawning**, emulate a disciplined 5-specialist swarm **sequentially inside one session**. Announce each pass header, honor the role's sole scope, emit the compact handoff state block, and **switch mindsets cleanly** before the next pass:

| Pass | Role | Primary Scope & Exit Gate | Active Skills (Load On Demand) |
| :-: | :--- | :--- | :--- |
| **1** | **Strategist / Brief Lock** | Confirm audience, SCQA outline, language/script/locale, palette hexes, fonts, ratio, and 2-round intake (or fast-track defaults). Exit: locked outline + tokens. | `powerpoint-studio-orchestrator`, `ppt-consulting-slides-and-scqa` |
| **2** | **Visual & Gamma Layout Architect** | Set Slide Master hierarchy, `12–16 pt` rounded cards / split `40/60` / Bento grids (`>= 30%` whitespace, RTL mirroring if needed). Zero dark neon slop. | `ppt-slide-master-and-brand-themes`, `ppt-glassmorphism-neumorphism-and-lighting`, `GAMMA_STYLE_DIAGRAMS.md` |
| **3** | **Motion / 3D / Interactive Engineer** | Wire pure-ASCII `!!` Morph pairs, `<p159:morph>`, normalized `[0..21600000)` angles, `<a:scene3d>`, Motion Paths, triggers/Zoom hubs. **Zero `byChar` on cursive RTL/Indic.** | `ppt-morph-transition-mastery`, `ppt-simple-3d-motion-graphics`, `ppt-slide-zoom-and-website-navigation` |
| **4** | **Data / Charts / Automation Specialist** | Build editable native charts (`Gray + 1 Accent`), `360 × %` donuts, `180° × ratio` gauges, linked Excel data, and clean `python-pptx`/OOXML/VBA scripts. | `ppt-data-charts-and-infographics`, `ppt-python-ooxml-and-vba-automation`, `ppt-excel-linked-charts-and-batch-decks` |
| **5** | **Independent QA Verifier** | **Cold-eye adversarial pass** — drop author bias, inspect outputs as a hostile reviewer, flag defects, run **one fix cycle**, then re-verify. | Verification gates in `UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md` |

### Compact 6-Line Handoff State Block (`< 150` est. tokens)

Emit this exact block at the end of Passes 1–4 instead of repeating earlier conversation history:

```text
[SWARM-STATE v1 | Pass: X/5 -> Next: <Role> | Lang: <bcp47> <LTR|RTL|CJK>]
Goal: <deck type, slide count, aspect ratio, 1-line outcome>
Tokens: BG #______ | Surf #______ | Pri #______ | Acc #______ | Fonts: <latin>/<cs>/<ea>
Locks: <grid/card style | Morph mode | !! prefix | RTL mirror y/n | numerals>
Artifacts: <exact file paths, slide numbers, or IDs changed this pass>
Open/Risk: <max 3 concrete items by ID, e.g. s4-clip, rtl-arrow, or none>
```

### Mandatory Pass 5 — Hard Self-Critique Protocol

Before declaring any deliverable complete in Mode B, run these 3 hostile checks explicitly:

1. **Structural & Math Check:** Does `zipfile.ZipFile(...).testzip()` return `None`? Do `<p159:morph>` tags, duplicate `!!` names, `360 × %` angles, `180° × ratio` needles, and chart datasheets match source specs with zero fabricated numbers?
2. **Visual, Contrast & Script Check:** Visually inspect rendered PNG/GIF frames when tools permit. Check clipping, overlap, `>= 4.5:1` contrast, `>= 30%` whitespace, RTL mirroring (`x_rtl = W - x - w`), `<a:cs>`/`<a:ea>` font slots, intact BiDi tokens, and zero `byChar` on cursive Arabic/Persian/Urdu/Indic.
3. **Anti-AI-Slop & Usability Check:** Any generic dark-navy neon boxes, dead-end interactive buttons, ungrouped icons, or watermarked stock visuals? Report `[HIGH]/[MED]/[LOW]` defects honestly, fix every `[HIGH]`/`[MED]` item in one pass, and re-verify before signing off.

---

## Lean Token Budget Rules (Both Modes)

- **Cap handoff state at `< 150` est. tokens.** Never paste full prior outputs or re-explain locked decisions.
- **Refer by ID and path** (e.g., `S04`, `!!card_02`, `IDEA-014`, `slides/build.py:L110`) instead of quoting whole paragraphs.
- **Progressive skill loading:** Read only `1–3` active `SKILL.md` files + the exact `references/*.md` file needed for the current pass — never dump all 23 skills into context.
- **Shell over chat:** Execute generators (e.g., `scripts/generate_showcase_deck.py`) via terminal tools rather than pasting source code into messages.
- **One fix round by default:** Batch all verifier defects into a single targeted repair commit to avoid wasteful micro-turn ping-pong.
