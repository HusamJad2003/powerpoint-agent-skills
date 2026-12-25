#!/usr/bin/env python3
"""Composable Idea-DNA Synthesizer & Query CLI for data/powerpoint_ideas_bank.json (v9.0).

Pure stdlib Python 3.14 — works from any current working directory.

Zero-Template Architecture (v9.0):
  - Fixed sector arcs (SECTOR_PLANS) and canned scene_composer.py presets are ABOLISHED.
  - Every deck synthesizes bespoke, non-repeating A1-A6 composition primitives drawn
    across all 830 ideas and >=4 of the 7 creative categories, excluding recently used
    IDs from .ppt_history.jsonl.

Usage:
    python scripts/pptx_toolkit/idea_bank.py --stats
    python scripts/pptx_toolkit/idea_bank.py --search "morph" [--a1 ...] [--a2 ...] [--a3 ...] [--a6 ...] [--rtl-safe] [--limit 15]
    python scripts/pptx_toolkit/idea_bank.py --synthesize --topic "B2B SaaS Series A" --slides 8 --mode live [--rtl] [--exclude-history] [--out-blueprint blueprint.json]
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import sys
from collections import Counter
from pathlib import Path
from typing import Any

_SCRIPT_DIR = Path(__file__).resolve().parent
_REPO_ROOT = _SCRIPT_DIR.parent.parent
_DEFAULT_BANK = _REPO_ROOT / "data" / "powerpoint_ideas_bank.json"
_DEFAULT_HISTORY = _REPO_ROOT / ".ppt_history.jsonl"

MODE_NOTES = {
    "live": "Sparse headline + bespoke hero visual (max ~25 words/slide); speaker carries the narrative.",
    "preread": "Self-contained Action Titles + annotated visual proof (~45-60 words/slide); calm Fade or deliberate stillness.",
    "kiosk": "Auto-advance looping Morph (advTm 1400-2200 ms); bold distant-readable focal geometry & minimal copy.",
}

A4_TYPOGRAPHY = [
    "monumental_display_stat",
    "split_crop_action_headline",
    "vertical_spine_label",
    "outlined_z_depth_type",
    "editorial_pull_quote_rule",
    "bilingual_run_split_caption",
]

A5_DATA_FORMS = [
    "scqa_answer_first_chart",
    "mece_waterfall_bridge",
    "direct_label_trend",
    "before_after_state_shift",
    "journey_process_rig",
    "spatial_map_pin_reveal",
    "paradox_contrast_split",
    "evidence_dossier_callout",
]


def load_bank(bank_path: Path = _DEFAULT_BANK) -> dict[str, Any]:
    if not bank_path.is_file():
        sys.exit(f"Error: ideas bank not found: {bank_path}")
    return json.loads(bank_path.read_text(encoding="utf-8"))


def load_recent_history_ids(history_path: Path, last_n_decks: int = 10) -> tuple[set[str], set[tuple[str, str]]]:
    """Return recently used idea IDs and (A1, A2) tuples from the last N recorded decks."""
    if not history_path.is_file():
        return set(), set()
    lines = [ln.strip() for ln in history_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    recent_ids: set[str] = set()
    recent_pairs: set[tuple[str, str]] = set()
    for ln in lines[-last_n_decks:]:
        try:
            rec = json.loads(ln)
        except json.JSONDecodeError:
            continue
        recent_ids.update(rec.get("idea_ids") or [])
        for pair in rec.get("a1_a2_pairs") or []:
            if isinstance(pair, list) and len(pair) == 2:
                recent_pairs.add((str(pair[0]), str(pair[1])))
    return recent_ids, recent_pairs


def print_stats(bank: dict[str, Any], as_json: bool = False) -> None:
    ideas = bank["ideas"]
    cat_c = Counter(x["category"] for x in ideas)
    a1_c = Counter(x.get("primitives", {}).get("A1", "unknown") for x in ideas)
    a2_c = Counter(x.get("primitives", {}).get("A2", "unknown") for x in ideas)
    a3_c = Counter(x.get("primitives", {}).get("A3", "unknown") for x in ideas)
    a6_c = Counter(x.get("primitives", {}).get("A6", "unknown") for x in ideas)
    skill_c = Counter(x["mapped_skill"] for x in ideas)
    rtl_safe = sum(1 for x in ideas if x.get("rtl_safe"))
    with_vid = sum(1 for x in ideas if x.get("video_id"))

    stats = {
        "schema_version": bank.get("schema_version", "2.0"),
        "library_version": bank.get("library_version", "v9.0"),
        "total_ideas": len(ideas),
        "verified_video_ids": with_vid,
        "rtl_safe_count": rtl_safe,
        "skills_covered": len(skill_c),
        "distinct_a1_a2_tuples": len({(x["primitives"]["A1"], x["primitives"]["A2"]) for x in ideas if "primitives" in x}),
        "by_category": dict(cat_c.most_common()),
        "by_A1_spatial_topology": dict(a1_c.most_common()),
        "by_A2_visual_focal_device": dict(a2_c.most_common()),
        "by_A3_motion_mechanic": dict(a3_c.most_common()),
        "by_A6_surface_layer": dict(a6_c.most_common()),
    }
    if as_json:
        print(json.dumps(stats, ensure_ascii=False, indent=2))
        return

    print(f"PowerPoint Composable Ideas Bank ({stats['library_version']} | schema {stats['schema_version']})")
    print(f"  Total pure-PPT ideas      : {stats['total_ideas']}")
    print(f"  Verified video_ids        : {stats['verified_video_ids']}")
    print(f"  RTL-safe entries          : {stats['rtl_safe_count']}")
    print(f"  Distinct (A1, A2) tuples  : {stats['distinct_a1_a2_tuples']}")
    print(f"  Distinct skills covered   : {stats['skills_covered']}")
    print("\nBy Creative Category:")
    for k, v in stats["by_category"].items():
        print(f"  {v:4d}  {k}")
    print("\nBy A1 Spatial Topology:")
    for k, v in stats["by_A1_spatial_topology"].items():
        print(f"  {v:4d}  {k}")
    print("\nBy A2 Visual Focal Device:")
    for k, v in stats["by_A2_visual_focal_device"].items():
        print(f"  {v:4d}  {k}")


def search_ideas(
    bank: dict[str, Any],
    query: str,
    category: str | None = None,
    motion: str | None = None,
    rtl_safe_only: bool = False,
    skill: str | None = None,
    a1: str | None = None,
    a2: str | None = None,
    a3: str | None = None,
    a6: str | None = None,
    limit: int = 15,
) -> list[dict[str, Any]]:
    tokens = [t for t in query.lower().split() if t]
    scored: list[tuple[int, dict[str, Any]]] = []
    for item in bank["ideas"]:
        prims = item.get("primitives") or {}
        if category and category.lower() not in item["category"].lower():
            continue
        if motion and motion.lower() != item["motion_type"].lower():
            continue
        if rtl_safe_only and not item.get("rtl_safe", True):
            continue
        if skill and skill.lower() not in item["mapped_skill"].lower():
            continue
        if a1 and a1.lower() not in prims.get("A1", "").lower():
            continue
        if a2 and a2.lower() not in prims.get("A2", "").lower():
            continue
        if a3 and a3.lower() not in prims.get("A3", "").lower():
            continue
        if a6 and a6.lower() not in prims.get("A6", "").lower():
            continue

        hay_title = item["title"].lower()
        hay_all = " ".join([
            item["title"],
            item.get("creator", ""),
            item["category"],
            item["motion_type"],
            item["mapped_skill"],
            " ".join(prims.values()),
            " ".join(item.get("technique_tags", [])),
        ]).lower()

        if tokens and not all(t in hay_all for t in tokens):
            continue

        score = 0
        for t in tokens:
            if t in hay_title:
                score += 5
            if t in " ".join(item.get("technique_tags", [])).lower():
                score += 3
            if t in " ".join(prims.values()).lower():
                score += 4
        if item.get("video_id"):
            score += 2
        if item["id"].startswith(("EXP-", "IDEA-")):
            score += 1
        scored.append((score, item))

    scored.sort(key=lambda pair: (-pair[0], pair[1]["id"]))
    return [item for _, item in scored[:limit]]


def _topic_jitter(topic: str, item_id: str) -> float:
    h = hashlib.sha256(f"{topic.strip().lower()}::{item_id}".encode("utf-8")).digest()
    return (int.from_bytes(h[:4], "big") % 1000) / 1000.0


def synthesize_blueprint(
    bank: dict[str, Any],
    topic: str,
    slides: int,
    mode: str = "live",
    rtl: bool = False,
    exclude_history: bool = False,
    history_path: Path = _DEFAULT_HISTORY,
) -> dict[str, Any]:
    """Synthesize a bespoke, zero-template Idea-DNA blueprint scaffold across all 7 categories."""
    slides = max(1, slides)
    recent_ids, recent_pairs = (
        load_recent_history_ids(history_path) if exclude_history else (set(), set())
    )
    tokens = [t for t in topic.lower().replace("/", " ").replace("-", " ").split() if len(t) > 2]

    pool = [
        x for x in bank["ideas"]
        if (not rtl or x.get("rtl_safe", True)) and x.get("primitives")
    ]
    if exclude_history:
        filtered = [x for x in pool if x["id"] not in recent_ids]
        if len(filtered) >= slides * 3:
            pool = filtered

    # Score every idea with topic relevance + deterministic topic-seeded diversity jitter
    def _score(item: dict[str, Any]) -> float:
        hay = " ".join([
            item["title"],
            item["category"],
            item["mapped_skill"],
            " ".join(item.get("technique_tags") or []),
            " ".join((item.get("primitives") or {}).values()),
        ]).lower()
        rel = sum(3.0 for t in tokens if t in hay)
        vid = 1.5 if item.get("video_id") else 0.0
        exp = 1.0 if item["id"].startswith(("EXP-", "IDEA-")) else 0.0
        pair = (item["primitives"]["A1"], item["primitives"]["A2"])
        hist_pen = -4.0 if pair in recent_pairs else 0.0
        return rel + vid + exp + hist_pen + _topic_jitter(topic, item["id"]) * 2.5

    ranked = sorted(pool, key=_score, reverse=True)
    categories = list(bank.get("categories") or sorted({x["category"] for x in ranked}))
    by_cat: dict[str, list[dict[str, Any]]] = {c: [] for c in categories}
    for item in ranked:
        by_cat.setdefault(item["category"], []).append(item)

    max_prim_repeat = max(2, math.ceil(slides * 0.25))
    used_ids: set[str] = set()
    used_pairs: set[tuple[str, str]] = set()
    a1_counts: Counter[str] = Counter()
    a2_counts: Counter[str] = Counter()
    a6_counts: Counter[str] = Counter()

    # Rotate starting category offset based on topic hash so different topics explore different arcs
    cat_offset = int(hashlib.md5(topic.encode("utf-8")).hexdigest()[:6], 16) % max(1, len(categories))
    ordered_cats = categories[cat_offset:] + categories[:cat_offset]

    blueprint_slides: list[dict[str, Any]] = []
    for s_idx in range(1, slides + 1):
        target_cat = ordered_cats[(s_idx - 1) % len(ordered_cats)]
        cat_candidates = [x for x in by_cat.get(target_cat, []) if x["id"] not in used_ids]
        fallback_candidates = [x for x in ranked if x["id"] not in used_ids]

        anchor = None
        for cand_list in (cat_candidates, fallback_candidates):
            for cand in cand_list:
                p = cand["primitives"]
                pair = (p["A1"], p["A2"])
                if pair in used_pairs:
                    continue
                if a1_counts[p["A1"]] >= max_prim_repeat or a2_counts[p["A2"]] >= max_prim_repeat:
                    continue
                anchor = cand
                break
            if anchor is not None:
                break

        if anchor is None:
            # Relax single-primitive cap while still enforcing unique (A1, A2)
            for cand in fallback_candidates:
                pair = (cand["primitives"]["A1"], cand["primitives"]["A2"])
                if pair not in used_pairs:
                    anchor = cand
                    break
        if anchor is None:
            anchor = fallback_candidates[0]

        p_anchor = anchor["primitives"]
        a1, a2, a3, a6 = p_anchor["A1"], p_anchor["A2"], p_anchor["A3"], p_anchor["A6"]

        # Ensure canvas polarity/surface variety across the deck (never 100% same A6)
        if s_idx > 1 and a6_counts[a6] >= max(2, math.ceil(slides * 0.35)):
            all_a6 = bank.get("primitive_taxonomy", {}).get("A6_surface_lighting_layer", [a6])
            a6 = min(all_a6, key=lambda x: (a6_counts[x], x))

        if mode == "preread" and s_idx % 2 == 0 and a3 not in ("by_series_chart_build", "deliberate_static_stillness"):
            a3 = "deliberate_static_stillness"

        used_ids.add(anchor["id"])
        used_pairs.add((a1, a2))
        a1_counts[a1] += 1
        a2_counts[a2] += 1
        a6_counts[a6] += 1

        # Pick 1-2 complementary ideas from DIFFERENT categories for cross-pollination
        companions: list[dict[str, Any]] = []
        for cand in fallback_candidates:
            if cand["id"] in used_ids:
                continue
            if cand["category"] == anchor["category"]:
                continue
            companions.append(cand)
            used_ids.add(cand["id"])
            if len(companions) == 2:
                break

        picked = [anchor] + companions
        a4 = A4_TYPOGRAPHY[(s_idx - 1 + cat_offset) % len(A4_TYPOGRAPHY)]
        a5 = A5_DATA_FORMS[(s_idx - 1 + cat_offset) % len(A5_DATA_FORMS)]

        blueprint_slides.append(
            {
                "slide_index": s_idx,
                "action_title": f"[REPLACE: Assertive takeaway for slide {s_idx} of '{topic}']",
                "content_metaphor": f"[REPLACE: Specific visual metaphor derived from slide {s_idx} content using {a1} + {a2}]",
                "primitives": {
                    "A1_spatial_topology": a1,
                    "A2_visual_focal_device": a2,
                    "A3_motion_ooxml_mechanic": a3,
                    "A4_typography_treatment": a4,
                    "A5_data_narrative_form": a5,
                    "A6_surface_lighting_layer": a6,
                },
                "synthesized_idea_ids": [x["id"] for x in picked],
                "idea_references": [
                    {
                        "id": x["id"],
                        "title": x["title"],
                        "category": x["category"],
                        "mapped_skill": x["mapped_skill"],
                        "url": x.get("url", ""),
                    }
                    for x in picked
                ],
                "unswappable_rationale": f"[REPLACE: Explain why slide {s_idx}'s {a1} + {a2} geometry cannot be swapped onto any other slide]",
                "morph_group_id": None,
            }
        )

    cats_hit = sorted({ref["category"] for s in blueprint_slides for ref in s["idea_references"]})
    return {
        "schema_version": "9.0",
        "deck_title": topic,
        "mode": mode,
        "rtl": rtl,
        "mode_guidance": MODE_NOTES[mode],
        "categories_covered": cats_hit,
        "total_slides": len(blueprint_slides),
        "slides": blueprint_slides,
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Composable Idea-DNA synthesizer & query CLI for data/powerpoint_ideas_bank.json (v9.0)."
    )
    parser.add_argument("--bank", type=Path, default=_DEFAULT_BANK)
    parser.add_argument("--stats", action="store_true", help="Print v9.0 primitive & category coverage stats.")
    parser.add_argument("--search", type=str, default=None, help="Search 830 ideas by keyword / primitive.")
    parser.add_argument("--category", type=str, default=None)
    parser.add_argument("--motion", type=str, default=None)
    parser.add_argument("--skill", type=str, default=None)
    parser.add_argument("--a1", type=str, default=None, help="Filter by A1 Spatial Topology primitive.")
    parser.add_argument("--a2", type=str, default=None, help="Filter by A2 Visual Focal Device primitive.")
    parser.add_argument("--a3", type=str, default=None, help="Filter by A3 Motion/OOXML Mechanic primitive.")
    parser.add_argument("--a6", type=str, default=None, help="Filter by A6 Surface/Lighting Layer primitive.")
    parser.add_argument("--rtl-safe", action="store_true")
    parser.add_argument("--limit", type=int, default=15)

    parser.add_argument(
        "--synthesize",
        action="store_true",
        help="Synthesize a zero-template Idea-DNA blueprint scaffold across all 7 categories.",
    )
    parser.add_argument(
        "--recommend",
        action="store_true",
        help="[DEPRECATED alias for --synthesize] Fixed sector arcs are abolished in v9.0.",
    )
    parser.add_argument("--topic", type=str, default="Executive Strategy", help="Deck topic / thesis for --synthesize.")
    parser.add_argument("--sector", type=str, default=None, help="Optional domain context appended to --topic.")
    parser.add_argument("--mode", choices=sorted(MODE_NOTES.keys()), default="live")
    parser.add_argument("--slides", type=int, default=8)
    parser.add_argument("--rtl", action="store_true")
    parser.add_argument("--exclude-history", action="store_true", help="Exclude recently used IDs from .ppt_history.jsonl.")
    parser.add_argument("--history-file", type=Path, default=_DEFAULT_HISTORY)
    parser.add_argument("--out-blueprint", type=Path, default=None, help="Write blueprint.json scaffold to path.")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    bank = load_bank(args.bank)

    if args.stats:
        print_stats(bank, as_json=args.json)
        return

    if args.search is not None or any((args.a1, args.a2, args.a3, args.a6, args.skill, args.category, args.motion)):
        if not args.synthesize and not args.recommend:
            hits = search_ideas(
                bank,
                args.search or "",
                category=args.category,
                motion=args.motion,
                rtl_safe_only=args.rtl_safe or args.rtl,
                skill=args.skill,
                a1=args.a1,
                a2=args.a2,
                a3=args.a3,
                a6=args.a6,
                limit=args.limit,
            )
            if args.json:
                print(json.dumps(hits, ensure_ascii=False, indent=2))
                return
            print(f"Found {len(hits)} matching pure-PPT ideas:")
            for item in hits:
                p = item.get("primitives") or {}
                rtl_tag = "RTL-OK" if item.get("rtl_safe") else "RTL-CAUTION"
                print(
                    f"  [{item['id']}] {item['title']} | {item['mapped_skill']} | "
                    f"A1={p.get('A1')} A2={p.get('A2')} A3={p.get('A3')} | {rtl_tag}"
                )
            return

    if args.synthesize or args.recommend:
        if args.recommend:
            print(
                "Note: --recommend is deprecated in v9.0 (fixed SECTOR_PLANS & scene_composer presets abolished). "
                "Routing to --synthesize.",
                file=sys.stderr,
            )
        topic_str = f"{args.topic} {args.sector}".strip() if args.sector else args.topic
        bp = synthesize_blueprint(
            bank,
            topic=topic_str,
            slides=args.slides,
            mode=args.mode,
            rtl=args.rtl,
            exclude_history=args.exclude_history,
            history_path=args.history_file,
        )
        if args.out_blueprint:
            args.out_blueprint.parent.mkdir(parents=True, exist_ok=True)
            args.out_blueprint.write_text(json.dumps(bp, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print(f"Wrote bespoke blueprint scaffold -> {args.out_blueprint}", file=sys.stderr)
        if args.json:
            print(json.dumps(bp, ensure_ascii=False, indent=2))
            return

        print(f"=== Bespoke Idea-DNA Synthesis (v9.0): {bp['deck_title']} ===")
        print(f"Mode: {bp['mode']} | RTL: {bp['rtl']} | Slides: {bp['total_slides']} | Categories hit: {len(bp['categories_covered'])}/7")
        print(f"Guidance: {bp['mode_guidance']}\n")
        for s in bp["slides"]:
            pr = s["primitives"]
            print(f"Slide {s['slide_index']:02d}: A1={pr['A1_spatial_topology']} | A2={pr['A2_visual_focal_device']} | A3={pr['A3_motion_ooxml_mechanic']} | A6={pr['A6_surface_lighting_layer']}")
            for ref in s["idea_references"]:
                print(f"   - [{ref['id']}] {ref['title']} ({ref['mapped_skill']})")
        print("\nNext step: Replace [REPLACE: ...] fields in blueprint.json, then run:")
        print("  python scripts/pptx_toolkit/blueprint_gate.py blueprint.json --strict")
        return

    parser.print_help()


if __name__ == "__main__":
    main()
