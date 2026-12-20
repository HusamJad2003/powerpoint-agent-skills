---
name: ppt-mobile-tablet-and-web-decks
description: >-
  Touch-friendly PowerPoint decks for iOS, Android, iPad, and PowerPoint.new web:
  mobile toolbar, persistent icon bars, cross-platform pill toggles (Line + Wipe +
  0.5 s), add-in fallback, Canva mobile.
---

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
- [Mobile, Tablet Touch-UX & Web-Browser PowerPoint Playbook](./references/mobile-tablet-and-web-recipes.md) — Smartphone parity workflow, uniform top-row transition rule, tablet icon-bar tap-target specs, cross-platform pill toggle timing (`1.0 s` Line + `1.0 s` Wipe + `0.5 s` delay), `PowerPoint.new` add-in fallback, and touch-safe vs desktop-only feature matrix.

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

Follow [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) for multilingual execution, 2-round intake (Fast-Track skip + Pre-Build Brief), and Anti-AI-Slop rules.

- **Intake focus:** Confirm (1) devices (iOS/Android/iPad/`PowerPoint.new`/mixed), (2) touch nav vs. linear vs. browser draft (**NO** `Mouse Over`), (3) language/RTL & safe fonts, (4) tables/charts/notes/media/pill toggles, (5) uniform subtle top-row transitions / light `Morph` / offline needs.
- **Mobile RTL & fonts:** Anchor persistent tablet icon bar on the **RIGHT edge** for RTL thumb reach; stick to cloud/system-safe fonts (`Segoe UI`, `Aptos`, `Arial`, `Calibri`, `Noto Sans`, `Dubai` or embedded — avoid `Hanson`, `Avenir Next`, `Futura Condensed`).
- **Verify:** Invisible tap hit-boxes `>= 44–48 pt` (`1.5+ cm`) with zero coordinate drift across slides, uniform top-row transitions, zero `Mouse Over` triggers (`Mouse Click` only), verified fonts & mobile Presenter View Speaker Notes. Pair with [`ppt-slide-zoom-and-website-navigation`](../ppt-slide-zoom-and-website-navigation/SKILL.md), [`ppt-motion-paths-and-looping-animations`](../ppt-motion-paths-and-looping-animations/SKILL.md), or [`ppt-ai-presentation-pipelines`](../ppt-ai-presentation-pipelines/SKILL.md).
