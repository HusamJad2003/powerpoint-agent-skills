# Mobile, Tablet Touch-UX & Web-Browser PowerPoint Playbook

> Actionable workflows for building and presenting reliably on smartphones, iPads/tablets, and `PowerPoint.new` in the browser.

---

## 1. Smartphone PowerPoint Authoring Workflow (iOS & Android)

Based on PowerPoint Mobile's desktop-parity feature set (*Mohamed Daoud*):

1. **Create / Open Cleanly:** Launch PowerPoint Mobile → choose `Blank` or a lightweight cloud template (`OneDrive` sync keeps desktop + phone in lockstep).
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
