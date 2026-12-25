---
name: ppt-glassmorphism-neumorphism-and-lighting
description: PowerPoint A2/A6 focal Glassmorphism lenses, Neumorphism relief accents, scrims, specular glows, shadows.
---

# Glassmorphism, Neumorphism & UI Lighting (`v9.0`)

Native **single-focal** frosted-glass lenses (`Slide background fill` + `Blur`), `#ECEFF1` soft-UI Neumorphic relief accents, contrast scrims, and specular glows — **starting surface math only, NEVER uniform card-grid templates**.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) · **Idea Bank (`8` mapped ideas):** `python scripts/pptx_toolkit/idea_bank.py --synthesize --skill ppt-glassmorphism-neumorphism-and-lighting`

## Zero-Template Mandate (`v9.0`)
Never clone `.pptx`/`.potx` templates, never call `scene_composer.py` presets, and never repeat a card/column skeleton across slides or projects. Every deck starts from a blank 16:9 canvas with Brand DNA tokens only, synthesizes bespoke A1–A6 primitives from the 830-idea bank (`idea_bank.py --synthesize`) into a validated `blueprint.json` (`blueprint_gate.py`), builds from scratch with `ooxml_primitives.py`, and must pass `anti_template_gate.py` + `office/validate.py --strict`.

## When to Use (A2 Focal Device + A6 Surface Layer)
- **Single Focal Liquid-Glass Lens:** One refracting frosted spotlight or movable Morph `!!lens` gliding over photography or a native chart.
- **Restrained Accent Relief:** One elevated/inset Neumorphic hero control or dark-scrim hero overlay (`40–60%`) on a climax beat — **NEVER** a repeated 3- or 4-card glass/neumorphic grid across multiple slides.

## Core Calibration & Guards
- **Dynamic Glass (starting math):** Blur photo copy (`Artistic Effects > Blur 30–100`, default `40`), copy blurred image to Clipboard, apply `Format Background > Picture > Clipboard`, set focal lens fill to **`Slide background fill`** + crisp specular inner rim (`<= 1–1.5 pt` white/brand tint).
- **Neumorphism (starting math):** One global light source — opposing shadows **`225°` light / `45°` dark** (`50–80%` transp., `10–22 pt` blur); adapt surface hue to Brand DNA `lt2`/`card_surface_8pct`.
- **RTL & legibility:** Flip contrast scrims (`40%→100%`) right→left for RTL heroes; stronger strokes (`>= 12 pt`, semi-bold CJK, `1.2–1.35×` spacing).
- **Verify:** WCAG AA `>= 4.5:1` over brightest photo pixel, zero black crop-handle drag on `!!lens`, note heavy blur flattens poorly in PDF/print, pass `anti_template_gate.py` + `Shift+F5`.

## Full Reference
- [glass-neumorphism-and-shadows.md](./references/glass-neumorphism-and-shadows.md) — Exact surface math, lighting table & archived skill guide.
