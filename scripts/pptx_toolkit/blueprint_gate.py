#!/usr/bin/env python3
"""Pre-build Bespoke Visual Blueprint Contract validator (v9.0).

Must pass BEFORE writing a single line of slide-generation code.
Enforces:
  1. Valid schema & non-empty content_metaphor / unswappable_rationale (no placeholders or generic '3 cards').
  2. Every synthesized_idea_id exists in data/powerpoint_ideas_bank.json (2-3 per slide).
  3. Cross-category synthesis (>=4 of 7 creative categories for decks with >=4 slides).
  4. Unique (A1_spatial_topology, A2_visual_focal_device) per unrelated slide (exempts same morph_group_id).
  5. Primitive repeat ceiling (no single A1 or A2 > max(2, ceil(slides * 0.25))).
  6. Cross-project history diversity against .ppt_history.jsonl.

Usage:
    python scripts/pptx_toolkit/blueprint_gate.py blueprint.json [--bank ...] [--history ...] [--strict]
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any

_SCRIPT_DIR = Path(__file__).resolve().parent
_REPO_ROOT = _SCRIPT_DIR.parent.parent
_DEFAULT_BANK = _REPO_ROOT / "data" / "powerpoint_ideas_bank.json"
_DEFAULT_HISTORY = _REPO_ROOT / ".ppt_history.jsonl"

_BANNED_PLACEHOLDER_RE = re.compile(
    r"(\[replace|\[insert|\[fill|\btodo\b|\btbd\b|\blorem\b|\bxxx\b|template\s*os|"
    r"^\s*3\s*cards?\s*$|^\s*bullet\s*list\s*$|^\s*standard\s*layout\s*$)",
    re.IGNORECASE,
)

REQUIRED_PRIMITIVE_KEYS = (
    "A1_spatial_topology",
    "A2_visual_focal_device",
    "A3_motion_ooxml_mechanic",
    "A4_typography_treatment",
    "A5_data_narrative_form",
    "A6_surface_lighting_layer",
)


def _load_history(history_path: Path, last_n: int = 10) -> tuple[set[str], set[tuple[str, str]]]:
    if not history_path.is_file():
        return set(), set()
    ids: set[str] = set()
    pairs: set[tuple[str, str]] = set()
    for ln in history_path.read_text(encoding="utf-8").splitlines()[-last_n:]:
        ln = ln.strip()
        if not ln:
            continue
        try:
            rec = json.loads(ln)
        except json.JSONDecodeError:
            continue
        ids.update(rec.get("idea_ids") or [])
        for p in rec.get("a1_a2_pairs") or []:
            if isinstance(p, list) and len(p) == 2:
                pairs.add((str(p[0]), str(p[1])))
    return ids, pairs


def validate_blueprint(
    bp: dict[str, Any],
    bank: dict[str, Any],
    history_path: Path = _DEFAULT_HISTORY,
) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    slides = bp.get("slides")
    if not isinstance(slides, list) or not slides:
        return ["blueprint.json must contain a non-empty 'slides' list."], []

    bank_by_id = {x["id"]: x for x in bank.get("ideas", [])}
    seen_pairs: dict[tuple[str, str], tuple[int, str | None]] = {}
    a1_counts: Counter[str] = Counter()
    a2_counts: Counter[str] = Counter()
    a6_counts: Counter[str] = Counter()
    cats_covered: set[str] = set()
    all_idea_ids: list[str] = []
    all_pairs: list[tuple[str, str]] = []

    max_prim_repeat = max(2, math.ceil(len(slides) * 0.25))

    for i, s in enumerate(slides, 1):
        s_idx = s.get("slide_index", i)
        title = str(s.get("action_title") or "").strip()
        metaphor = str(s.get("content_metaphor") or "").strip()
        rationale = str(s.get("unswappable_rationale") or "").strip()
        morph_grp = s.get("morph_group_id")

        if not title or _BANNED_PLACEHOLDER_RE.search(title):
            errors.append(f"Slide {s_idx}: missing or placeholder 'action_title'.")
        if len(metaphor) < 12 or _BANNED_PLACEHOLDER_RE.search(metaphor):
            errors.append(f"Slide {s_idx}: 'content_metaphor' must be a concrete bespoke metaphor (>=12 chars, no placeholders/generic cards).")
        if len(rationale) < 20 or _BANNED_PLACEHOLDER_RE.search(rationale):
            errors.append(f"Slide {s_idx}: 'unswappable_rationale' must explain why this geometry cannot be swapped (>=20 chars).")

        prims = s.get("primitives") or {}
        missing_keys = [k for k in REQUIRED_PRIMITIVE_KEYS if not str(prims.get(k) or "").strip()]
        if missing_keys:
            errors.append(f"Slide {s_idx}: missing primitive keys {missing_keys}.")
        else:
            a1 = str(prims["A1_spatial_topology"]).strip()
            a2 = str(prims["A2_visual_focal_device"]).strip()
            a6 = str(prims["A6_surface_lighting_layer"]).strip()
            pair = (a1, a2)
            all_pairs.append(pair)
            a6_counts[a6] += 1

            if pair in seen_pairs:
                prev_idx, prev_grp = seen_pairs[pair]
                if not (morph_grp and prev_grp and morph_grp == prev_grp):
                    errors.append(
                        f"Slide {s_idx}: duplicate (A1, A2) tuple {pair} already used on Slide {prev_idx} "
                        "(assign distinct primitives or link intentional Morph continuity via morph_group_id)."
                    )
            else:
                seen_pairs[pair] = (s_idx, morph_grp)
                a1_counts[a1] += 1
                a2_counts[a2] += 1

        idea_ids = s.get("synthesized_idea_ids") or []
        if not isinstance(idea_ids, list) or len(idea_ids) < 2:
            errors.append(f"Slide {s_idx}: must synthesize at least 2 distinct idea IDs from powerpoint_ideas_bank.json.")
        else:
            for iid in idea_ids:
                if iid not in bank_by_id:
                    errors.append(f"Slide {s_idx}: unknown idea ID {iid!r} not found in powerpoint_ideas_bank.json.")
                else:
                    cats_covered.add(bank_by_id[iid]["category"])
                    all_idea_ids.append(iid)

    # Primitive repeat ceiling
    for axis_name, counter in (("A1_spatial_topology", a1_counts), ("A2_visual_focal_device", a2_counts)):
        for val, cnt in counter.items():
            if cnt > max_prim_repeat:
                errors.append(
                    f"Deck-wide repetition: {axis_name}={val!r} used {cnt}x (max allowed: {max_prim_repeat} for {len(slides)} slides)."
                )

    # Surface polarity variety
    if len(slides) >= 5 and len(a6_counts) < 2:
        warnings.append(
            f"Surface stagnation: all {len(slides)} slides declare the exact same A6_surface_lighting_layer "
            f"({next(iter(a6_counts))!r}). Introduce at least 1 polarity or surface shift."
        )

    # Category spread across 830-idea bank
    min_cats = 4 if len(slides) >= 4 else min(len(slides), 2)
    if len(cats_covered) < min_cats:
        errors.append(
            f"Insufficient Idea-DNA category diversity: {len(cats_covered)} category(ies) hit "
            f"(minimum required: {min_cats} of 7 creative categories)."
        )

    # Cross-project history check
    recent_ids, recent_pairs = _load_history(history_path)
    if recent_pairs and all_pairs:
        pair_overlap = sum(1 for p in all_pairs if p in recent_pairs) / len(all_pairs)
        if pair_overlap >= 0.40:
            warnings.append(
                f"Cross-project repetition: {pair_overlap:.0%} of (A1, A2) tuples overlap recent decks in {history_path.name} (>=40%)."
            )
    if recent_ids and all_idea_ids:
        id_overlap = sum(1 for iid in all_idea_ids if iid in recent_ids) / len(all_idea_ids)
        if id_overlap >= 0.50:
            warnings.append(
                f"Cross-project idea reuse: {id_overlap:.0%} of synthesized_idea_ids overlap recent decks in {history_path.name} (>=50%)."
            )

    return errors, warnings


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate a v9.0 Bespoke Visual Blueprint (blueprint.json).")
    parser.add_argument("blueprint", type=Path, help="Path to blueprint.json")
    parser.add_argument("--bank", type=Path, default=_DEFAULT_BANK)
    parser.add_argument("--history", type=Path, default=_DEFAULT_HISTORY)
    parser.add_argument("--strict", action="store_true", help="Treat warnings as fatal errors.")
    args = parser.parse_args()

    if not args.blueprint.is_file():
        sys.exit(f"Error: blueprint not found: {args.blueprint}")
    if not args.bank.is_file():
        sys.exit(f"Error: ideas bank not found: {args.bank}")

    bp = json.loads(args.blueprint.read_text(encoding="utf-8"))
    bank = json.loads(args.bank.read_text(encoding="utf-8"))
    errors, warnings = validate_blueprint(bp, bank, history_path=args.history)

    for w in warnings:
        print(f"WARNING - {w}")
    for e in errors:
        print(f"ERROR - {e}")

    if errors or (args.strict and warnings):
        print(f"FAILED - blueprint_gate ({len(errors)} error(s), {len(warnings)} warning(s))")
        sys.exit(1)

    print(f"PASSED - blueprint_gate ({len(bp.get('slides', []))} slides, 0 errors, {len(warnings)} warning(s))")


if __name__ == "__main__":
    main()
