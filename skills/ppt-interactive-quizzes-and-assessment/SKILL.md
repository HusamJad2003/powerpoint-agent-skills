---
name: ppt-interactive-quizzes-and-assessment
description: Interactive PowerPoint quizzes, Triggers, hidden feedback, scorecards, ClassPoint, branching.
---

# Interactive Quizzes & Assessment

Self-paced native **Trigger quizzes**, Hidden Feedback slides, scorecards, silhouette games, **ClassPoint** polls, and Canva branching.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md)

## When to Use
- E-learning checks (`5–10` Qs, `4` options), mastery-gated `Next` buttons, or PDF-safe `Last Slide Viewed` feedback loops.
- 2-slide Game-Show Hexagon reveals, silhouette click-to-reveal guessing games, or live audience leaderboards (ClassPoint = Windows Desktop only).

## Core Rules & Guards
- **Accessibility:** Pair **color + icon/label** (never color-only green/red); WCAG `>= 4.5:1`; disable `Advance Slide > On Mouse Click`.
- **Feedback safety:** Mark feedback slides **`Hide Slide`** so linear stepping never leaks answers; stack animations via **`Animations > Add Animation`**.
- **RTL & IDs:** Mirror answer grids right→left, place `Next` bottom-left, keep `Selection Pane` IDs ASCII (`Wrong_A`, `Correct_B`, `Btn_Next`, `Rate_1..5`), `20–35%` expansion, zero `byChar` on cursive titles.
- **Verify:** `Shift+F5` empty clicks, repeated wrong clicks, `Try Again`/`Last Slide Viewed` loops, `Next` hidden until right, silhouette toggles on 2 items.

## Full Reference
- [triggers-and-assessment-systems.md](./references/triggers-and-assessment-systems.md) — Trigger patterns, scorecards, ClassPoint notes & archived skill guide.
