---
name: ppt-spinning-wheel-and-3d-games
description: PowerPoint spinning wheels, 8-slice Morph menus, flip cards, and 3D dice games.
---

# Spinning Wheels, Flip Cards & 3D Games

Zero-wobble Pie-Chart Wheels of Fortune, 8-slice Morph menus, 3D flipping cards, and **6-layer 3D dice** games.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md)

## When to Use
- Workshops, raffles, icebreakers, classroom gamification (offline desktop or ClassPoint/web wheels for `30+` live users).
- Rotating circular navigation menus with ungrouped hamburger icons or editorial 3D bio/photo flip cards.

## Core Mechanics & Guards
- **Zero-wobble wheel:** Put equal `1`s in Col B (`8–12` slices), **`Cut > Paste as Picture`** to flatten center pivot, run **`0.50 s` `Spin` (`Until Next Click`)** + same-Trigger **`Appear` brake** (stacked via `Add Animation`).
- **Morph & dice:** `1.00 s` 8-slice Morph menu · `2.00 s` 180° flip card (Morph on **both** slides!) · `dice 1..6` cycling · `On Mouse Click` off.
- **RTL & ASCII IDs:** Mirror 8-slice pointer/reading order, `rtl="1"` card backs, check radial clearance *pre-flatten*, keep IDs ASCII (`Btn_Spin`, `Wheel_Pic`, `Anchor`, `Btn_Roll`, `dice 1..6`), zero `byChar` on cursive.
- **Verify:** `5+` consecutive `Shift+F5` spin/stop clicks checking zero wobble and top-pointer clarity.

## Full Reference
- [wheel-dice-and-cards.md](./references/wheel-dice-and-cards.md) — Exact spin rigs, 3D dice layers, web wheels & archived skill guide.
