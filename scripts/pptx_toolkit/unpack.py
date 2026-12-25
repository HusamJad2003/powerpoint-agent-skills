"""Safely unpack a PowerPoint OOXML package (.pptx/.potx/.pptm/.ppsx) into a directory.

Uses safe_extract() to prevent Zip Slip, Windows drive-anchored paths, and symlinks.

Usage:
    python scripts/pptx_toolkit/unpack.py deck.pptx [out_dir]
"""

from __future__ import annotations

import argparse
import sys
import zipfile
from pathlib import Path

_SCRIPT_DIR = Path(__file__).resolve().parent
if str(_SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPT_DIR))

from office.helpers import OOXML_FAMILY, safe_extract  # noqa: E402


def unpack_package(package: Path, out_dir: Path) -> Path:
    if not package.is_file():
        raise FileNotFoundError(f"Package not found: {package}")
    if package.suffix.lower() not in OOXML_FAMILY or OOXML_FAMILY[package.suffix.lower()] != "pptx":
        raise ValueError(
            f"Unsupported extension '{package.suffix}'. Expected .pptx, .potx, .pptm, or .ppsx"
        )
    if not zipfile.is_zipfile(package):
        raise ValueError(
            f"{package} is corrupt, password-protected, or a legacy binary .ppt (not a ZIP archive)"
        )
    out_dir.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(package, "r") as zf:
        safe_extract(zf, out_dir)
    return out_dir


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Safely unpack a PowerPoint file (.pptx/.potx/.pptm/.ppsx)."
    )
    parser.add_argument("package", help="Path to input .pptx/.potx/.pptm/.ppsx file")
    parser.add_argument(
        "out_dir",
        nargs="?",
        default=None,
        help="Destination directory (default: <stem>_unpacked)",
    )
    args = parser.parse_args()

    package = Path(args.package)
    out_dir = Path(args.out_dir) if args.out_dir else package.with_name(f"{package.stem}_unpacked")
    try:
        dest = unpack_package(package, out_dir)
    except (OSError, ValueError, zipfile.BadZipFile) as exc:
        sys.exit(f"Error: {exc}")
    print(f"Unpacked {package} -> {dest}")


if __name__ == "__main__":
    main()
