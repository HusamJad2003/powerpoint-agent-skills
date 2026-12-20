---
name: ppt-interactive-quizzes-and-assessment
description: >-
  Interactive PowerPoint quizzes, self-paced assessments, scorecards, leaderboards,
  silhouette guessing games, and branching decks using Triggers, Emphasis feedback,
  Hidden Feedback slides, Last Slide Viewed, ClassPoint, Canva.
---

# PowerPoint Interactive Quizzes & Assessment

Create engaging, cheat-proof quizzes, assessment/rating tools, branching scenarios, and live leaderboard games inside PowerPoint (plus no-code Canva branching) using **Triggers**, **Selection Pane**, **Hidden Feedback Slides**, **Silhouette Masking**, and **ClassPoint** live polling.

---

## When to Use This Skill
- Building **self-paced multiple-choice quizzes** with Red/Green color-coded Trigger feedback and a locked `Next` button.
- Creating **PDF-safe branching quizzes** using **Hidden Feedback Slides** and the universal `Last Slide Viewed` return link.
- Designing **interactive assessment/rating apps**, self-check scorecards, and rubric selectors inside PowerPoint.
- Running **live classroom or workshop quizzes** with countdown timers, response bar charts, **leaderboards**, and CSV analytics export (**ClassPoint**).
- Producing **2-slide Game-Show Hexagon reveals** or **Click-to-Reveal silhouette guessing games**.
- Building shareable **branching decision decks** in PowerPoint or **Canva**.

---

## Progressive Disclosure Reference
- [Triggers, Quizzes, Assessment Apps & Branching Systems](./references/triggers-and-assessment-systems.md) — Step-by-step builds with official English Ribbon paths, exact timings, Selection Pane naming conventions, silhouette masking, ClassPoint setup, and Canva branching recipe.

---

## Quiz & Assessment Architecture Selector
| Need | Architecture | Key Setting | Expected Visual Result |
| :--- | :--- | :--- | :--- |
| Self-paced single-slide check | Color-Coded Trigger Quiz | `Emphasis > Fill Color` + locked `Btn_Next` | Wrong flashes red; right turns green & pops `Next` |
| PDF-safe / e-learning loop | Hidden Feedback Slides | `Hide Slide` + `Try Again > Last Slide Viewed` | Zero stray clicks; universal reusable feedback loop |
| Presenter-led live quiz | 2-Slide Game-Show Hexagon | Entry staggered `Fade`; Reveal `Fill + Line Color` | Dramatic staggered options, then Red/Green reveal |
| Score/readiness self-check | Interactive Rating / Scorecard | Grouped rating pills + `Trigger` reveal bands | Selecting 1–5 highlights active choice & feedback tier |
| Live audience + rankings | ClassPoint Polling + Leaderboard | Desktop add-in `Multiple Choice` + `Leaderboard` | Live bar chart, countdown timer, rankings & CSV export |
| Visual icebreaker / flashcard | Click-to-Reveal Silhouette | Top copy `Brightness: -100%` + paired `Fade` triggers | Clicking black silhouette reveals photo; click again hides |
| Cloud-shared decision tree | Branching Deck (Canva / PPT) | Invisible overlays + locked page jumps | Interactive scenario tree with zero small-target clicks |

---

## Core Build Workflow
1. **Rename Everything First:** Open `Home > Select > Selection Pane` (`Alt + F10`) and name every trigger object cleanly (`Wrong_A`, `Correct_B`, `Btn_Next`, `item_front`, `item_back`, `Rate_1..5`).
2. **Disable Linear Advance:** On every quiz/assessment/branching slide, uncheck `Transitions > Timing > Advance Slide > On Mouse Click`.
3. **Separate Choice Hit Zones:** Use individual shapes or text boxes per answer option—never one multi-line text box.
4. **Stack Companion Animations Cleanly:** Always click **`Animations > Add Animation`** when stacking a second effect, and drag companion reveals (like `Btn_Next`) directly under the winning Trigger with **`Start: With Previous`**.
5. **Test Failure Paths:** Enter `Shift + F5` and deliberately click empty slide background, wrong choices repeatedly, and `Try Again` loops before delivering.

---

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** rename answer buttons, covers, and rating targets in `Selection Pane` (`Alt + F10`) before opening the `Trigger` dropdown.
- **ALWAYS** use **`Animations > Add Animation`** (not the main gallery) when applying a second animation to the same object (e.g., `Exit > Fade` + `Entrance > Fade` on silhouette covers).
- **ALWAYS** right-click quiz feedback slides and choose **`Hide Slide`** so linear clicking never leaks answers.
- **ALWAYS** link every `"Try Again"` button on a reusable Wrong slide to **`Insert > Action > Mouse Click > Hyperlink to: Last Slide Viewed`**.
- **ALWAYS** duplicate silhouette guessing-game pairs (`Ctrl + D`) *after* wiring triggers—PowerPoint copies all trigger relationships intact, then just right-click → `Change Picture`.

### NEVER DO
- **NEVER** leave `Advance Slide > On Mouse Click` enabled on quiz or branching slides—stray clicks let learners bypass questions or expose hidden answers.
- **NEVER** leave the `Next` button visible without tying its Entrance animation to the correct-answer Trigger (when mastery gating is intended).
- **NEVER** combine entry and answer-reveal animations on one presenter-led slide without triggers, or the answer may flash prematurely on click 1.
- **NEVER** try running the **ClassPoint** desktop add-in inside PowerPoint Online (requires Windows desktop PowerPoint).
- **NEVER** put small bare text links in branching Canva decks—cover each target zone with a transparent `No Color` rectangle overlay.

---

## Protocol & Verification Gate

Follow [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) for multilingual execution, 2-round intake (Fast-Track skip + Pre-Build Brief), and Anti-AI-Slop rules.

- **Intake focus:** Confirm (1) format (Trigger quiz, Hidden Feedback Slides, 2-slide Hexagon reveal, Scorecard, Silhouette toggle, ClassPoint poll, Canva branching), (2) count/options/mastery-gated `Next` (`5–10` Qs, `4` opts), (3) inline fill vs. `Last Slide Viewed`, retries/timer/CSV, (4) platform (ClassPoint requires Windows desktop), (5) color-blind-safe palette (color + icon/label), (6) language/RTL/`A–D` vs `1–4` markers.
- **RTL & IDs:** Mirror option grids right→left, place `Next` bottom-left, keep `Selection Pane` IDs ASCII (`Wrong_A`, `Correct_B`, `Btn_Next`, `Rate_1..5`), budget `20–35%` expansion, `1.25–1.35×` CJK line height, no `byChar` on cursive titles.
- **Verify:** `Shift+F5` empty-background clicks (`On Mouse Click` off), repeated wrong clicks + `Try Again`/`Last Slide Viewed` loops, `Next` hidden until right, `Animations > Add Animation`, feedback slides marked `Hide Slide`, silhouette toggles tested on 2 items. Coordinate via [`powerpoint-studio-orchestrator`](../powerpoint-studio-orchestrator/SKILL.md).
