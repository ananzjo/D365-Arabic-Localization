# -*- coding: utf-8 -*-
"""Board Grade + Set Est. Time glossary."""
from pathlib import Path
import re
import html

TRANSLATIONS = Path(r"E:\Github_Repos\D365-Arabic-Localization\Translations")

SOURCE_MAP = {
    "Set Est. Time (Min)": "الوقت المتوقع (دقيقة)",
    "Total Set Est. Time (Min)": "إجمالي الوقت المتوقع (دقيقة)",
    "Board Grade": "تركيبة الورق",
    "Board Grade Description": "وصف تركيبة الورق",
    "Alt. Board Grade": "تركيبة ورق بديلة",
    "Alt. Board Grade Desc.": "وصف تركيبة ورق بديلة",
    "Approve Alt. Board Grade": "الموافقة على تركيبة ورق بديلة",
    "Actual Board Grade": "تركيبة الورق الفعلية",
    "Actual Board Grade Desc.": "وصف تركيبة الورق الفعلية",
    "Customer Board Grade": "تركيبة ورق العميل",
    "Cust. Board Grade Desc.": "وصف تركيبة ورق العميل",
    "Secondary Board Grade": "تركيبة ورق ثانوية",
    "Secondary Board Grade 1": "تركيبة ورق ثانوية 1",
    "Secondary Board Grade 1 Desc.": "وصف تركيبة ورق ثانوية 1",
    "Secondary Board Grade 2": "تركيبة ورق ثانوية 2",
    "Secondary Board Grade 2 Desc.": "وصف تركيبة ورق ثانوية 2",
    "PDI-Board Grade": "تركيبة الورق (PDI)",
    "PDI-Board Grade Description": "وصف تركيبة الورق (PDI)",
    "Schedule-Board Grade": "تركيبة ورق الجدولة",
    "Schedule- Board Grade Description": "وصف تركيبة ورق الجدولة",
    "Board Grade Selection": "اختيار تركيبة الورق",
    "Board Grade Template List": "قائمة قالب تركيبة الورق",
    "Board Grade Templete Sub": "قالب فرعي لتركيبة الورق",
    "Certify Board Grade": "اعتماد تركيبة الورق",
    "Check Board Grade Items": "التحقق من أصناف تركيبة الورق",
    "Delete Board Grade": "حذف تركيبة الورق",
    "Update Board Grade": "تحديث تركيبة الورق",
    "MSP Board Grade": "تركيبة الورق (MSP)",
}

# Longest first — fix legacy bad Arabic / BG clutter in targets
TARGET_REPLACEMENTS = [
    ("درجة اللوح", "تركيبة الورق"),
    ("درجات اللوح", "تركيبات الورق"),
    ("درجة لوح", "تركيبة الورق"),
    ("Board Grade", "تركيبة الورق"),
    ("board grade", "تركيبة الورق"),
    ("(BG)", ""),
    ("تركيبة الورق ", "تركيبة الورق "),
]

unit_re = re.compile(
    r"(<trans-unit\b[^>]*>\s*<source>(.*?)</source>)(.*?)(</trans-unit>)",
    re.S,
)
target_re = re.compile(r"(<target(?:\s[^>]*)?>)(.*?)(</target>)", re.S)


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def clean_target(t: str) -> str:
    for old, new in TARGET_REPLACEMENTS:
        t = t.replace(old, new)
    while "  " in t:
        t = t.replace("  ", " ")
    return t.strip()


total = 0
for path in sorted(TRANSLATIONS.glob("*.xlf")):
    text = path.read_text(encoding="utf-8")
    counts = [0]

    def repl(m: re.Match) -> str:
        head, source_raw, mid, end = m.group(1), m.group(2), m.group(3), m.group(4)
        source = html.unescape(source_raw)
        tm = target_re.search(mid)
        if not tm:
            return m.group(0)
        old_t = html.unescape(tm.group(2))
        new_t = old_t
        if source in SOURCE_MAP:
            new_t = SOURCE_MAP[source]
        elif "Board Grade" in source or "board grade" in source.lower():
            new_t = clean_target(old_t)
        elif "Set Est. Time" in source:
            new_t = clean_target(old_t)
        elif re.search(r"Board Grade|board grade|درجة اللوح|\(BG\)", old_t):
            new_t = clean_target(old_t)
        if new_t == old_t:
            return m.group(0)
        open_tag = tm.group(1)
        if "state=" not in open_tag:
            open_tag = '<target state="translated">'
        elif 'state="translated"' not in open_tag:
            open_tag = re.sub(r'state="[^"]*"', 'state="translated"', open_tag)
        new_mid = mid[: tm.start()] + open_tag + esc(new_t) + tm.group(3) + mid[tm.end() :]
        counts[0] += 1
        return head + new_mid + end

    new_text = unit_re.sub(repl, text)
    if counts[0]:
        path.write_text(new_text, encoding="utf-8")
    print(f"{path.name}: {counts[0]}")
    total += counts[0]

print(f"TOTAL={total}")
