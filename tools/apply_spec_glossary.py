# -*- coding: utf-8 -*-
"""Apply Qualitative / Quantitative / Primary Specification glossary."""
from __future__ import annotations

import html
import re
from pathlib import Path

ROOT = Path(r"E:\Github_Repos\D365-Arabic-Localization\Translations")

# Exact source -> target (user glossary)
MAP: dict[str, str] = {
    "Qualitative": "مواصفة نوعية",
    "Quantitative": "مواصفة كمية",
    "Primary Specification": "مواصفة أساسية",
    # Compound captions that include these terms
    "Qualitative Status (Manual)": "حالة المواصفة النوعية (يدوي)",
}

UNIT = re.compile(
    r"(<source>)(.*?)(</source>)(.*?)(<target[^>]*>)(.*?)(</target>)",
    re.DOTALL,
)


def process(path: Path) -> tuple[int, dict[str, tuple[str, str]]]:
    text = path.read_text(encoding="utf-8")
    changed = 0
    unique: dict[str, tuple[str, str]] = {}

    def repl(m: re.Match[str]) -> str:
        nonlocal changed
        src = html.unescape(m.group(2))
        mid = m.group(4)
        cur = html.unescape(m.group(6))
        if "</trans-unit>" in mid or "<source>" in mid:
            return m.group(0)
        if src not in MAP:
            return m.group(0)
        new = MAP[src]
        if cur == new:
            return m.group(0)
        changed += 1
        unique.setdefault(src, (cur, new))
        return (
            m.group(1)
            + m.group(2)
            + m.group(3)
            + mid
            + m.group(5)
            + html.escape(new)
            + m.group(7)
        )

    new_text = UNIT.sub(repl, text)
    if changed:
        path.write_text(new_text, encoding="utf-8", newline="\n")
    return changed, unique


def main() -> None:
    total = 0
    report: list[str] = []
    for path in sorted(ROOT.glob("*.xlf")):
        n, unique = process(path)
        total += n
        if n:
            report.append(f"FILE: {path.name}  units={n}  unique={len(unique)}")
            for src, (old, new) in sorted(unique.items()):
                report.append(f"  EN: {src}")
                report.append(f"     WAS: {old}")
                report.append(f"     NOW: {new}")
            report.append("")
        else:
            report.append(f"FILE: {path.name}  units=0")
    out = Path(r"E:\Github_Repos\D365-Arabic-Localization\output\spec-glossary-applied.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(report) + f"\nTOTAL={total}\n", encoding="utf-8")
    print(out.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
