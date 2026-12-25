"""RTL typography, Arabic shaping, Morph sequence completeness, and chart BiDi checks for PowerPoint.

Errors (fatal):
  - Slide contains cursive RTL characters (Arabic/Persian/Urdu U+0600-U+06FF,
    U+0750-U+077F, U+08A0-U+08FF) AND uses <p159:morph option="byChar"/>.
  - Slide text contains Arabic Presentation Forms (U+FB50-U+FDFF, U+FE70-U+FEFF),
    indicating reversed/pre-shaped Arabic text hacks instead of logical Unicode.

Warnings (non-fatal unless --strict):
  - <p159:morph> inside <mc:AlternateContent> without <mc:Fallback><p:fade/></mc:Fallback>.
  - Paragraph (<a:p>) with >= 50% RTL alphabetic characters missing rtl="1" on <a:pPr>
    or missing <a:cs> complex-script font binding.
  - Multi-node Morph sibling family (!!orbit_, !!lens_, !!tab_, !!drawer_, !!acc_,
    !!card_) traversed partially across consecutive Morph slides without covering all siblings.
  - Chart category label (<c:cat>/<c:pt><c:v>) mixing Arabic Unicode with ASCII parentheses
    '(' or ')', which PowerPoint flips visually to '((' in RTL charts.
"""

from __future__ import annotations

import argparse
import re
import sys
import zipfile
from pathlib import Path
from typing import Mapping

try:
    from .xml_compat import DefusedXmlException, ETParseError, et_fromstring
except ImportError:
    # Standalone script execution fallback
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from xml_compat import DefusedXmlException, ETParseError, et_fromstring

_CURSIVE_RTL_RE = re.compile(r"[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF]")
_ANY_RTL_RE = re.compile(r"[\u0590-\u05FF\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF]")
_ARABIC_PRES_FORMS_RE = re.compile(r"[\uFB50-\uFDFF\uFE70-\uFEFF]")
_SLIDE_PART_RE = re.compile(r"^ppt/slides/slide(\d+)\.xml$")
_CHART_PART_RE = re.compile(r"^ppt/charts/chart(\d+)\.xml$")
_MORPH_FAMILY_RE = re.compile(
    r"^!!(orbit|lens|tab|drawer|acc|card)_([A-Za-z0-9]+)(?:_[A-Za-z0-9]+)*$",
    re.IGNORECASE,
)


def _slide_index(part: str) -> int:
    m = _SLIDE_PART_RE.fullmatch(part)
    return int(m.group(1)) if m else -1


def _parse_slide_morph_info(xml_bytes: bytes) -> dict | None:
    """Extract whether a slide has a Morph transition, internal jump links, and !! family geometry."""
    try:
        root = et_fromstring(xml_bytes)
    except (ETParseError, DefusedXmlException, ValueError):
        return None

    has_morph = any(_local(e.tag) == "morph" for e in root.iter())
    has_jump = any(
        "hlinksldjump" in (e.get("action", "") or "").lower()
        for e in root.iter()
    )

    families: dict[str, dict[str, tuple[int, int, int, int, int]]] = {}
    for elem in root.iter():
        tag = _local(elem.tag)
        if tag not in ("sp", "grpSp", "pic"):
            continue
        nv = next((c for c in elem if _local(c.tag) in ("nvSpPr", "nvGrpSpPr", "nvPicPr")), None)
        if nv is None:
            continue
        c_nv = next((c for c in nv if _local(c.tag) == "cNvPr"), None)
        if c_nv is None:
            continue
        name = (c_nv.get("name") or "").strip()
        fm = _MORPH_FAMILY_RE.match(name)
        if not fm:
            continue
        prefix = f"!!{fm.group(1).lower()}_"
        # Extract xfrm bounding box (x, y, cx, cy) and z-order index as hero proxy
        sp_pr = next((c for c in elem if _local(c.tag) in ("spPr", "grpSpPr")), None)
        x = y = cx = cy = 0
        if sp_pr is not None:
            xfrm = next((c for c in sp_pr if _local(c.tag) == "xfrm"), None)
            if xfrm is not None:
                off = next((c for c in xfrm if _local(c.tag) == "off"), None)
                ext = next((c for c in xfrm if _local(c.tag) == "ext"), None)
                if off is not None:
                    try:
                        x, y = int(off.get("x", "0")), int(off.get("y", "0"))
                    except ValueError:
                        pass
                if ext is not None:
                    try:
                        cx, cy = int(ext.get("cx", "0")), int(ext.get("cy", "0"))
                    except ValueError:
                        pass
        area = cx * cy
        families.setdefault(prefix, {})[name.lower()] = (x, y, cx, cy, area)

    return {"has_morph": has_morph, "has_jump": has_jump, "families": families}


def check_morph_sequence_completeness(files: Mapping[str, bytes]) -> list[str]:
    """Warn if a multi-node !! Morph family is only partially traversed across consecutive slides.

    Flags sibling families (!!orbit_, !!lens_, !!tab_, !!drawer_, !!acc_, !!card_) with >=3
    distinct siblings across >=2 consecutive slides where at least one Morph transition occurs
    and the active/hero spotlight changes fewer times than the sibling count (unless covered
    by internal hlinksldjump slide-jump links).
    """
    slide_parts = sorted(
        (p for p in files if _SLIDE_PART_RE.fullmatch(p)),
        key=_slide_index,
    )
    slide_info: list[tuple[str, int, dict]] = []
    any_jump_deck = False
    for p in slide_parts:
        info = _parse_slide_morph_info(files[p])
        if info is None:
            continue
        if info["has_jump"]:
            any_jump_deck = True
        slide_info.append((p, _slide_index(p), info))

    warnings: list[str] = []
    # Gather every family prefix across the deck
    all_prefixes: set[str] = set()
    for _, _, info in slide_info:
        all_prefixes.update(info["families"].keys())

    for prefix in sorted(all_prefixes):
        # Find contiguous runs of slides containing this family
        runs: list[list[tuple[str, int, dict]]] = []
        cur: list[tuple[str, int, dict]] = []
        for entry in slide_info:
            if prefix in entry[2]["families"]:
                if cur and entry[1] != cur[-1][1] + 1:
                    runs.append(cur)
                    cur = []
                cur.append(entry)
            else:
                if cur:
                    runs.append(cur)
                    cur = []
        if cur:
            runs.append(cur)

        for run in runs:
            if len(run) < 2:
                continue
            # Must contain at least one Morph transition in the run (after the first slide)
            has_morph_in_run = any(e[2]["has_morph"] for e in run[1:])
            if not has_morph_in_run:
                continue
            # Skip if deck/run uses internal jump-link navigation explicitly
            if any(e[2]["has_jump"] for e in run):
                continue

            # Count distinct sibling tokens (extract first token after prefix)
            siblings: set[str] = set()
            for _, _, info in run:
                for full_name in info["families"][prefix]:
                    fm = _MORPH_FAMILY_RE.match(full_name)
                    if fm:
                        siblings.add(fm.group(2).lower())
            if len(siblings) < 3:
                continue

            # Determine active/hero node per slide by largest area (tie-break: lowest/rightmost y)
            # OR by geometry state signature if all siblings have identical area (e.g. moving lens)
            active_states: set[str] = set()
            state_signatures: set[tuple] = set()
            areas_vary = False
            for _, _, info in run:
                fam = info["families"][prefix]
                area_vals = {v[4] for v in fam.values() if v[4] > 0}
                if len(area_vals) > 1:
                    areas_vary = True
                    hero_name = max(fam.items(), key=lambda kv: (kv[1][4], kv[1][1]))[0]
                    active_states.add(hero_name)
                sig = tuple(sorted((k, v[0] // 50000, v[1] // 50000, v[2] // 50000, v[3] // 50000) for k, v in fam.items()))
                state_signatures.add(sig)

            traversed = len(active_states) if areas_vary else len(state_signatures)
            if traversed < len(siblings) and len(run) < len(siblings):
                s_lo, s_hi = run[0][1], run[-1][1]
                # Only warn when the sequence clearly looks incomplete (not a deck-wide hub w/ jumps)
                note = " (deck has jump links on other slides)" if any_jump_deck else ""
                warnings.append(
                    f"slides {s_lo}-{s_hi}: Morph sibling family '{prefix}*' has "
                    f"{len(siblings)} siblings ({', '.join(sorted(siblings))}) but only "
                    f"{traversed} state(s) traversed across {len(run)} consecutive slide(s){note}. "
                    f"Fix: add one Morph slide per item so EVERY part is traversed!"
                )
    return warnings


def check_chart_bidi_parentheses(files: Mapping[str, bytes]) -> list[str]:
    """Warn if any chart category label mixes Arabic Unicode with ASCII parentheses '(' or ')'."""
    warnings: list[str] = []
    for part in sorted(n for n in files if _CHART_PART_RE.fullmatch(n)):
        try:
            root = et_fromstring(files[part])
        except (ETParseError, DefusedXmlException, ValueError):
            continue
        flagged: set[str] = set()
        for cat in root.iter():
            if _local(cat.tag) != "cat":
                continue
            for pt in cat.iter():
                if _local(pt.tag) != "pt":
                    continue
                for v in pt:
                    if _local(v.tag) != "v" or not v.text:
                        continue
                    label = v.text.strip()
                    if label in flagged:
                        continue
                    if _CURSIVE_RTL_RE.search(label) and ("(" in label or ")" in label):
                        flagged.add(label)
                        warnings.append(
                            f"{part}: chart category label {label!r} mixes Arabic text with "
                            f"ASCII parentheses '(' / ')', which PowerPoint flips to '((' in RTL charts. "
                            f"Fix: replace mixed parentheses with ' · ' or ' — '."
                        )
    return warnings


def _local(tag: str) -> str:
    return tag.rsplit("}", 1)[-1] if "}" in tag else tag


def _is_rtl_char(ch: str) -> bool:
    return bool(_ANY_RTL_RE.match(ch))


def _has_morph_fade_fallback(root) -> tuple[bool, list[str]]:
    """Return (has_morph, warnings_for_missing_fallback)."""
    warnings: list[str] = []
    has_any_morph = False

    # Build set of <mc:AlternateContent> nodes that contain a <p159:morph> and check Fallback
    alt_checked: set[int] = set()
    for elem in root.iter():
        if _local(elem.tag) == "AlternateContent":
            choices = [c for c in elem if _local(c.tag) == "Choice"]
            fallbacks = [c for c in elem if _local(c.tag) == "Fallback"]
            choice_has_morph = any(
                _local(sub.tag) == "morph"
                for ch in choices
                for sub in ch.iter()
            )
            if not choice_has_morph:
                continue
            has_any_morph = True
            for ch in choices:
                for sub in ch.iter():
                    if _local(sub.tag) == "morph":
                        alt_checked.add(id(sub))
            fallback_has_fade = any(
                _local(sub.tag) == "fade"
                for fb in fallbacks
                for sub in fb.iter()
            )
            if not fallback_has_fade:
                warnings.append(
                    "<p159:morph> transition lacks <mc:Fallback><p:transition><p:fade/></p:transition></mc:Fallback> "
                    "for legacy PowerPoint versions"
                )

    # Catch bare <p159:morph> outside <mc:AlternateContent>
    for elem in root.iter():
        if _local(elem.tag) == "morph" and id(elem) not in alt_checked:
            has_any_morph = True
            warnings.append(
                "<p159:morph> is not wrapped in <mc:AlternateContent> with a "
                "<mc:Fallback><p:fade/></mc:Fallback> transition"
            )

    return has_any_morph, warnings


def _extract_paragraph_text(p_elem) -> str:
    parts: list[str] = []
    for sub in p_elem.iter():
        if _local(sub.tag) == "t" and sub.text:
            parts.append(sub.text)
    return "".join(parts)


def check_rtl_and_morph_part(part: str, xml_bytes: bytes) -> tuple[list[str], list[str]]:
    """Inspect a single slide XML payload and return (errors, warnings)."""
    errors: list[str] = []
    warnings: list[str] = []

    try:
        root = et_fromstring(xml_bytes)
    except (ETParseError, DefusedXmlException, ValueError) as exc:
        return [f"{part}: XML parse error during RTL/Morph check: {exc}"], []

    all_text_parts = [
        e.text for e in root.iter() if _local(e.tag) == "t" and e.text
    ]
    full_text = "".join(all_text_parts)

    has_cursive_rtl = bool(_CURSIVE_RTL_RE.search(full_text))
    has_pres_forms = bool(_ARABIC_PRES_FORMS_RE.search(full_text))

    # ERROR 1: Cursive RTL text + <p159:morph option="byChar"/>
    by_char_morph = any(
        _local(e.tag) == "morph" and e.get("option", "").strip().lower() == "bychar"
        for e in root.iter()
    )
    if has_cursive_rtl and by_char_morph:
        errors.append(
            f'{part}: slide contains cursive RTL text (Arabic/Persian/Urdu U+0600-U+06FF) '
            f'AND <p159:morph option="byChar"/>, which shatters connected glyphs. '
            f'Fix: change option="byChar" to option="byObject" or option="byWord".'
        )

    # ERROR 2: Arabic Presentation Forms (reversed/pre-shaped hack)
    if has_pres_forms:
        samples = sorted(set(_ARABIC_PRES_FORMS_RE.findall(full_text)))[:6]
        codes = ", ".join(f"U+{ord(c):04X}" for c in samples)
        errors.append(
            f"{part}: slide contains Arabic Presentation Forms ({codes}), suggesting "
            f"pre-shaped or reversed Arabic text hacks. Fix: replace with logical Unicode "
            f'Arabic (U+0600-U+06FF) with <a:pPr rtl="1" algn="r"/> and <a:cs typeface="..."/>.'
        )

    # WARNING 1: <p159:morph> missing <mc:Fallback><p:fade/></mc:Fallback>
    _, morph_warnings = _has_morph_fade_fallback(root)
    for w in morph_warnings:
        warnings.append(f"{part}: {w}")

    # WARNING 2: RTL-dominant paragraphs missing rtl="1" or <a:cs> font binding
    missing_rtl_attr = 0
    missing_cs_font = 0
    for elem in root.iter():
        if _local(elem.tag) != "p":
            continue
        p_text = _extract_paragraph_text(elem)
        alpha_chars = [ch for ch in p_text if ch.isalpha()]
        if not alpha_chars:
            continue
        rtl_count = sum(1 for ch in alpha_chars if _is_rtl_char(ch))
        if rtl_count / len(alpha_chars) < 0.5:
            continue

        p_pr = next((c for c in elem if _local(c.tag) == "pPr"), None)
        rtl_val = (p_pr.get("rtl", "") if p_pr is not None else "").strip().lower()
        if rtl_val not in ("1", "true"):
            missing_rtl_attr += 1

        has_cs = any(_local(sub.tag) == "cs" for sub in elem.iter())
        if not has_cs:
            missing_cs_font += 1

    if missing_rtl_attr:
        warnings.append(
            f"{part}: {missing_rtl_attr} RTL-dominant paragraph(s) (>=50% RTL chars) "
            f'missing rtl="1" on <a:pPr>. Fix: add rtl="1" (and algn="r" if right-aligned).'
        )
    if missing_cs_font:
        warnings.append(
            f"{part}: {missing_cs_font} RTL-dominant paragraph(s) (>=50% RTL chars) "
            f"missing <a:cs> complex-script font binding. Fix: add <a:cs typeface=\"...\"/> "
            f"in <a:rPr> or <a:defRPr>."
        )

    return errors, warnings


def check_layout_repetition(files: Mapping[str, bytes]) -> list[str]:
    """Warn when two unrelated non-Morph slides reuse the exact same static layout template.

    Catches classic AI-deck repetition bugs such as reusing a static center-circle + 4-corner
    hub-and-spoke layout or identical static 4-column card grids on two unrelated slides
    instead of using distinct interactive/visual archetypes (On-Click Radial Bloom, Parallax,
    SCQA/MECE, Asymmetric Bento, Infinite Zoom, 3D Flip, etc.).
    """
    slide_parts = sorted(
        (p for p in files if _SLIDE_PART_RE.fullmatch(p)),
        key=_slide_index,
    )
    EMU_IN = 914400.0
    fingerprints: dict[tuple, list[int]] = {}
    slide_families: dict[int, set[str]] = {}
    slide_has_morph: dict[int, bool] = {}

    for part in slide_parts:
        s_idx = _slide_index(part)
        try:
            root = et_fromstring(files[part])
        except (ETParseError, DefusedXmlException, ValueError):
            continue

        has_morph = any(_local(e.tag) == "morph" for e in root.iter())
        has_timing = any(
            _local(e.tag) in ("animMotion", "animEffect", "animScale", "anim")
            for e in root.iter()
        )
        has_chart = any(_local(e.tag) == "graphicFrame" for e in root.iter())
        slide_has_morph[s_idx] = has_morph

        fams: set[str] = set()
        for e in root.iter():
            if _local(e.tag) == "cNvPr":
                nm = (e.get("name") or "").strip()
                if nm.startswith("!!"):
                    fams.add(nm.split("_")[0].lower())
        slide_families[s_idx] = fams

        # Locate p:spTree direct children to fingerprint major visual containers
        sp_tree = next((e for e in root.iter() if _local(e.tag) == "spTree"), None)
        if sp_tree is None:
            continue

        boxes: list[tuple[str, int, int, int, int]] = []
        has_center_oval = False
        quad_count = 0
        for child in sp_tree:
            tag = _local(child.tag)
            if tag not in ("sp", "grpSp"):
                continue
            sp_pr = next((c for c in child if _local(c.tag) in ("spPr", "grpSpPr")), None)
            if sp_pr is None:
                continue
            xfrm = next((c for c in sp_pr if _local(c.tag) == "xfrm"), None)
            if xfrm is None:
                continue
            off = next((c for c in xfrm if _local(c.tag) == "off"), None)
            ext = next((c for c in xfrm if _local(c.tag) == "ext"), None)
            if off is None or ext is None:
                continue
            try:
                x = int(off.get("x", "0")) / EMU_IN
                y = int(off.get("y", "0")) / EMU_IN
                w = int(ext.get("cx", "0")) / EMU_IN
                h = int(ext.get("cy", "0")) / EMU_IN
            except ValueError:
                continue

            # Ignore header/footer chrome and tiny pills/icons
            if y < 1.25 or y > 6.85 or w < 1.40 or h < 0.95:
                continue
            # Ignore full-bleed background panels
            if w > 12.6 and h > 5.5:
                continue

            prst = ""
            for g in sp_pr:
                if _local(g.tag) == "prstGeom":
                    prst = (g.get("prst") or "").lower()
            kind = "oval" if prst == "ellipse" else ("grp" if tag == "grpSp" else "rect")

            cx_mid = x + w / 2.0
            cy_mid = y + h / 2.0
            if kind == "oval" and 5.2 <= cx_mid <= 8.2 and 2.5 <= cy_mid <= 4.9 and w >= 1.7:
                has_center_oval = True
            elif (cx_mid < 5.2 or cx_mid > 8.2) and w >= 2.5 and h >= 1.1:
                quad_count += 1

            boxes.append((kind, round(x * 2), round(y * 2), round(w * 2), round(h * 2)))

        if len(boxes) < 4 or has_chart or has_timing:
            continue

        if has_center_oval and quad_count >= 4:
            sig: tuple = ("static_center_oval_quad_hub",)
        else:
            sig = ("static_grid", tuple(sorted(set(boxes))))
        fingerprints.setdefault(sig, []).append(s_idx)

    warnings: list[str] = []
    # v9.0 upgrade: delegate layout repetition, uniform card slop, stamped chrome,
    # and visual-modality checks to anti_template_gate.py when available.
    try:
        toolkit_dir = Path(__file__).resolve().parent.parent.parent
        if str(toolkit_dir) not in sys.path:
            sys.path.insert(0, str(toolkit_dir))
        from anti_template_gate import audit_anti_template

        report = audit_anti_template(files, allow_edit_existing=True)
        for msg in report["errors"] + report["warnings"]:
            if not msg.startswith("Gate 4 "):
                warnings.append(msg)
        return warnings
    except Exception:
        pass

    for sig, idxs in sorted(fingerprints.items(), key=lambda kv: kv[1][0]):
        if len(idxs) < 2:
            continue
        # Filter out slides belonging to the same consecutive Morph sequence or shared !! family
        distinct_clusters: list[int] = [idxs[0]]
        for nxt in idxs[1:]:
            prev = distinct_clusters[-1]
            same_morph_run = (nxt == prev + 1 and slide_has_morph.get(nxt, False))
            shared_fam = bool(slide_families.get(prev, set()) & slide_families.get(nxt, set()))
            if not same_morph_run and not shared_fam:
                distinct_clusters.append(nxt)
        if len(distinct_clusters) >= 2:
            label = sig[0]
            s_list = ", ".join(str(i) for i in distinct_clusters)
            warnings.append(
                f"slides [{s_list}]: reuse identical static layout archetype '{label}' across "
                f"unrelated sections! Fix: differentiate with On-Click Radial Bloom (<p:timing>), "
                f"3-Layer Parallax, SCQA/MECE, Infinite Zoom, Asymmetric Bento, or Waterfall Swimlanes."
            )
    return warnings


def find_rtl_morph_issues(files: Mapping[str, bytes]) -> tuple[list[str], list[str]]:
    """Run RTL/Morph, sequence completeness, chart BiDi, and anti-repetition checks across a package map."""
    all_errors: list[str] = []
    all_warnings: list[str] = []
    for part in sorted(n for n in files if _SLIDE_PART_RE.fullmatch(n)):
        errs, warns = check_rtl_and_morph_part(part, files[part])
        all_errors.extend(errs)
        all_warnings.extend(warns)
    all_warnings.extend(check_morph_sequence_completeness(files))
    all_warnings.extend(check_chart_bidi_parentheses(files))
    all_warnings.extend(check_layout_repetition(files))
    return all_errors, all_warnings


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Check PowerPoint slides for Arabic/RTL Morph and shaping hazards."
    )
    parser.add_argument("path", help="Path to a .pptx/.potx/.pptm/.ppsx file or slide XML")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Treat RTL/Morph warnings as fatal errors (non-zero exit).",
    )
    args = parser.parse_args()

    target = Path(args.path)
    if not target.is_file():
        sys.exit(f"Error: file not found: {target}")

    if target.suffix.lower() == ".xml":
        errors, warnings = check_rtl_and_morph_part(target.name, target.read_bytes())
    elif zipfile.is_zipfile(target):
        with zipfile.ZipFile(target, "r") as zf:
            files = {
                name: zf.read(name)
                for name in zf.namelist()
                if _SLIDE_PART_RE.fullmatch(name) or _CHART_PART_RE.fullmatch(name)
            }
        errors, warnings = find_rtl_morph_issues(files)
    else:
        sys.exit(f"Error: {target} is neither an XML file nor a ZIP/PPTX archive")

    for w in warnings:
        print(f"WARNING - {w}")
    for e in errors:
        print(f"ERROR - {e}")

    if errors or (args.strict and warnings):
        sys.exit(1)
    print(f"OK - 0 errors, {len(warnings)} warning(s)")


if __name__ == "__main__":
    main()
