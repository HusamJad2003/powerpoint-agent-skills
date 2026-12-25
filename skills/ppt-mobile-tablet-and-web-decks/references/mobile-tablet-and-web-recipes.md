# Mobile, Tablet Touch-UX & Web-Browser PowerPoint Playbook

> Actionable workflows for building and presenting reliably on smartphones, iPads/tablets, and `PowerPoint.new` in the browser.

---

## 1. Smartphone PowerPoint Authoring Workflow (iOS & Android)

Based on PowerPoint Mobile's desktop-parity feature set (*Mohamed Daoud*):

1. **Create / Open Cleanly:** Launch PowerPoint Mobile → choose **`Blank`** (`16:9`) and apply Brand DNA tokens only — never start from mobile or cloud templates (`OneDrive` sync keeps desktop + phone in lockstep).
2. **Build Core Slide Elements:** Use the mobile bottom toolbar to insert:
   - **Images** (crop cleanly to `16:9` ratio before positioning)
   - **Tables** & **Charts** (keep rows compact for phone-screen legibility)
   - **Audio / Video** clips (verify `.mp4` `H.264` compatibility)
   - **Speaker Notes** (draft concise talking cues right inside the mobile notes pane!)
3. **Transition Discipline:** Open **`Transitions`** on mobile and pick **one clean, subtle effect from the top row** (e.g., `Fade`, `Push`, `Wipe`) and keep it uniform across slides.
4. **Avoid:** Mixing flashy 3D flip/cube transitions on every consecutive slide on mobile devices.

---

## 2. Tablet-Friendly Persistent Icon Navigation Rail

Turns a 5+ slide deck into a responsive, thumb-friendly **tablet app bar** (*One Skill PPT*):

1. Build your content slides (e.g., `5` slides), holding **`Shift`** in the thumbnail strip to organize/select consistently.
2. Place a **persistent vertical icon rail** flush along the **left edge** (LTR) — or **right edge** (RTL decks!).
3. **Lock Exact Coordinates:** Copy-paste the rail **after** assigning hyperlinks (`Ctrl+K` / `Slide Zoom`) and verify exact `(X, Y, W, H)` parity across every slide — even `0.2 cm` drift destroys the fixed-app illusion!
4. **Generous Touch Hit-Areas:** Attach links to **transparent borderless overlay rectangles** (`No Fill`, `No Outline`, minimum **`1.5 cm × 1.5 cm`** / `~44–48 pt` square!) centered over each icon so presenters never mis-tap while walking a room.
5. **Active State Visual:** Active icon at `0%` transparency (accent/white pill behind it); inactive icons muted (`60%–75%` transparency).

---

## 3. Cross-Platform Interactive Pill Toggle (Android / iPad / Desktop)

Clean expanding pill CTA tested across mobile, tablet, and desktop (*Enix Tutorials*):

1. Use a **`Blank`** layout with a styled **`Format Background`**.
2. Draw a **`Circle`** (`Shift`-drag for 1:1 ratio) and a **`Rounded Rectangle`** pill directly behind it (`Send to Back`).
3. Duplicate the circle (`Ctrl+D`), fill with accent color (e.g., `#EF4444` red or brand accent), and apply **`Animations > Add Animation > Motion Paths > Lines`** (`Effect Options > Right`, **`Duration: 1.00 s`**).
4. Apply **`Animations > Wipe`** (**`From Left`**, **`Start: With Previous`**, **`Duration: 1.00 s`**) to the rounded rectangle pill + subtle **`3-D Format`** shadow/depth.
5. Add label text (**`Montserrat`**, **`54 pt`** — or system sans if mobile fonts aren't installed!) with **`Wipe` (`From Left`, `Start: With Previous`, `Duration: 1.00 s`, `Delay: 0.50 s`)**.
6. Name every part clearly in **`Selection Pane`** (`Alt+F10`) before duplicating or attaching triggers.
- **Why the `0.50 s` Delay Matters:** It lets the background pill expand smoothly *before* the title text wipes in, preventing text from revealing over empty canvas.

---

## 4. Browser Quick-Start & Older-Office Fallback (`PowerPoint.new`)

1. **Zero-Install Launch:** Type **`PowerPoint.new`** directly into any browser address bar to create a blank cloud presentation instantly in PowerPoint for the Web (*Kevin Stratvert*).
2. **Older Desktop Office Workaround (`ChatGPT for PowerPoint` Add-in):**
   - When an older desktop PowerPoint version blocks installing `ChatGPT for PowerPoint` (`Insert > Add-ins`), **do not troubleshoot the old MSI build** — open **PowerPoint Online** → **`Create Blank Presentation > Add-ins`** → search `ChatGPT` → click **`Add > Continue`**.
   - Generate from **Topic**, **Text**, **YouTube link**, or **File** directly in the free browser session, then download `.pptx` for desktop polish!
3. **Word-for-the-Web 1-Click Draft:** Use `office.com` Word for the Web (`File > Export > Export to PowerPoint presentation`) whenever drafting from a structured document without Desktop Copilot.

---

## 5. Canva Mobile App Quick Spin Wheel (Zero-Laptop Classroom Fallback)

When running a workshop or classroom activity from a phone/tablet without desktop PowerPoint (*عزيز للمونتاج*):

1. Open **Canva** (iOS/Android), select custom slide dimensions, and add a clean background/frame.
2. Tap **`Apps`** on the bottom toolbar → search **`Wheel`** → open the wheel generator app.
3. Clear sample entries and type **one participant name per line** *(never comma-separated on one line!)*.
4. Pick a wheel style → tap **`Generate Wheel`** → tap the blue center circle live to spin.
- **Note:** If you need native offline `.pptx` spinning wheels, use [`ppt-spinning-wheel-and-3d-games`](../../ppt-spinning-wheel-and-3d-games/SKILL.md).

---

## 6. Mobile & Touch Font-Safety Checklist
- Prefer **cross-platform system / cloud fonts**: `Segoe UI`, `Aptos`, `Arial`, `Calibri`, `Georgia`, `Dubai` (Arabic), `Noto Sans` (when embedded).
- Embed fonts from **desktop PowerPoint** before distributing (`File > Options > Save > Embed fonts in the file` — choose *"Embed all characters"* if collaborators will edit on other devices).
- Test every touch deck with **real clicks/taps** (never rely on desktop hover behavior) and check `16:9` margins inside a phone viewport so corner logos stay legible.

---

<!-- ARCHIVED_FULL_SKILL_DETAILS_V7 -->
## Quick Reference Appendix (Archived Verbatim from `SKILL.md`)

# PowerPoint Mobile, Tablet & Web-Browser Workflows

Ensure decks stay **sharp, tappable, and glitch-free** when created or presented on **iOS / Android phones, iPads, touch tablets, and PowerPoint Online (`PowerPoint.new`)** — where hover states, custom desktop add-ins, and heavy 3D transitions fall short.

---

## When to Use This Skill
- Creating or finishing a presentation directly inside the **Microsoft PowerPoint Mobile app** (iOS/Android).
- Designing **tablet-friendly touch navigation** (fixed left/right icon rail with large hit areas for presenters walking a room with an iPad!).
- Building **cross-platform interactive pill toggles** tested across Android, iPad, and Desktop.
- Falling back to **`PowerPoint.new` / PowerPoint Online** when desktop PowerPoint is missing or too old for modern add-ins (e.g., `ChatGPT for PowerPoint`).
- Spinning up a quick mobile classroom wheel via **Canva iOS/Android `Apps > Wheel`** when desktop PowerPoint isn't handy.

---

## Progressive Disclosure Reference
- [Mobile, Tablet Touch-UX & Web-Browser PowerPoint Playbook](./mobile-tablet-and-web-recipes.md) — Smartphone parity workflow, uniform top-row transition rule, tablet icon-bar tap-target specs, cross-platform pill toggle timing (`1.0 s` Line + `1.0 s` Wipe + `0.5 s` delay), `PowerPoint.new` add-in fallback, and touch-safe vs desktop-only feature matrix.

---

## Desktop vs. Mobile / Tablet / Web Compatibility Matrix
| Feature | Desktop (M365) | Tablet (iPad / Android) | Phone App | `PowerPoint.new` (Web) |
| :--- | :---: | :---: | :---: | :---: |
| **Tables, Charts, Notes, Audio/Video** | Full | Full | Supported | Full |
| **Uniform Top-Row Transitions (`Fade`/`Push`/`Wipe`)** | Full | Full | **Best choice** | Full |
| **Persistent Tap-Icon Rail (`Hyperlink` / `Slide Zoom`)** | Full | **Best choice** | Supported | Supported |
| **Interactive Pill Toggle (`Line` + `Wipe`)** | Full | **Supported** | Playable | Partial verify |
| **`Mouse Over` Hover Zoom** | Full | **FAILS (no hover!)** | **FAILS** | **FAILS** |
| **Complex `Merge Shapes` / `Edit Points`** | Full | Limited/Absent | **Absent** | Limited |
| **Custom Local `.glb` + VBA Macros (`.pptm`)** | Full | No VBA | No VBA | No VBA |
| **Modern Web Add-ins (`ChatGPT for PowerPoint`)** | M365 only | Limited | No | **Yes (free fallback!)** |

---

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** keep mobile slide transitions **uniform and subtle** (PowerPoint Mobile **top-row** transitions).
- **ALWAYS** keep persistent tablet navigation bar coordinates **locked identically** on every slide (`x, y, w, h` exact match!) with generous tap targets.
- **ALWAYS** use **`Mouse Click`** hyperlinks (never `Mouse Over`) on any deck opened on iPad, Android, or touchscreen kiosks.
- **ALWAYS** switch to **`PowerPoint.new` / PowerPoint Online** when an older desktop Office build rejects a modern web add-in such as `ChatGPT for PowerPoint`.
- **ALWAYS** place **one participant name per line** when generating quick wheels in Canva Mobile (`Apps > Wheel`).

### NEVER DO
- **NEVER** mix jarring, inconsistent 3D flip/cube transitions across consecutive slides on mobile PowerPoint.
- **NEVER** ship `Mouse Over` hover-zoom menus to tablet or smartphone audiences (touchscreens have no hover event!).
- **NEVER** shift a fixed left/right icon menu by even a few pixels between slides — it kills the native app-bar illusion.
- **NEVER** separate names with commas on one line inside Canva Mobile's `Apps > Wheel` generator.
- **NEVER** expect desktop VBA macros (`.pptm`) or `Merge Shapes` authoring inside smartphone PowerPoint.

---

## Protocol & Verification Gate

Follow [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) for multilingual execution, 2-round intake (Fast-Track skip + Pre-Build Brief), and Anti-AI-Slop rules.

- **Intake focus:** Confirm (1) devices (iOS/Android/iPad/`PowerPoint.new`/mixed), (2) touch nav vs. linear vs. browser draft (**NO** `Mouse Over`), (3) language/RTL & safe fonts, (4) tables/charts/notes/media/pill toggles, (5) uniform subtle top-row transitions / light `Morph` / offline needs.
- **Mobile RTL & fonts:** Anchor persistent tablet icon bar on the **RIGHT edge** for RTL thumb reach; stick to cloud/system-safe fonts (`Segoe UI`, `Aptos`, `Arial`, `Calibri`, `Noto Sans`, `Dubai` or embedded — avoid `Hanson`, `Avenir Next`, `Futura Condensed`).
- **Verify:** Invisible tap hit-boxes `>= 44–48 pt` (`1.5+ cm`) with zero coordinate drift across slides, uniform top-row transitions, zero `Mouse Over` triggers (`Mouse Click` only), verified fonts & mobile Presenter View Speaker Notes. Pair with [`ppt-slide-zoom-and-website-navigation`](../../ppt-slide-zoom-and-website-navigation/SKILL.md), [`ppt-motion-paths-and-looping-animations`](../../ppt-motion-paths-and-looping-animations/SKILL.md), or [`ppt-ai-presentation-pipelines`](../../ppt-ai-presentation-pipelines/SKILL.md).
