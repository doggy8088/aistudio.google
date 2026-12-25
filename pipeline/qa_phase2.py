"""Phase 2 structural parity: every extracted en page must have a zh twin
with the same heading count, image count, link count and fence count.

Since 2026-12-15 only case-studies is extracted; learn moved to the
official .md source and is covered by qa_global.py against clean/en."""
import re
import sys
from pathlib import Path

BASE = Path(__file__).parent
issues = []
en_files = sorted((BASE / "source/en/case-studies").glob("*.md")) + \
    [BASE / "source/en/case-studies.md"]
for en in en_files:
    rel = en.relative_to(BASE / "source/en")
    zh = BASE / "source/zh-tw" / rel
    if not zh.exists():
        issues.append(f"{rel}: missing zh file")
        continue
    et, zt = en.read_text(encoding="utf-8"), zh.read_text(encoding="utf-8")
    for name, pat in (("headings", r"^#{1,6} "), ("images", r"!\["),
                      ("links", r"\]\("), ("fences", r"^```")):
        a, b = len(re.findall(pat, et, re.M)), len(re.findall(pat, zt, re.M))
        if a != b:
            issues.append(f"{rel}: {name} en={a} zh={b}")
# simplified-char / banned-word scan (same lists as qa_global.py)
import re as _re
_qa = (BASE / "qa_global.py").read_text(encoding="utf-8")
SIMP = _re.search(r'SIMP_CHARS = "([^"]+)"', _qa).group(1)
BAN = eval(_re.search(r"BANNED = (\[[^\]]+\])", _qa) or _re.search(r"BAN_WORDS = (\[[^\]]+\])", _qa).group(1))
for en in en_files:
    rel = en.relative_to(BASE / "source/en")
    zh = BASE / "source/zh-tw" / rel
    if not zh.exists():
        continue
    zt = zh.read_text(encoding="utf-8")
    for ch in SIMP:
        if ch in zt:
            issues.append(f"{rel}: simplified char {ch}")
    for w in BAN:
        if w in zt:
            issues.append(f"{rel}: banned word {w}")

print(f"checked {len(en_files)} phase-2 files; {len(issues)} issues")
for i in issues:
    print(" -", i)
sys.exit(1 if issues else 0)
