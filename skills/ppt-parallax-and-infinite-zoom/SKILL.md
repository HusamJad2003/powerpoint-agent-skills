---
name: ppt-parallax-and-infinite-zoom
description: >-
  Multi-layer PowerPoint parallax cloud/scroll reveals (Remove Background cutouts),
  Split-Crop broadcast titles (Paste as Picture + Crop), Newspaper Zoom, and chained
  Infinite Zoom Morph transitions.
---

# Parallax Reveals, Split-Crop Titles & Infinite Zoom

Create broadcast-grade camera depth illusions — where titles glide behind mountain peaks, clouds part across the frame, headlines slice out of a laser line, and slides zoom endlessly into each other — purely inside PowerPoint.

Read [parallax-and-split-crop-recipes.md](./references/parallax-and-split-crop-recipes.md) for exact Z-order layer stacks, Foreground Mountain Cutout + atmospheric mist reveal, Earth-to-Clouds-to-Vintage-Postcard Infinite Zoom chain, scale deltas, auto-advance settings, and troubleshooting.

---

## Technique Selector

| Desired Visual Result | Technique | Key Timing |
| --- | --- | --- |
| Headline rises from *behind* a mountain/building + drifting clouds | **3-Layer Cutout Parallax + PNG Clouds** | `Morph 1.50 – 5.00 s` |
| Editorial scroll down/up with slow horizon drift | **Scrolling Parallax (`Ctrl + G` content)** | `Morph 1.25 – 2.00 s` |
| Title & subtitle slice cleanly out of a horizontal line | **Split-Crop Title Reveal (`Paste as Picture`)** | `Line Fly In 1.00 s` -> `After 00:00.00` -> `Morph 1.00 s` |
| Continuous deep dive through a map/screen/newspaper | **Infinite Zoom + `Slide Zoom`** | `Morph 1.00 – 1.50 s`, `After: 00:01.00` |
| Deep-space planet punch-through to vintage destination card | **Earth → Clouds → Vintage Postcard Chain** | `4` slides, `After: 00:00.00`, `Morph 1.25–1.50 s` |

---

## Parallax Golden Rule

> **Differential speed creates depth!** Never move every layer by the exact same distance or scale.
> - **Background (`BG`):** `1.0×` drift (`Scale 100% → 106%`)
> - **Midground / Title (`Mid`):** `1.6×` drift (rises behind cutout)
> - **Foreground Cutout (`FG`):** `2.2×` drift (`Scale 100% → 114%`, `Ctrl + Shift` center-scale)

---

## Official Microsoft Reference

- [Morph transition: Tips and tricks](https://support.microsoft.com/en-us/office/morph-transition-tips-and-tricks-bc7f48ff-f152-4ee8-9081-d3121788024f)

---

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** keep the exact Z-order: `[Full Photo] → [Title Text] → [Cutout Foreground] → [PNG Clouds]`.
- **ALWAYS** hide (never delete) original editable text boxes in **Selection Pane** after **`Paste as Picture`** for Split-Crop titles.
- **ALWAYS** uncheck **`On Mouse Click`** and set **`Transitions > Advance Slide > After`** on auto-playing Split-Crop intro or Infinite Zoom bridge slides.
- **ALWAYS** turn off default reflections on `Slide Zoom` thumbnails (`Zoom > Zoom Effects > Reflection > None`).
- **ALWAYS** drag PNG clouds off-canvas along **4 different diagonal angles** for natural convergence.

### NEVER DO
- **NEVER** try to crop a live editable text box in PowerPoint — crop works strictly on **Pictures**.
- **NEVER** move background, midground, and foreground layers by identical distances — kills the 3D parallax illusion completely.
- **NEVER** place hero text *above* the cutout foreground layer — it won't emerge from behind the subject.
- **NEVER** leave **`On Mouse Click`** checked on an auto-zoom transition slide — stalls the Infinite Zoom chain.
- **NEVER** forget that looping media clips pause during a Morph transition and resume only after completion.

---

## Protocol & Verification Gate

Follow [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) for multilingual execution, 2-round intake (Fast-Track skip + Pre-Build Brief), and Anti-AI-Slop rules.

- **Intake focus:** Confirm (1) illusion (3-layer cutout parallax, scrolling parallax, Split-Crop broadcast title, Newspaper/Screen Infinite Zoom, Earth→Clouds→Postcard chain), (2) high-res `16:9` photos/cutouts/clouds, (3) title/scrim/laser accent HEX + display font, (4) language/headline/hidden backup, (5) speeds (`BG 1.0× / Mid 1.6× / FG 2.2×`), Morph (`1.25–5.00 s` drift / `1.00–1.50 s` zoom), `After 00:00.00` auto-advance, reverse zoom, (6) live keynote/kiosk/GIF GPU limits.
- **Script-safe Split-Crop & RTL:** Finalize spelling, diacritics, and RTL shaping *before* `Paste as Picture` — keep original editable box **hidden** (`Eye` off) underneath; pad top/bottom crops for tall Arabic/Indic/CJK glyphs; mirror horizontal drift, laser entry, and postcard order right→left; never use `byChar` on cursive titles.
- **Verify:** `Selection Pane` Z-order (`Full Photo -> Title -> Cutout FG -> PNG Clouds`), differential center-scaling (`Ctrl+Shift`), `On Mouse Click` off + `Advance Slide > After` set on bridges, `Slide Zoom` reflection = `None`, 4 varied cloud exit vectors, tested live (`F5`). Handoff via [`powerpoint-studio-orchestrator`](../powerpoint-studio-orchestrator/SKILL.md).
