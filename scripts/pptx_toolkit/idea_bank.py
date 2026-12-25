"""Query, stats, and non-repeating storyboard recommender for data/powerpoint_ideas_bank.json.

Pure stdlib Python 3.14 — works from any current working directory.

Usage:
    python scripts/pptx_toolkit/idea_bank.py --stats
    python scripts/pptx_toolkit/idea_bank.py --search "morph" [--category "..."] [--motion "..."] [--rtl-safe] [--skill "..."] [--limit 10] [--json]
    python scripts/pptx_toolkit/idea_bank.py --recommend --sector fintech --mode live --slides 10 [--rtl] [--json]
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any

# Resolve repo root relative to this script so any CWD works cleanly.
_SCRIPT_DIR = Path(__file__).resolve().parent
_REPO_ROOT = _SCRIPT_DIR.parent.parent
_DEFAULT_BANK = _REPO_ROOT / "data" / "powerpoint_ideas_bank.json"

SECTORS = (
    "healthcare",
    "engineering",
    "fintech",
    "board",
    "luxury",
    "education",
    "government",
    "ecommerce",
    "general",
)

SCENE_META: dict[str, dict[str, str]] = {
    "cinematic_title_cutout": {
        "mechanic": "Text-Cutout Mask + Zoom-Through Morph (byObject)",
        "hook": "Hold 3–5 s silence on the hero visual before introducing yourself.",
        "rtl_note": "Mirror hero crop polarity; keep cutout display text logical Unicode with <a:cs>.",
    },
    "panoramic_morph_timeline": {
        "mechanic": "Off-Canvas Panoramic Camera Track + !! Morph Pan",
        "hook": "Anchor the audience on 'where we are today' before gliding forward.",
        "rtl_note": "Reverse timeline axis right -> left so progression reads naturally.",
    },
    "bento_morph_drilldown": {
        "mechanic": "6-Card Bento Grid -> !! Morph Card Expansion + Sibling Dim",
        "hook": "Preview the 3–6 pillars once, then spotlight the #1 driver only.",
        "rtl_note": "Mirror grid reading order top-right -> bottom-left.",
    },
    "3d_perspective_flip": {
        "mechanic": "Genuine <a:scene3d> + <a:sp3d> Tilt -> Morph Card Flip",
        "hook": "Pause on the reveal angle to let the metric sink in.",
        "rtl_note": "Flip horizontal tilt sign so perspective opens inward toward RTL eye flow.",
    },
    "3d_exploded_layers": {
        "mechanic": "Stacked Isometric Architecture -> Vertical Morph Explosion + Callouts",
        "hook": "Walk bottom-up (foundation -> value layer) so non-experts follow effortlessly.",
        "rtl_note": "Place callout leader lines on the left side facing right-aligned Arabic labels.",
    },
    "parallax_depth_scroll": {
        "mechanic": "3-Layer Differential-Scale Morph Parallax (bg slow / mid / fg fast)",
        "hook": "Use motion solely to carry emotion/scale — stop talking during the 1 s glide.",
        "rtl_note": "Invert horizontal parallax drift vectors right -> left.",
    },
    "liquid_glass_lens": {
        "mechanic": "Frosted Glass Morph Lens Gliding Across Milestones",
        "hook": "Direct eyes to one highlighted KPI lens rather than reading every number aloud.",
        "rtl_note": "Slide the lens from rightmost pillar toward the left.",
    },
    "split_before_after": {
        "mechanic": "Dynamic 50/50 -> 22/78 Contrast Shift Morph (Problem -> Solution)",
        "hook": "State the old pain in 8 words, then expand the winning state visually.",
        "rtl_note": "Put 'Before' on the right and 'After' on the left for natural RTL flow.",
    },
    "radial_orbit_carousel": {
        "mechanic": "5-Node 3D Ellipse Orbit Rotating Active Spotlight to Foreground",
        "hook": "Treat each orbit step as a clear chapter beat; avoid racing past nodes.",
        "rtl_note": "Keep ASCII !! names; rotate spotlight clockwise/counterclockwise to match RTL cue.",
    },
    "counterweight_kpi_gauges": {
        "mechanic": "Segmented Gauge Arcs + Counterweight-Pivoted Morph Needle Sweep",
        "hook": "Highlight target vs actual gap — never read raw decimals without meaning.",
        "rtl_note": "Verify needle pivot stays centered; right-align KPI captions.",
    },
    "3d_glass_liquid_tubes": {
        "mechanic": "Translucent Cylinder Stack + Rising Morph Liquid KPI Columns",
        "hook": "Reveal baseline first, then raise the breakthrough metric for contrast.",
        "rtl_note": "Order tubes right -> left when comparing sequential periods.",
    },
    "accordion_workspace_tabs": {
        "mechanic": "Full-Height Sliding Folder Spines Opening Active Panel",
        "hook": "Use spines as visible progress anchors so execs always know what's left.",
        "rtl_note": "Stack collapsed active spines along the right edge.",
    },
    "interlocking_drawers": {
        "mechanic": "Z-Order Masked Drawers Pulling Out from Anchor Pills",
        "hook": "Reveal secondary proof on demand without cluttering the main canvas.",
        "rtl_note": "Anchor pills on the right edge; drawers expand leftward.",
    },
    "newspaper_macro_zoom": {
        "mechanic": "Multi-Column Editorial Spread -> Macro Morph Zoom into 1 Proof Story",
        "hook": "Show breadth first ('we examined everything'), then zoom into the killer proof.",
        "rtl_note": "Lead column sits rightmost; zoom anchors top-right.",
    },
    "scqa_executive_decision": {
        "mechanic": "Action-Title + Native Chart + Objection-Killer Recommendation Card",
        "hook": "Lead with the answer ('So What?'), then preempt the #1 skeptic's objection.",
        "rtl_note": "Chart title right-aligned; recommendation card anchored on the left exit edge.",
    },
    "interactive_hub_closing": {
        "mechanic": "Multi-Tile Slide-Zoom Navigation Hub + Crisp Next-Step CTA",
        "hook": "End with one specific owner, date, and ask — never a bare 'Thank You'.",
        "rtl_note": "Mirror CTA arrow leftward and right-align tile descriptions.",
    },
}

SECTOR_PLANS: dict[str, dict[str, Any]] = {
    "healthcare": {
        "label": "Healthcare / Clinical",
        "arc": [
            "cinematic_title_cutout",
            "scqa_executive_decision",
            "split_before_after",
            "counterweight_kpi_gauges",
            "3d_exploded_layers",
            "panoramic_morph_timeline",
            "bento_morph_drilldown",
            "liquid_glass_lens",
            "newspaper_macro_zoom",
            "interactive_hub_closing",
        ],
    },
    "engineering": {
        "label": "Engineering / EPC / Construction",
        "arc": [
            "cinematic_title_cutout",
            "bento_morph_drilldown",
            "3d_exploded_layers",
            "panoramic_morph_timeline",
            "split_before_after",
            "3d_glass_liquid_tubes",
            "interlocking_drawers",
            "counterweight_kpi_gauges",
            "scqa_executive_decision",
            "interactive_hub_closing",
        ],
    },
    "fintech": {
        "label": "FinTech / SaaS Pitch",
        "arc": [
            "cinematic_title_cutout",
            "split_before_after",
            "bento_morph_drilldown",
            "3d_perspective_flip",
            "3d_glass_liquid_tubes",
            "liquid_glass_lens",
            "counterweight_kpi_gauges",
            "radial_orbit_carousel",
            "scqa_executive_decision",
            "interactive_hub_closing",
        ],
    },
    "board": {
        "label": "Corporate / Board Strategy",
        "arc": [
            "cinematic_title_cutout",
            "scqa_executive_decision",
            "newspaper_macro_zoom",
            "split_before_after",
            "counterweight_kpi_gauges",
            "bento_morph_drilldown",
            "accordion_workspace_tabs",
            "panoramic_morph_timeline",
            "interlocking_drawers",
            "interactive_hub_closing",
        ],
    },
    "luxury": {
        "label": "Real Estate / Luxury / Hospitality",
        "arc": [
            "cinematic_title_cutout",
            "parallax_depth_scroll",
            "3d_perspective_flip",
            "radial_orbit_carousel",
            "split_before_after",
            "liquid_glass_lens",
            "panoramic_morph_timeline",
            "newspaper_macro_zoom",
            "3d_exploded_layers",
            "interactive_hub_closing",
        ],
    },
    "education": {
        "label": "Education / Academic",
        "arc": [
            "cinematic_title_cutout",
            "accordion_workspace_tabs",
            "3d_exploded_layers",
            "panoramic_morph_timeline",
            "bento_morph_drilldown",
            "split_before_after",
            "radial_orbit_carousel",
            "newspaper_macro_zoom",
            "scqa_executive_decision",
            "interactive_hub_closing",
        ],
    },
    "government": {
        "label": "Government / NGO / Grant",
        "arc": [
            "cinematic_title_cutout",
            "scqa_executive_decision",
            "split_before_after",
            "panoramic_morph_timeline",
            "3d_glass_liquid_tubes",
            "counterweight_kpi_gauges",
            "bento_morph_drilldown",
            "interlocking_drawers",
            "accordion_workspace_tabs",
            "interactive_hub_closing",
        ],
    },
    "ecommerce": {
        "label": "Product / E-Commerce",
        "arc": [
            "cinematic_title_cutout",
            "parallax_depth_scroll",
            "3d_perspective_flip",
            "radial_orbit_carousel",
            "bento_morph_drilldown",
            "split_before_after",
            "liquid_glass_lens",
            "3d_glass_liquid_tubes",
            "counterweight_kpi_gauges",
            "interactive_hub_closing",
        ],
    },
    "general": {
        "label": "Executive / General Studio",
        "arc": [
            "cinematic_title_cutout",
            "scqa_executive_decision",
            "bento_morph_drilldown",
            "split_before_after",
            "panoramic_morph_timeline",
            "3d_perspective_flip",
            "counterweight_kpi_gauges",
            "liquid_glass_lens",
            "radial_orbit_carousel",
            "interactive_hub_closing",
        ],
    },
}

MODE_NOTES = {
    "live": "Sparse headline + hero visual (max ~25 words/slide); speaker drives the narrative.",
    "preread": "Self-contained Action Titles + annotated charts (~45–60 words/slide); calm Fade/subtle Morph.",
    "kiosk": "Auto-advance looping Morph (advTm 1400–2200 ms); bold distant-readable KPIs & minimal text.",
}


def load_bank(bank_path: Path = _DEFAULT_BANK) -> dict[str, Any]:
    if not bank_path.is_file():
        sys.exit(f"Error: ideas bank not found: {bank_path}")
    return json.loads(bank_path.read_text(encoding="utf-8"))


def print_stats(bank: dict[str, Any], as_json: bool = False) -> None:
    ideas = bank["ideas"]
    cat_c = Counter(x["category"] for x in ideas)
    dom_c = Counter(x["domain"] for x in ideas)
    mt_c = Counter(x["motion_type"] for x in ideas)
    src_c = Counter(x["source"] for x in ideas)
    skill_c = Counter(x["mapped_skill"] for x in ideas)
    creator_c = Counter(
        x["creator"]
        for x in ideas
        if x.get("creator") and x["creator"] not in ("NB Curated", "2026 Expansion", "YouTube", "Mixed Archive")
    )
    rtl_safe = sum(1 for x in ideas if x.get("rtl_safe"))
    with_vid = sum(1 for x in ideas if x.get("video_id"))

    stats = {
        "library_version": bank.get("library_version", "v8.2"),
        "total_ideas": len(ideas),
        "verified_video_ids": with_vid,
        "rtl_safe_count": rtl_safe,
        "rtl_caution_count": len(ideas) - rtl_safe,
        "by_category": dict(cat_c.most_common()),
        "by_domain": {str(k): dom_c[k] for k in sorted(dom_c)},
        "by_motion_type": dict(mt_c.most_common()),
        "by_source": dict(src_c.most_common()),
        "skills_covered": len(skill_c),
        "top_creators": dict(creator_c.most_common(10)),
        "top_skills": dict(skill_c.most_common(10)),
    }

    if as_json:
        print(json.dumps(stats, ensure_ascii=False, indent=2))
        return

    print(f"PowerPoint Ideas Bank ({stats['library_version']})")
    print(f"  Total pure-PPT ideas : {stats['total_ideas']}")
    print(f"  Verified video_ids   : {stats['verified_video_ids']}")
    print(f"  RTL-safe entries     : {stats['rtl_safe_count']} (caution: {stats['rtl_caution_count']})")
    print(f"  Distinct skills hit  : {stats['skills_covered']}")
    print("\nBy Category:")
    for k, v in stats["by_category"].items():
        print(f"  {v:4d}  {k}")
    print("\nBy Motion Type:")
    for k, v in stats["by_motion_type"].items():
        print(f"  {v:4d}  {k}")
    print("\nBy Source:")
    for k, v in stats["by_source"].items():
        print(f"  {v:4d}  {k}")
    print("\nTop Creators:")
    for k, v in stats["top_creators"].items():
        print(f"  {v:4d}  {k}")


def search_ideas(
    bank: dict[str, Any],
    query: str,
    category: str | None = None,
    motion: str | None = None,
    rtl_safe_only: bool = False,
    skill: str | None = None,
    limit: int = 15,
) -> list[dict[str, Any]]:
    tokens = [t for t in query.lower().split() if t]
    scored: list[tuple[int, dict[str, Any]]] = []
    for item in bank["ideas"]:
        if category and category.lower() not in item["category"].lower():
            continue
        if motion and motion.lower() != item["motion_type"].lower():
            continue
        if rtl_safe_only and not item.get("rtl_safe", True):
            continue
        if skill and skill.lower() not in item["mapped_skill"].lower():
            continue

        hay_title = item["title"].lower()
        hay_all = " ".join([
            item["title"],
            item.get("creator", ""),
            item["category"],
            item["motion_type"],
            item["mapped_skill"],
            item["recommended_scene"],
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
        if item.get("video_id"):
            score += 2
        if item["id"].startswith(("EXP-", "IDEA-")):
            score += 1
        scored.append((score, item))

    scored.sort(key=lambda pair: (-pair[0], pair[1]["id"]))
    return [item for _, item in scored[:limit]]


def recommend_storyboard(
    bank: dict[str, Any],
    sector: str,
    mode: str,
    slides: int,
    rtl: bool,
) -> dict[str, Any]:
    plan = SECTOR_PLANS[sector]
    base_arc = plan["arc"]
    all_scene_ids = list(SCENE_META.keys())

    # Assemble N non-repeating scene IDs (never repeat consecutive; exhaust all 16 before cycling)
    chosen_scenes: list[str] = []
    pool = list(base_arc) + [s for s in all_scene_ids if s not in base_arc]
    idx = 0
    while len(chosen_scenes) < max(1, slides):
        cand = pool[idx % len(pool)]
        if chosen_scenes and chosen_scenes[-1] == cand:
            idx += 1
            cand = pool[idx % len(pool)]
        chosen_scenes.append(cand)
        idx += 1

    # Ensure final slide closes cleanly when >= 3 slides
    if slides >= 3 and chosen_scenes[-1] != "interactive_hub_closing" and chosen_scenes[-2] != "interactive_hub_closing":
        chosen_scenes[-1] = "interactive_hub_closing"

    used_idea_ids: set[str] = set()
    beats: list[dict[str, Any]] = []
    for s_num, scene_id in enumerate(chosen_scenes, 1):
        meta = SCENE_META[scene_id]
        candidates = [
            x for x in bank["ideas"]
            if x["recommended_scene"] == scene_id
            and (not rtl or x.get("rtl_safe", True))
            and x["id"] not in used_idea_ids
        ]
        # Prefer entries with verified video_ids first
        candidates.sort(key=lambda x: (0 if x.get("video_id") else 1, 0 if x["id"].startswith(("EXP-", "IDEA-")) else 1, x["id"]))
        refs = candidates[:2]
        if len(refs) < 2:
            fallback = [
                x for x in bank["ideas"]
                if x["id"] not in used_idea_ids
                and (not rtl or x.get("rtl_safe", True))
                and x.get("video_id")
            ]
            for f in fallback:
                if f not in refs:
                    refs.append(f)
                if len(refs) >= 2:
                    break
        for r in refs:
            used_idea_ids.add(r["id"])

        beats.append({
            "slide": s_num,
            "scene_id": scene_id,
            "compound_mechanic": meta["mechanic"],
            "delivery_hook": meta["hook"],
            "rtl_guidance": meta["rtl_note"] if rtl else "Standard LTR alignment; use byObject Morph for smooth glides.",
            "backing_ideas": [
                {
                    "id": r["id"],
                    "title": r["title"][:90],
                    "video_id": r.get("video_id"),
                    "url": r.get("url"),
                    "mapped_skill": r["mapped_skill"],
                }
                for r in refs
            ],
        })

    return {
        "sector": sector,
        "sector_label": plan["label"],
        "mode": mode,
        "mode_guidance": MODE_NOTES[mode],
        "rtl": rtl,
        "slides": len(beats),
        "scene_composer_flag": f"--scenes {','.join(chosen_scenes)}" + (" --rtl" if rtl else ""),
        "storyboard": beats,
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Query and recommend scenes/ideas from data/powerpoint_ideas_bank.json."
    )
    parser.add_argument("--bank", default=str(_DEFAULT_BANK), help="Path to powerpoint_ideas_bank.json")
    parser.add_argument("--stats", action="store_true", help="Show exact dataset statistics")
    parser.add_argument("--search", default=None, help="Search query across titles, tags, creators, skills")
    parser.add_argument("--category", default=None, help="Filter by category substring")
    parser.add_argument("--motion", default=None, help="Filter by exact motion_type")
    parser.add_argument("--rtl-safe", action="store_true", help="Only return RTL-safe entries")
    parser.add_argument("--skill", default=None, help="Filter by mapped_skill substring")
    parser.add_argument("--limit", type=int, default=15, help="Max search results (default: 15)")
    parser.add_argument("--recommend", action="store_true", help="Generate non-repeating storyboard blueprint")
    parser.add_argument("--sector", choices=SECTORS, default="general", help="Target presentation sector")
    parser.add_argument("--mode", choices=("live", "preread", "kiosk"), default="live", help="Delivery mode")
    parser.add_argument("--slides", type=int, default=10, help="Number of storyboard beats (default: 10)")
    parser.add_argument("--rtl", action="store_true", help="Apply Arabic/RTL safety & mirroring notes")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args()

    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    bank = load_bank(Path(args.bank))

    if args.stats:
        print_stats(bank, as_json=args.json)
        return

    if args.recommend:
        rec = recommend_storyboard(bank, args.sector, args.mode, args.slides, args.rtl)
        if args.json:
            print(json.dumps(rec, ensure_ascii=False, indent=2))
            return
        print(f"Recommended {rec['slides']}-Slide Non-Repeating Storyboard — {rec['sector_label']} ({rec['mode']}, {'RTL' if rec['rtl'] else 'LTR'})")
        print(f"Mode Rule : {rec['mode_guidance']}")
        print(f"Composer  : python scripts/pptx_toolkit/scene_composer.py {rec['scene_composer_flag']} -o deck.pptx\n")
        for b in rec["storyboard"]:
            print(f"[{b['slide']:02d}] {b['scene_id']} — {b['compound_mechanic']}")
            print(f"     Hook: {b['delivery_hook']}")
            if args.rtl:
                print(f"     RTL : {b['rtl_guidance']}")
            for r in b["backing_ideas"]:
                ref = r["url"] or r["video_id"] or r["mapped_skill"]
                print(f"     Ref : {r['id']} | {r['title']} ({ref})")
        return

    if args.search is not None or args.category or args.motion or args.skill or args.rtl_safe:
        hits = search_ideas(
            bank,
            query=args.search or "",
            category=args.category,
            motion=args.motion,
            rtl_safe_only=args.rtl_safe,
            skill=args.skill,
            limit=args.limit,
        )
        if args.json:
            print(json.dumps(hits, ensure_ascii=False, indent=2))
            return
        print(f"Found {len(hits)} result(s):")
        for item in hits:
            vid = item.get("video_id") or "—"
            rtl_tag = "RTL-OK" if item.get("rtl_safe", True) else "RTL-WARN"
            print(f"  {item['id']:9s} | {vid:11s} | {rtl_tag} | {item['recommended_scene']:24s} | {item['title'][:75]}")
        return

    parser.print_help()


if __name__ == "__main__":
    main()
