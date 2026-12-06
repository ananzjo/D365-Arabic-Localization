# -*- coding: utf-8 -*-
"""Safe XLF minifier: removes pretty-print whitespace and blank lines only.

Does not alter <source>, <target>, attribute values, or <note> text content.
After minify, validates XML and trans-unit counts. Use Git LFS for *.xlf (see .gitattributes).
"""
from __future__ import annotations

import argparse
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
DEFAULT_DIR = REPO / "Translations"

TRANS_UNIT_RE = re.compile(r"<trans-unit\b", re.I)


def minify_text(text: str) -> str:
    """Strip line edges and drop blank lines; preserve in-tag content."""
    lines = [line.strip() for line in text.splitlines()]
    lines = [line for line in lines if line]
    if not lines:
        return text
    return "\n".join(lines) + "\n"


def validate_xlf(text: str, path: Path) -> None:
    if "</xliff>" not in text:
        raise ValueError(f"{path.name}: missing </xliff> closing tag")
    # ElementTree parse catches malformed XML
    ET.fromstring(text.encode("utf-8"))


def count_units(text: str) -> int:
    return len(TRANS_UNIT_RE.findall(text))


def process_file(path: Path, dry_run: bool) -> tuple[int, int]:
    before = path.read_bytes()
    original = before.decode("utf-8")
    units_before = count_units(original)

    minified = minify_text(original)
    units_after = count_units(minified)
    if units_before != units_after:
        raise ValueError(
            f"{path.name}: trans-unit count changed {units_before} -> {units_after}"
        )

    validate_xlf(minified, path)
    after_bytes = minified.encode("utf-8")

    if not dry_run and after_bytes != before:
        path.write_bytes(after_bytes)

    return len(before), len(after_bytes)


def main() -> int:
    parser = argparse.ArgumentParser(description="Safe minify for XLIFF translation files.")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Report sizes only; do not write files.",
    )
    parser.add_argument(
        "--file",
        type=Path,
        action="append",
        dest="files",
        help="Specific XLF file(s). Default: all Translations/*.xlf",
    )
    args = parser.parse_args()

    paths = args.files or sorted(DEFAULT_DIR.glob("*.xlf"))
    if not paths:
        print("No XLF files found.", file=sys.stderr)
        return 1

    total_before = 0
    total_after = 0
    mode = "DRY-RUN" if args.dry_run else "WRITE"
    print(f"Mode: {mode}")
    print(f"{'File':<45} {'Before':>12} {'After':>12} {'Saved':>10} {'%':>6}")
    print("-" * 90)

    for path in paths:
        path = path.resolve()
        if not path.exists():
            print(f"SKIP missing: {path}", file=sys.stderr)
            continue
        b, a = process_file(path, args.dry_run)
        total_before += b
        total_after += a
        saved = b - a
        pct = (saved / b * 100) if b else 0.0
        print(f"{path.name:<45} {b:>12,} {a:>12,} {saved:>10,} {pct:>5.1f}%")

    print("-" * 90)
    total_saved = total_before - total_after
    total_pct = (total_saved / total_before * 100) if total_before else 0.0
    print(
        f"{'TOTAL':<45} {total_before:>12,} {total_after:>12,} "
        f"{total_saved:>10,} {total_pct:>5.1f}%"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
