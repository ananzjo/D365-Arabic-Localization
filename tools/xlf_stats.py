# -*- coding: utf-8 -*-
from pathlib import Path
import re

root = Path(r"E:/Github_Repos/D365-Arabic-Localization/Translations")
for p in sorted(root.glob("*.xlf")):
    t = p.read_text(encoding="utf-8", errors="ignore")
    units = len(re.findall(r"<trans-unit", t))
    m = re.search(r'original="([^"]+)"', t)
    tl = re.search(r'target-language="([^"]+)"', t)
    print(
        f"{p.name}|orig={m.group(1) if m else '?'}|tl={tl.group(1) if tl else '?'}|units={units}|size={p.stat().st_size}"
    )
