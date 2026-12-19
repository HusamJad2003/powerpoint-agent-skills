# Triggers, Interactive Quizzes, Assessment Apps & Branching Decks

> Every Ribbon click path uses the official Microsoft PowerPoint **English UI**, exact numeric settings, failure guards, and the **expected visual result**.

---

## 1. Animation Triggers Foundation

Triggers decouple animations from the slide's linear click order, turning *any* named shape into an independent remote control.

- **Click Path:** `Animations > Trigger > On Click of > [Object Name]`
- **3 Golden Rules:**
  1. **Rename first** in `Home > Select > Selection Pane` (`Alt + F10`) — avoid leaving generic names like `Rectangle 14` or `Oval 7`.
  2. **Never overwrite stacked effects:** Always use **`Animations > Add Animation`** (NOT the main gallery) when adding a second animation to the same object.
  3. **Group companion reactions:** Inside `Animation Pane`, drag secondary reactions (such as revealing a `Next` button or explanatory callout) *directly under* the same Trigger header and set **`Start: With Previous`**.

---

## 2. Four Interactive Quiz Architectures

### Architecture A: Single-Slide Color-Coded Trigger Feedback (With Locked `Next`)
Best for self-paced corporate training and quick knowledge checks.

1. Place a **Question Box**, **4 separate Answer Shapes** (A, B, C, D), and a **`Next` Button** (`Ctrl + K` → next question slide).
2. Open `Selection Pane` (`Alt + F10`) and rename: `Wrong_A`, `Correct_B`, `Wrong_C`, `Wrong_D`, `Btn_Next`.
3. **Wrong Answers:** Select `Wrong_A` → `Animations > Emphasis > Fill Color` (**Red**) → `Trigger > On Click of > Wrong_A`. Repeat for `Wrong_C` and `Wrong_D`.
4. **Correct Answer:** Select `Correct_B` → `Emphasis > Fill Color` (**Green**) → `Trigger > On Click of > Correct_B`.
5. **Lock `Next` Button:** Select `Btn_Next` → `Add Animation > Entrance > Zoom` (or `Appear`), set **`Start: With Previous`**, and drag it directly beneath the **`Correct_B` Trigger** inside `Animation Pane`.
6. Uncheck `Transitions > Timing > On Mouse Click` to prevent skipping.
- **Expected Visual Result:** Clicking wrong choices flashes them red while keeping `Next` hidden. Clicking the right choice turns it green and pops in `Next` to advance.
- **Optional Feedback Banner:** Add a small explanation callout (`Start: With Previous`, `Delay: 0.20 s`) under `Correct_B` to reinforce why the answer is right.

### Architecture B: Hidden Feedback Slides (Universal `Last Slide Viewed` — PDF-Safe)
Best for e-learning, classroom games, and interactive exported PDFs.

1. Create a 3-slide set: **Question Slide**, **Correct Slide** (green + `Continue`), **Wrong Slide** (red + `Try Again`).
2. **Hide Feedback Slides:** Right-click both feedback slide thumbnails → **`Hide Slide`** (shows a slashed slide number—prevents linear reveals).
3. Disable `Transitions > Timing > Advance Slide > On Mouse Click` on all quiz slides.
4. Wire answers:
   - Correct choice → `Ctrl + K` → `Place in This Document` → **Correct Slide**.
   - Wrong choices → `Ctrl + K` → **Wrong Slide**.
   - `Continue` button → next **Question Slide**.
5. **Universal Back Link:** On *every* Wrong Slide, link **`Try Again`** via **`Insert > Action > Mouse Click > Hyperlink to: Last Slide Viewed`**. *(Automatically returns players to whichever question sent them there!)*
- **Expected Visual Result:** A bulletproof non-linear quiz loop where stray clicks never reveal answers and a single Wrong template serves the entire deck.

### Architecture C: 2-Slide Game-Show Hexagon Reveal
Best for live presenter-led workshops, webinars, and town halls.

1. Insert a wide **`Hexagon`** (`Insert > Shapes > Hexagon`) for the Question (`Solid Fill`, **`50%` transparency**, **`2 pt`** matching border).
2. Insert smaller **`Hexagon`** shapes for Options A–D (**`70%` transparency**) plus mini hexagon letter badges (`A`, `B`, `C`, `D`). Style text cleanly (e.g., `Poppins SemiBold` or `Segoe UI Bold`) and group each option (`Ctrl + G`).
3. Duplicate each question slide (`Ctrl + Shift + D`) so each question has **Slide 1 (Entry)** and **Slide 2 (Reveal)**.
4. **Slide 1 (Entry):**
   - Question: `Wipe` (`From Left`, **`0.50 s`** duration).
   - Options A–D: `Fade` (`With Previous`), staggered delays at **`1.0 s`, `1.5 s`, `2.0 s`, `2.5 s`**.
5. **Slide 2 (Reveal):**
   - Apply **`Animations > Emphasis > Fill Color`** + **`Add Animation > Line Color`** (`With Previous`) — wrong choices turn **Red**, winning choice turns **Green**.
   - *(Optional Drama):* Use `Reorder Animation` in `Animation Pane` so wrong distractors turn Red *before* the Green winner highlights.
- **Expected Visual Result:** Clean staggered entrance of choices on Slide 1, followed by an unmistakable game-show Red/Green reveal on Slide 2 without accidental early spoilers.

### Architecture D: Live Audience Polling & Speed+Accuracy Leaderboard (ClassPoint)
Best for classrooms, seminars, and 20–200+ live phone participants.

1. Install desktop **`ClassPoint`** (`classpoint.io`) — adds a **ClassPoint** tab inside Windows desktop PowerPoint *(not PowerPoint Online)*.
2. Add a **`Multiple Choice`** button (or **`Word Cloud`** icebreaker) on your question slide from the **ClassPoint** tab.
3. Enter Slide Show mode (`F5` / `Shift + F5`); participants join via `classpoint.app` using the live class code.
4. Start the question with a countdown timer, close submissions, and reveal the live response bar chart.
5. Click **`Leaderboard`** to rank participants by speed and accuracy—insert it as a **permanent slide** in your deck and export detailed participant analytics to **CSV** via **`View Table`**.
- **Expected Visual Result:** Real-time audience voting, automated scoring, ranked leaderboard podium slide, and downloadable CSV grade/engagement report.

---

## 3. Assessment & Rating Apps Inside PowerPoint

Build interactive readiness surveys, coaching scorecards, or feedback rating widgets natively—no external form tools needed.

### Pattern 1: Click-to-Rate 5-Point Scale Bar (Triggered Highlight)
1. Draw 5 numbered rating pills (`1`, `2`, `3`, `4`, `5`) and name them `Rate_1` .. `Rate_5` in `Selection Pane` (`Alt + F10`).
2. Create 3 feedback/recommendation cards stacked in the exact same position (`Align Center` + `Align Middle`):
   - `Tier_Low` (for ratings 1–2 — Red/Amber accent)
   - `Tier_Mid` (for rating 3 — Blue/Amber accent)
   - `Tier_High` (for ratings 4–5 — Green accent)
3. Add **`Entrance > Appear`** (or `Fade`, `0.25 s`) to each Tier card triggered `On Click of` its matching rating pill (`Rate_1`/`Rate_2` → `Tier_Low`, etc.).
4. Add **`Add Animation > Exit > Disappear`** on the *other two* Tier cards under the **same** Trigger (`Start: With Previous`) so switching from `2` to `5` cleanly swaps the visible guidance card.
5. Highlight the active pill with `Emphasis > Fill Color` (and reset inactive pills via `Trigger`-linked overlays or duplicate slide Morph if persisting full state).
- **Expected Visual Result:** Clicking any score `1–5` instantly displays the matching diagnostic recommendation card with zero overlap.

### Pattern 2: Multi-Question Weighted Assessment (Branching Scorecard)
1. Build 3–5 diagnostic question slides, each offering **Beginner / Developing / Advanced** option cards.
2. Hyperlink (`Ctrl + K`) each path to tailored recommendation slides—or use **Slide Master** corner step indicators (`Q1 > Q2 > Q3 > Summary`) so respondents track progress.
3. Uncheck `Advance Slide > On Mouse Click` on every question slide and include a `Back / Reset` Action Button (`Hyperlink to: First Slide`).
- **Expected Visual Result:** A guided interactive self-assessment app inside PowerPoint that routes participants straight to the action plan matching their answers.

---

## 4. Click-to-Reveal Guessing Game & Shape Hiding

Turn any image, term, or KPI card into a clickable reveal/hide flashcard.

1. Place the revealed photo/answer in the **back layer**, and align a cover shape (or duplicate image) directly on top (`Shape Format > Align > Align Center` + `Align Middle`).
2. **Black Silhouette Variant:** Select the *top duplicate photo* → **`Picture Format > Corrections`** (or `Format Picture > Picture Corrections`) → set **`Brightness: -100%`** to create a crisp solid black silhouette.
3. Open `Selection Pane` (`Alt + F10`) and name both layers clearly (e.g., `item_front` and `item_back`).
4. Select `item_front` → `Animations > Exit > Fade` → **`Trigger > On Click of: item_front`**.
5. Select `item_front` again → **`Animations > Add Animation > Entrance > Fade`** → **`Trigger > On Click of: item_back`**.
6. *(Optional Answer Label)*: Tie a text callout box's `Entrance > Fade` (`Start: With Previous`) under `item_front`'s trigger and its `Exit > Fade` under `item_back`'s trigger.
7. **Fast Cloning:** Select both layers and press **`Ctrl + D`**—all Trigger links duplicate intact! Right-click each duplicated photo → **`Change Picture`** to swap content in seconds.
- **Expected Visual Result:** Clicking the black silhouette smoothly fades it away to unveil the color photo (and optional label); clicking the revealed photo brings the silhouette back.
- **Common Mistake:** Using generic names (`Picture 4`, `Oval 7`) in Selection Pane—makes pairing front/back triggers error-prone on multi-item boards.

---

## 5. Branching Presentations & Decision Decks (PowerPoint & Canva)

### PowerPoint Branching Checklist
- Organize scenarios into clear groups: `Intro` → `Choice Slide` → `Outcome A / B / C` (hidden via `Hide Slide`) → `Debrief`.
- Disable `Advance Slide > On Mouse Click` on every branching slide.
- Cover each scenario card (icon + title + caption) with a `100%` transparent rectangle (`No Outline`) linked via `Ctrl + K > Place in This Document`.
- Add a **`Retry Decision`** button linked to **`Action > Hyperlink to: Last Slide Viewed`** on dead-end outcome slides.

### Branching Quiz / Scenario in Canva (Cloud-Shareable)
1. Create a **`Presentation`** in Canva.
2. Build your **Title Page**, **Question / Decision Pages**, and dedicated **Correct / Wrong / Outcome Feedback Pages** with animated elements.
3. Over every button or clickable area, add `Elements > Shapes > Square` set to **`Color: No Color`** (transparent overlay—much easier to click than raw small text!).
4. Right-click each overlay → **`Link`** → pick the target page (`Correct`, `Wrong`, `Next Question`, or back to that specific question page).
   - *Tip:* Duplicate dedicated `Correct`/`Wrong` pages *per question* in Canva so each `Try Again` link returns cleanly to its exact source question (Canva lacks PowerPoint's `Last Slide Viewed`).
5. Click **`Present`** (top-right) and test every branch path before sharing the view link.
- **Expected Visual Result:** A smooth, linkable web-hosted branching quiz or decision game accessible from any browser without installing PowerPoint.

---

## 6. Signature Gamified Quiz Patterns & Classroom Templates

- **"Choose Your Door" 4-Door `Slide Zoom` Game (*SAHL*):**
  1. **Build sub-slides FIRST** (`Blank`, `Format Background > Apply to All`, open-door image, Eyedropper-matched bevel rounded-rect answers, `Selection Pane` names: `Correct Answer` / `Wrong Answer`).
  2. Wire `Fill Color` (Green/Red) + checkmark `Appear` (`With Previous`) + custom audio (`Effect Options > Sound > Other Sound`) triggered `On click of [Button]`.
  3. Duplicate ×3 (4 doors, shuffle answer positions).
  4. Build **Hub Slide** at top: drag all 4 sub-slides onto it (`Slide Zoom`), click **`Zoom > Change Image`** → closed-door PNGs, **`Zoom Border > No Outline`**, **`Align > Distribute Horizontally`**.
- **Character Theme Quiz (`Font Color` Triggers + Reward GIF):**
  - Uncheck **`Transitions > On Mouse Click`** on all slides; add intro audio (`Hide During Show`, `Start: Automatically`).
  - Overlay `No Fill / No Outline` trigger zones over signs, animate **`Font Color`** (Green/Red) + custom audio, add **`Exit > Disappear/Fade` (`After Previous`)** on character + **`Add Animation`** revealing a celebratory GIF reward + dedicated `Next` arrow button!
- **3D Treasure Island Map-Piece Quiz (`Engez PPT` Pattern):** Leave locked intro slides (`1–3`) untouched; customize questions (`5–7`); bind wrong-answer **`Random Bars`** + sound trigger; to expand, **duplicate Slide 7** (not earlier slides!) and increment the map-piece counter (`3` → `4`).
- **Hide Shape on Click (Self-Trigger):** Apply `Exit > Fade/Disappear` → **`Trigger > On Click of: [Same Shape Name]`** — instant reveal tiles without extra layers.
- **External Free Game Packs (`Enable Editing`):** Always click **`Enable Editing`** out of Protected View before replacing template placeholder questions, and test 1 full question flow in `Shift+F5`!
