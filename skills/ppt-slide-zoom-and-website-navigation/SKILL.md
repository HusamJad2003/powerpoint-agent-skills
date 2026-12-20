---
name: ppt-slide-zoom-and-website-navigation
description: PowerPoint Summary/Section/Slide Zoom hubs, sidebar drawers, Morph bars, Hover Zoom.
---

# Slide Zoom & Website-Style Navigation

Non-linear, app-like PowerPoint decks: Summary/Section/Slide Zoom hubs, sliding drawers, Morph icon docks, and Hover Zoom.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md)

## When to Use
- Interactive executive dashboards, kiosks, portfolios, or clickable web-style prototypes (`4–6` top sections + `Return to Zoom`).
- Collapsible sidebar menus (Motion Path sliding or Fade toggle), persistent Morph icon bars, ScreenTips, and invisible hit zones.

## Core Rules & Guards
- **Hub hygiene:** Uncheck `Advance Slide > On Mouse Click` on every hub/menu slide; use `>= 44 px` invisible hit zones; disable `Mouse Over` on touch/tablet decks (`Mouse Click` only!).
- **Motion defaults:** `0.50 s` Morph icon bar · `0.40 s` `Shift`-locked sliding drawer · remove default Zoom frames/reflections.
- **RTL & ASCII IDs:** Mirror drawers to **right edge** (invert X-offsets), place Morph docks/Home on leading edge, flip arrows; keep `Selection Pane` IDs ASCII (`Btn_Menu`, `Drawer_Panel`, `Hit_Home`); budget `20–35%` expansion, `1.25–1.35×` CJK height, no `byChar` on cursive.
- **Verify:** `Shift+F5` every tile/drawer/Home button + verify internal hyperlinks survive PDF export.

## Full Reference
- [zoom-and-sidebar-ux.md](./references/zoom-and-sidebar-ux.md) — Hub patterns, drawer rigs, Hover Zoom & archived skill guide.
