---
name: ppt-mobile-tablet-and-web-decks
description: >-
  Designs and builds smooth, touch-friendly PowerPoint decks across iOS, Android,
  iPad tablets, and browser-based PowerPoint Online (PowerPoint.new): mobile
  PowerPoint toolbar workflows (images, tables, charts, audio/video, speaker
  notes, uniform subtle top-row transitions), tablet-friendly persistent left
  icon navigation bars with generous tap targets, cross-platform interactive
  pill toggles (Android/iPad/Desktop Line + Wipe + 0.5 s delay), browser
  fallback when older desktop PowerPoint blocks add-ins like ChatGPT for
  PowerPoint, and Canva mobile quick spin-wheel generation. Use when creating,
  editing, or presenting decks on smartphones, tablets, or web browsers.
---

# PowerPoint Mobile, Tablet & Web-Browser Workflows

Ensure decks stay **sharp, tappable, and glitch-free** when created or presented on **iOS / Android phones, iPads, touch tablets, and PowerPoint Online (`PowerPoint.new`)** — where hover states, custom desktop add-ins, and heavy 3D transitions fall short.

## When to Use This Skill
- Creating or finishing a presentation directly inside the **Microsoft PowerPoint Mobile app** (iOS/Android).
- Designing **tablet-friendly touch navigation** (fixed left/right icon rail with large hit areas for presenters walking a room with an iPad!).
- Building **cross-platform interactive pill toggles** tested across Android, iPad, and Desktop.
- Falling back to **`PowerPoint.new` / PowerPoint Online** when desktop PowerPoint is missing or too old for modern add-ins (e.g., `ChatGPT for PowerPoint`).
- Spinning up a quick mobile classroom wheel via **Canva iOS/Android `Apps > Wheel`** when desktop PowerPoint isn't handy.

## Progressive Disclosure Reference
- [Mobile, Tablet Touch-UX & Web-Browser PowerPoint Playbook](./references/mobile-tablet-and-web-recipes.md) — Smartphone parity workflow, uniform top-row transition rule, tablet icon-bar tap-target specs, cross-platform pill toggle timing (`1.0 s` Line + `1.0 s` Wipe + `0.5 s` delay), `PowerPoint.new` add-in fallback, and touch-safe vs desktop-only feature matrix.

## Universal Language & Script Execution
- **Mirrors User Language:** Execute copy, speaker notes, and UI explanations in the user's language (LTR, RTL, CJK, Indic, BiDi).
- **RTL Tablet Navigation Rail:** For Arabic, Hebrew, Persian, and Urdu decks on tablets, place the **persistent icon bar on the RIGHT edge** (thumb-reachable for natural RTL reading flow!) instead of the left.
- **Mobile Font Safety:** Mobile iOS/Android PowerPoint lacks niche local fonts (e.g., `Hanson`, `Avenir Next`, `Futura Condensed`). Use **cloud/system-safe fonts** (`Segoe UI`, `Aptos`, `Arial`, `Calibri`, `Noto Sans`, `Dubai` / embedded fonts) so slides never reflow weirdly on a phone!

## Mandatory Interactive Discovery Interview (Ask Before Building)
Before designing a mobile/tablet/web deck, ask these **5 compact questions** in the user's language:
1. **Primary device(s)?** Smartphone authoring (iOS/Android), iPad/tablet live presenter control, browser (`PowerPoint.new`), or mixed Desktop + Mobile viewers? *(Default: mixed Desktop + Tablet/Mobile compatibility)*
2. **Interaction mode:** Pure touch navigation (fixed icon rail / tap buttons), linear mobile pitch, or quick browser AI-assisted draft? *(Default: touch-safe tap navigation — **NO** `Mouse Over` hover!)*
3. **Language, script & safe fonts:** Output language and LTR/RTL direction? Need guaranteed rendering without desktop fonts installed? *(Default: prompt language + cross-platform system/cloud fonts)*
4. **Content elements:** Tables, charts, speaker notes, embedded audio/video, or interactive toggle pills? *(Default: clean cards, 1 visual per slide, embedded Speaker Notes)*
5. **Transition style & offline needs:** Subtle uniform transitions (top-row effects), light `Morph`, or offline local playback? *(Default: restrained uniform top-row transitions across every slide)*

- **Fast-Track Rule:** On **`"use recommended defaults"`**, echo choices in 4 lines and build with cross-platform touch-safe settings.
- **Pre-Build Confirmation Brief:** List target devices, font safety choice, tap-target size, transition rule, and unsupported desktop-only features intentionally excluded.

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

## Craft & Verification Gate
- **Anti-AI-Slop Standard:** Ban tiny microscopic `< 0.5 cm` tap icons impossible to hit on a tablet, jarring random 3D flip transitions between every phone slide, `Mouse Over` hover menus shipped to iPad users, and unembedded obscure desktop fonts that shatter layout on Android/iOS.
- **Post-Build Verification Checklist:**
  1. Every tap icon/button uses a **generous invisible hit-box** (`>= 44–48 pt` / `1.5+ cm` visual zone) with **zero coordinate drift** across slides.
  2. Transitions stick to **consistent subtle top-row effects** (zero mixed flashy flips).
  3. Zero `Mouse Over` triggers anywhere in a touch-targeted deck — **`Mouse Click` only!**
  4. Fonts tested against cross-platform safe list (or embedded via desktop PowerPoint before sharing).
  5. Speaker Notes verified cleanly readable on mobile Presenter View.
- **Multi-Skill Handoff:** Combine with desktop-built interactive menus in [`ppt-slide-zoom-and-website-navigation`](../ppt-slide-zoom-and-website-navigation/SKILL.md), motion choreography in [`ppt-motion-paths-and-looping-animations`](../ppt-motion-paths-and-looping-animations/SKILL.md), or AI pipelines in [`ppt-ai-presentation-pipelines`](../ppt-ai-presentation-pipelines/SKILL.md).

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
