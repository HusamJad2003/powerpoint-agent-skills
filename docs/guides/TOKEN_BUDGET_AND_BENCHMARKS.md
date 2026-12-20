# Token Budget & Context Benchmarks (Before vs. After Optimization — All 23 Skills)

Measured directly across every file inside `skills/` (`23` `SKILL.md` files, `24` `references/*.md` files, and `1` Python showcase generator `scripts/generate_showcase_deck.py`): **`622,463` bytes -> `548,198` bytes (`-74,265` bytes, `-11.9%`)** with **zero feature loss** (all `references/*` and `scripts/*` untouched; every unique technique, Ribbon path, numeric parameter, XML snippet, and domain guard preserved).

> **Tokenizer Disclosure (Honest Measurement):** Because `tiktoken` / `transformers` are not assumed installed in minimal environments, this report publishes **two transparent, reproducible estimators** computed directly from UTF-8 source text:
> - **`chars / 4` (ceiling)** — conservative upper bound widely used for Markdown + XML/code mixes (`math.ceil(len(x) / 4)`).
> - **`words × 1.33` (ceiling)** — standard English prose estimator (`math.ceil(len(x.split()) * 1.33)` — undercounts dense code/XML punctuation, shown alongside `chars / 4` for full transparency).
> - All numbers are explicitly **estimated tokens**, never claimed as model-specific exact BPE counts.

![Before vs. After Estimated Token Footprint Across All 23 Skills](../assets/overview/token_budget_breakdown.png)
*Chart generated programmatically via Python Pillow (`docs/assets/overview/token_budget_breakdown.png`, not a PowerPoint slide render).*

---

## 1. Progressive Disclosure Context Cost (Before vs. After)

Tightened YAML frontmatter (`description:` distilled to crisp 23–29 word keyword-dense triggers) and deduplicated repeated boilerplate across all 23 `SKILL.md` files cut idle startup tokens by **`-55.1%`** (`chars/4`) / **`-57.4%`** (`words×1.33`) and cut `SKILL.md` body tokens by **`-35.9%`** (`chars/4`) / **`-36.2%`** (`words×1.33`).

| Loading Scenario | What Enters Context | Before -> After (`chars/4`) | Δ (`chars/4`) | Before -> After (`words×1.33`) | Δ (`words×1.33`) | Share of `200K` (After `c/4`) |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| **Session Startup (Idle)** | All `23` YAML frontmatter headers (`Discovery`) | **`3,594 -> 1,615`** | **`-55.1%`** | **`2,325 -> 991`** | **`-57.4%`** | **`0.8%`** |
| **Avg 1-Skill Light Load** | All-23 startup + 1 avg `SKILL.md` body (`2,203 -> 1,413`) | **`5,797 -> 3,028`** | **`-47.8%`** | `3,955 -> 2,030` | `-48.7%` | **`1.5%`** |
| **Avg 1-Skill Full Load** | All-23 startup + 1 avg `SKILL.md` + avg `references/` (`3,271`) | **`9,068 -> 6,299`** | **`-30.5%`** | `6,543 -> 4,618` | `-29.4%` | **`3.1%`** |
| **4-Skill Executive Deck** | All-23 startup + Orchestrator + `scqa` + `data-charts` + `presenter-delivery` | **`25,288 -> 19,957`** | **`-21.1%`** | `19,275 -> 15,398` | `-20.1%` | **`10.0%`** |
| **4-Skill 3D Morph Deck** | All-23 startup + Orchestrator + `morph` + `simple-3d` + `creative-typography` | **`29,889 -> 24,489`** | **`-18.1%`** | `22,978 -> 19,107` | `-16.8%` | **`12.2%`** |
| **All 23 `SKILL.md` Bodies** | Sum of body content (excl. YAML frontmatter) | **`50,670 -> 32,494`** | **`-35.9%`** | `37,492 -> 23,906` | `-36.2%` | *(never all at once)* |
| **Markdown Library (All 23)** | All `23` `SKILL.md` + `24` `references/*.md` (excl. `.py` script) | **`129,500 -> 109,345`** | **`-15.6%`** | `99,341 -> 84,421` | `-15.0%` | `54.7%` |
| **Full Repo Incl. Script** | All Markdown **+** `generate_showcase_deck.py` (`25,312` `c/4`) | **`154,812 -> 134,657`** | **`-13.0%`** | `112,369 -> 97,449` | `-13.3%` | `67.3%` |

*(4-skill combo accounting note: totals above include the **entire 23-skill startup frontmatter** plus the full `body + references/` of all 4 loaded skills, correcting an earlier baseline omission that omitted idle frontmatter. Code note: `generate_showcase_deck.py` is punctuation-rich Python OOXML code — `25,312` `chars/4` vs `13,028` `words×1.33` — invoked via shell, never pasted into context.)*

### Companion Control & Guide Files (Loaded Only When Needed)

| File | Bytes | Est. Tokens (`chars/4`) | Est. Tokens (`words×1.33`) | Purpose |
| :--- | ---: | ---: | ---: | :--- |
| **`AGENTS.md`** | `1,232` | **`308`** | `165` | Mandatory PDF rule + agent routing guard (`<350` tok target) |
| **`docs/guides/PORTABLE_SWARM_PROTOCOL.md`** | `6,284` | **`1,563`** | `1,119` | Mode A parallel + Mode B 5-role sequential swarm (`<150`-tok handoffs) |
| **`docs/guides/GAMMA_STYLE_DIAGRAMS.md`** | `8,153` | **`2,013`** | `1,671` | Native rounded cards, Bento KPIs, vector diagrams & RTL mirroring |

---

## 2. Full 23-Skill Before vs. After Token Table

| # | Skill | After Tier | Discovery (`c/4`) | `SKILL.md` Body (`c/4`) | `references/` | `scripts/` | Total `chars/4` (B -> A) | Total `words×1.33` (B -> A) |
| :-: | :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | `powerpoint-studio-orchestrator` | Standard | `126 -> 71` | `2,271 -> 1,191` | `4,070` | `0` | **`6,467 -> 5,332`** (`-17.6%`) | `4,913 -> 4,025` (`-18.1%`) |
| 2 | `ppt-ribbon-buttons-and-shortcuts` | Standard | `146 -> 68` | `2,052 -> 1,386` | `3,805` | `0` | **`6,003 -> 5,259`** (`-12.4%`) | `4,727 -> 4,185` (`-11.5%`) |
| 3 | `ppt-slide-master-and-brand-themes` | Light | `139 -> 69` | `2,080 -> 1,281` | `2,318` | `0` | **`4,537 -> 3,668`** (`-19.2%`) | `3,437 -> 2,802` (`-18.5%`) |
| 4 | `ppt-consulting-slides-and-scqa` | Ultra-Light | `145 -> 67` | `2,034 -> 1,186` | `2,104` | `0` | **`4,283 -> 3,357`** (`-21.6%`) | `3,182 -> 2,514` (`-21.0%`) |
| 5 | `ppt-merge-shapes-and-image-masking` | Light | `148 -> 70` | `2,156 -> 1,326` | `2,514` | `0` | **`4,818 -> 3,910`** (`-18.8%`) | `3,580 -> 2,952` (`-17.5%`) |
| 6 | `ppt-glassmorphism-neumorphism-and-lighting` | Standard | `137 -> 69` | `2,381 -> 1,523` | `4,257` | `0` | **`6,775 -> 5,849`** (`-13.7%`) | `5,338 -> 4,668` (`-12.6%`) |
| 7 | `ppt-data-charts-and-infographics` | Deep | `155 -> 73` | `2,398 -> 1,544` | `4,712` | `0` | **`7,265 -> 6,329`** (`-12.9%`) | `5,847 -> 5,156` (`-11.8%`) |
| 8 | `ppt-simple-3d-motion-graphics` | Deep | `163 -> 65` | `2,094 -> 1,273` | `5,976` | `0` | **`8,233 -> 7,314`** (`-11.2%`) | `6,671 -> 6,009` (`-9.9%`) |
| 9 | `ppt-morph-transition-mastery` | Deep | `144 -> 75` | `2,275 -> 1,409` | `4,830` | `0` | **`7,249 -> 6,314`** (`-12.9%`) | `5,529 -> 4,894` (`-11.5%`) |
| 10 | `ppt-parallax-and-infinite-zoom` | Standard | `122 -> 67` | `1,961 -> 1,164` | `3,645` | `0` | **`5,728 -> 4,876`** (`-14.9%`) | `4,431 -> 3,811` (`-14.0%`) |
| 11 | `ppt-motion-paths-and-looping-animations` | Standard | `154 -> 70` | `2,170 -> 1,316` | `4,261` | `0` | **`6,585 -> 5,647`** (`-14.2%`) | `5,280 -> 4,595` (`-13.0%`) |
| 12 | `ppt-3d-showcase-deck-generator` | Scripted | `131 -> 71` | `2,520 -> 1,634` | `2,079` | `25,312` | **`30,042 -> 29,096`** (`-3.1%`) | `16,278 -> 15,575` (`-4.3%`) |
| 13 | `ppt-creative-typography-and-kinetic-text` | Light | `157 -> 75` | `2,122 -> 1,468` | `2,657` | `0` | **`4,936 -> 4,200`** (`-14.9%`) | `3,923 -> 3,356` (`-14.5%`) |
| 14 | `ppt-multimedia-video-and-mp4-export` | Light | `185 -> 70` | `2,150 -> 1,520` | `2,124` | `0` | **`4,459 -> 3,714`** (`-16.7%`) | `3,462 -> 2,899` (`-16.3%`) |
| 15 | `ppt-slide-zoom-and-website-navigation` | Standard | `145 -> 70` | `2,581 -> 1,696` | `3,789` | `0` | **`6,515 -> 5,555`** (`-14.7%`) | `5,188 -> 4,463` (`-14.0%`) |
| 16 | `ppt-interactive-quizzes-and-assessment` | Standard | `141 -> 76` | `2,536 -> 1,603` | `3,176` | `0` | **`5,853 -> 4,855`** (`-17.1%`) | `4,471 -> 3,726` (`-16.7%`) |
| 17 | `ppt-spinning-wheel-and-3d-games` | Standard | `132 -> 68` | `2,482 -> 1,599` | `3,074` | `0` | **`5,688 -> 4,741`** (`-16.6%`) | `4,590 -> 3,861` (`-15.9%`) |
| 18 | `ppt-ai-presentation-pipelines` | Standard | `227 -> 72` | `2,375 -> 1,523` | `4,132` | `0` | **`6,734 -> 5,727`** (`-15.0%`) | `5,229 -> 4,448` (`-14.9%`) |
| 19 | `ppt-python-ooxml-and-vba-automation` | Standard | `151 -> 66` | `2,319 -> 1,453` | `3,794` | `0` | **`6,264 -> 5,313`** (`-15.2%`) | `3,926 -> 3,236` (`-17.6%`) |
| 20 | `ppt-excel-linked-charts-and-batch-decks` | Light | `194 -> 78` | `2,004 -> 1,373` | `2,284` | `0` | **`4,482 -> 3,735`** (`-16.7%`) | `3,245 -> 2,680` (`-17.4%`) |
| 21 | `ppt-presenter-delivery-and-speaker-notes` | Light | `173 -> 68` | `2,082 -> 1,512` | `2,023` | `0` | **`4,278 -> 3,603`** (`-15.8%`) | `3,398 -> 2,883` (`-15.2%`) |
| 22 | `ppt-pitch-decks-and-company-profiles` | Light | `191 -> 70` | `1,874 -> 1,270` | `2,207` | `0` | **`4,272 -> 3,547`** (`-17.0%`) | `3,228 -> 2,672` (`-17.2%`) |
| 23 | `ppt-mobile-tablet-and-web-decks` | Ultra-Light | `188 -> 67` | `1,753 -> 1,244` | `1,405` | `0` | **`3,346 -> 2,716`** (`-18.8%`) | `2,496 -> 2,039` (`-18.3%`) |
| **Σ** | **All 23 Skills Total** | — | **`3,594 -> 1,615`** (`-55.1%`) | **`50,670 -> 32,494`** (`-35.9%`) | **`75,236`** | **`25,312`** | **`154,812 -> 134,657`** (`-13.0%`) | **`112,369 -> 97,449`** (`-13.3%`) |

*(Column note: `references/` and `scripts/` were intentionally untouched to guarantee zero technique loss — `references/` = `75,236` `c/4` / `59,524` `w×1.33`, `scripts/` = `25,312` `c/4` / `13,028` `w×1.33`.)*

### After-Optimization Tier Definitions (`chars / 4` Total)
- **Ultra-Light:** `< 3,500` est. tokens (`2` skills)
- **Light:** `3,500 – 4,499` est. tokens (`7` skills)
- **Standard:** `4,500 – 5,999` est. tokens (`10` skills)
- **Deep:** `6,000 – 9,000` est. tokens (`3` skills)
- **Scripted:** `> 9,000` est. tokens due to bundled Python generator (`1` skill — markdown portion alone dropped `4,730 -> 3,784` est. tokens!)

---

## 3. Reproducing These Exact Numbers

```python
import pathlib, re, math
skills = sorted(p for p in pathlib.Path("skills").iterdir() if p.is_dir())
for d in skills:
    sm = (d / "SKILL.md").read_text(encoding="utf-8")
    fm, body = re.match(r"^(---\r?\n.*?\r?\n---\r?\n)(.*)$", sm, re.S).groups()
    refs = "".join(p.read_text(encoding="utf-8") for p in sorted((d / "references").rglob("*.md"))) if (d / "references").exists() else ""
    scr  = "".join(p.read_text(encoding="utf-8") for p in sorted((d / "scripts").rglob("*.py"))) if (d / "scripts").exists() else ""
    vals = [math.ceil(len(x) / 4) for x in (fm, body, refs, scr)]
    wvals = [math.ceil(len(x.split()) * 1.33) for x in (fm, body, refs, scr)]
    print(f"{d.name:44s} c4={sum(vals):6d} (fm={vals[0]:3d} body={vals[1]:4d}) w133={sum(wvals):6d}")
```
*(Swap `math.ceil(len(x) / 4)` for `len(tiktoken.get_encoding("cl100k_base").encode(x))` if `tiktoken` is installed locally.)*
