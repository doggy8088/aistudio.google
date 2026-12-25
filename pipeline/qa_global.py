#!/usr/bin/env python3
"""Global QA over the whole zh-TW corpus vs clean/en sources.

Per file checks:
- fenced code blocks identical after dedent-normalisation
- inline code span sequence identical
- heading anchors {#id} identical (as sets, in order)
- link/image targets identical (multiset)
- pipe-table row counts equal
- {% residue outside code blocks
- simplified-char residue + banned mainland vocabulary outside code blocks
Report-only: writes qa-report.json, prints summary.
"""
import json
import re
from collections import Counter
from pathlib import Path

BASE = Path(__file__).parent
FENCE_RE = re.compile(r"^(\s*)(`{3,}|~{3,})(.*)$")
SIMP_CHARS = "们这为与对开关间现么无云户个东车马龙贝页风飞爱国红时实点过进远运达还应让给据处备复杂类单万亿"
BAN_WORDS = ["信息", "視頻", "網絡", "軟件", "創建", "默認", "賬", "羣",
             "教程", "窗口", "質量", "文件夾", "數據", "設置",
             "雲盤", "截圖軟件", "激活", "審核通過", "應用程序", "權杖"]

# PIPELINE §8.1: the live page's MS-MARKETING-AUDIO-SHOWCASE content
# (voice-tag lists, Heist dialogue voices) is DIV/SPAN text the walker
# cannot capture as code spans, and the table-row-3 tags are stripped by
# HTML parsing in en; zh keeps the faithful translation, so these spans
# are legitimately extra in zh. Exemption is exact-count: any other span
# difference still fails, and a stale exemption (spans missing from zh)
# is reported as its own issue.
# 2026-12-15: learn moved to the official .md source, which carries the
# audio-showcase / SVG-label spans the DOM walker used to drop, so the
# former exemptions for gemini-3-8-flash-tts-developer-guide and
# nano-banana-3-developer-guide are no longer needed.
SPAN_EXEMPT = {}
EN_SPAN_EXEMPT = {}


def blocks_of(text):
    lines = text.split("\n")
    blocks, i = [], 0
    while i < len(lines):
        m = FENCE_RE.match(lines[i])
        if not m:
            i += 1
            continue
        fence, indent = m.group(2), m.group(1)
        j = i + 1
        while j < len(lines):
            cm = FENCE_RE.match(lines[j])
            if cm and cm.group(2)[0] == fence[0] and len(cm.group(2)) >= len(fence) \
                    and not cm.group(3).strip():
                break
            j += 1
        if j >= len(lines):
            j = len(lines) - 1
        blocks.append((i, j, indent, "\n".join(lines[i:j + 1])))
        i = j + 1
    return blocks


def dedent(raw, indent):
    return "\n".join(ln[len(indent):] if indent and ln.startswith(indent) else ln
                     for ln in raw.split("\n"))


def strip_fences(text):
    out, in_f, fc = [], False, ""
    for ln in text.split("\n"):
        m = FENCE_RE.match(ln)
        if m and (not in_f or (m.group(2)[0] == fc and not m.group(3).strip())):
            in_f = not in_f
            fc = m.group(2)[0] if in_f else ""
            continue
        if not in_f:
            out.append(ln)
    return "\n".join(out)


def inline_spans(text):
    no_fence = strip_fences(text)
    return [m.group(2) for m in re.finditer(r"(`+)((?:(?!\n[ \t]*\n).)+?)\1", no_fence, flags=re.S)]


def anchors(text):
    return re.findall(r"\{#([^}]+)\}", strip_fences(text))


def links(text):
    t = strip_fences(text)
    t = re.sub(r"`[^`\n]*`", "", t)
    return Counter(re.findall(r"\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)", t)) + \
        Counter(re.findall(r"src=\"([^\"]+)\"", t)) + \
        Counter(re.findall(r"\]\((https?://[^)\s]+)\)", t))


def table_rows(text):
    # count lines in runs of >=2 consecutive pipe-starting lines (real tables);
    # isolated pipe lines are usually wrapped inline-code examples
    t = strip_fences(text)
    total, run = 0, 0
    for ln in t.split("\n"):
        if ln.strip().startswith("|"):
            run += 1
        else:
            if run >= 2:
                total += run
            run = 0
    if run >= 2:
        total += run
    return total


def main():
    en_root = BASE / "clean" / "en"
    zh_root = BASE / "source" / "zh-tw"
    files = sorted(p.relative_to(en_root) for p in en_root.rglob("*.md")
                   if "terms-archive" not in p.parts)
    problems = {}
    simp_hits = Counter()
    ban_hits = Counter()
    for rel in files:
        en = (en_root / rel).read_text(encoding="utf-8")
        zhp = zh_root / rel
        if not zhp.exists():
            problems.setdefault("missing", []).append(str(rel))
            continue
        zh = zhp.read_text(encoding="utf-8")
        issues = []
        def norm_block(raw):
            # a prose colon directly before an inline fence marker may be
            # localised to full-width in zh-TW prose; normalise that one case
            return raw.replace("：```", ":```").replace("：~~~", ":~~~")
        # upstream mid-line fence openings (list item ending in ':```lang')
        # flip naive fence pairing in a few files; apply build_site's split
        # to both sides first so pairing reflects the rendered structure
        import importlib.util as _ilu
        _spec = _ilu.spec_from_file_location("build_site", BASE / "build_site.py")
        _bs = _ilu.module_from_spec(_spec)
        _spec.loader.exec_module(_bs)
        en_p = _bs.split_midline_fences(en)
        zh_p = _bs.split_midline_fences(zh)
        eb = [norm_block(dedent(b[3], b[2])) for b in blocks_of(en_p)]
        zb = [norm_block(dedent(b[3], b[2])) for b in blocks_of(zh_p)]
        if eb != zb:
            issues.append(f"fences {len(eb)} vs {len(zb)} differ")
        norm = lambda spans: Counter(" ".join(s.split()) for s in spans)
        es, zs = norm(inline_spans(en)), norm(inline_spans(zh))
        enx = EN_SPAN_EXEMPT.get(str(rel))
        if enx:
            if any(es[s] < c for s, c in enx.items()):
                issues.append("en span exemption stale (exempt spans missing from en)")
            es = es - enx
        ex = SPAN_EXEMPT.get(str(rel))
        if ex:
            if any(zs[s] < c for s, c in ex.items()):
                issues.append("span exemption stale (exempt spans missing from zh)")
            zs = zs - ex
        if es != zs:
            issues.append("inline spans differ (multiset, ws-normalised)")
        if anchors(en) != anchors(zh):
            issues.append(f"anchors {anchors(en)} vs {anchors(zh)}")
        if links(en) != links(zh):
            d1 = links(en) - links(zh)
            d2 = links(zh) - links(en)
            issues.append(f"links differ -en:{dict(d1)} +zh:{dict(d2)}")
        if table_rows(en) != table_rows(zh):
            issues.append(f"table rows {table_rows(en)} vs {table_rows(zh)}")
        prose = strip_fences(zh)
        prose = re.sub(r"`[^`\n]*`", "", prose)
        if "{%" in prose:
            issues.append("{% residue")
        for ch in SIMP_CHARS:
            c = prose.count(ch)
            if c:
                simp_hits[ch] += c
                issues.append(f"simp char {ch} x{c}")
        for w in BAN_WORDS:
            c = prose.count(w)
            if c:
                ban_hits[w] += c
                issues.append(f"banned word {w} x{c}")
        c = len(re.findall(r"用戶(?!端)", prose))
        if c:
            ban_hits["用戶(bare)"] += c
            issues.append(f"banned word 用戶(bare) x{c}")
        c = len(re.findall(r"登錄(?![表檔])", prose))
        if c:
            ban_hits["登錄(bare)"] += c
            issues.append(f"banned word 登錄(bare) x{c}")
        if issues:
            problems[str(rel)] = issues
    report = {"files_checked": len(files), "files_with_issues": len(problems),
              "simp_hits": dict(simp_hits), "ban_hits": dict(ban_hits),
              "problems": problems}
    (BASE / "qa-report.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"checked {len(files)} files; {len(problems)} with issues")
    print("simp hits:", dict(simp_hits))
    print("ban hits:", dict(ban_hits))
    for k, v in list(problems.items())[:40]:
        print(k, "->", v)


if __name__ == "__main__":
    main()
