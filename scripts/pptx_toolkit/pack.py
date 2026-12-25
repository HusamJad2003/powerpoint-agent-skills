"""Atomically pack an unpacked PowerPoint OOXML directory into a clean archive.

Strips ZIP folder entries (cloud co-editing safe), stores [Content_Types].xml
uncompressed (ZIP_STORED) first, uses POSIX forward slashes inside the archive,
and writes atomically via temp file + os.replace(). Eliminates bash `zip -XrDy`.

Usage:
    python scripts/pptx_toolkit/pack.py unpacked_dir out.pptx
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

_SCRIPT_DIR = Path(__file__).resolve().parent
if str(_SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPT_DIR))

from office.helpers import OOXML_FAMILY, rezip  # noqa: E402


def pack_package(src_dir: Path, out_path: Path) -> Path:
    if not src_dir.is_dir():
        raise FileNotFoundError(f"Directory not found: {src_dir}")
    if not (src_dir / "[Content_Types].xml").is_file():
        raise ValueError(
            f"{src_dir} does not contain [Content_Types].xml — is it an unpacked OOXML package?"
        )
    if out_path.suffix.lower() not in OOXML_FAMILY or OOXML_FAMILY[out_path.suffix.lower()] != "pptx":
        raise ValueError(
            f"Unsupported output extension '{out_path.suffix}'. Expected .pptx, .potx, .pptm, or .ppsx"
        )
    rezip(src_dir, out_path)
    return out_path


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Atomically pack an unpacked PowerPoint directory into .pptx/.potx/.pptm/.ppsx."
    )
    parser.add_argument("unpacked_dir", help="Path to unpacked OOXML directory")
    parser.add_argument("out_file", help="Path to output .pptx/.potx/.pptm/.ppsx file")
    args = parser.parse_args()

    try:
        dest = pack_package(Path(args.unpacked_dir), Path(args.out_file))
    except (OSError, ValueError) as exc:
        sys.exit(f"Error: {exc}")
    print(f"Packed {args.unpacked_dir} -> {dest}")


if __name__ == "__main__":
    main()
