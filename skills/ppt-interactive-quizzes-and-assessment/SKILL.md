---
name: ppt-interactive-quizzes-and-assessment
description: >-
  Builds interactive PowerPoint quizzes, self-paced assessments, rating apps,
  live audience leaderboard games, click-to-reveal guessing games, and branching
  decision decks using native Triggers, color-coded Emphasis feedback, hidden
  feedback slides with Last Slide Viewed, 2-slide game-show reveals, silhouette
  shape hiding, ClassPoint live polling, and Canva branching links. Use when
  designing e-learning checks, training assessments, classroom games, or
  branching presentations.
---

# PowerPoint Interactive Quizzes & Assessment

Create engaging, cheat-proof quizzes, assessment/rating tools, branching scenarios, and live leaderboard games inside PowerPoint (plus no-code Canva branching) using **Triggers**, **Selection Pane**, **Hidden Feedback Slides**, **Silhouette Masking**, and **ClassPoint** live polling.

## When to Use This Skill
- Building **self-paced multiple-choice quizzes** with Red/Green color-coded Trigger feedback and a locked `Next` button.
- Creating **PDF-safe branching quizzes** using **Hidden Feedback Slides** and the universal `Last Slide Viewed` return link.
- Designing **interactive assessment/rating apps**, self-check scorecards, and rubric selectors inside PowerPoint.
- Running **live classroom or workshop quizzes** with countdown timers, response bar charts, **leaderboards**, and CSV analytics export (**ClassPoint**).
- Producing **2-slide Game-Show Hexagon reveals** or **Click-to-Reveal silhouette guessing games**.
- Building shareable **branching decision decks** in PowerPoint or **Canva**.

## Progressive Disclosure Reference
- [Triggers, Quizzes, Assessment Apps & Branching Systems](./references/triggers-and-assessment-systems.md) — Step-by-step builds with EN + AR Ribbon paths, exact timings, Selection Pane naming conventions, silhouette masking, ClassPoint setup, and Canva branching recipe.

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

## Core Build Workflow
1. **Rename Everything First:** Open `Home > Select > Selection Pane | جزء التحديد` (`Alt + F10`) and name every trigger object cleanly (`Wrong_A`, `Correct_B`, `Btn_Next`, `item_front`, `item_back`, `Rate_1..5`).
2. **Disable Linear Advance:** On every quiz/assessment/branching slide, uncheck `Transitions > Timing > Advance Slide > On Mouse Click | عند النقر بالماوس`.
3. **Separate Choice Hit Zones:** Use individual shapes or text boxes per answer option—never one multi-line text box.
4. **Stack Companion Animations Cleanly:** Always click **`Animations > Add Animation | إضافة حركة`** when stacking a second effect, and drag companion reveals (like `Btn_Next`) directly under the winning Trigger with **`Start: With Previous`**.
5. **Test Failure Paths:** Enter `Shift + F5` and deliberately click empty slide background, wrong choices repeatedly, and `Try Again` loops before delivering.

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** rename answer buttons, covers, and rating targets in `Selection Pane` (`Alt + F10`) before opening the `Trigger` dropdown.
- **ALWAYS** use **`Animations > Add Animation | إضافة حركة`** (not the main gallery) when applying a second animation to the same object (e.g., `Exit > Fade` + `Entrance > Fade` on silhouette covers).
- **ALWAYS** right-click quiz feedback slides and choose **`Hide Slide | إخفاء الشريحة`** so linear clicking never leaks answers.
- **ALWAYS** link every `"Try Again"` button on a reusable Wrong slide to **`Insert > Action > Mouse Click > Hyperlink to: Last Slide Viewed | آخر شريحة تم عرضها`**.
- **ALWAYS** duplicate silhouette guessing-game pairs (`Ctrl + D`) *after* wiring triggers—PowerPoint copies all trigger relationships intact, then just right-click → `Change Picture`.

### NEVER DO
- **NEVER** leave `Advance Slide > On Mouse Click` enabled on quiz or branching slides—stray clicks let learners bypass questions or expose hidden answers.
- **NEVER** leave the `Next` button visible without tying its Entrance animation to the correct-answer Trigger (when mastery gating is intended).
- **NEVER** combine entry and answer-reveal animations on one presenter-led slide without triggers, or the answer may flash prematurely on click 1.
- **NEVER** try running the **ClassPoint** desktop add-in inside PowerPoint Online (requires Windows desktop PowerPoint).
- **NEVER** put small bare text links in branching Canva decks—cover each target zone with a transparent `No Color` rectangle overlay.
