#!/usr/bin/env python3
"""Assemble the publishable MkDocs site into repo/ from the translated corpus.

- source/zh-tw/**            -> repo/docs/**          (paths mirror the original site)
- clean/en/docs/terms-archive -> repo/docs/docs/terms-archive (legal archive, English)
- homepage                    -> repo/docs/index.html  (redirect to /docs/, in this script)
- site-assets/aistudio-v11.css -> repo/docs/assets/ (official-style theme)
- internal /docs & /api-reference links get a trailing slash (directory URLs);
  absolute aistudio.google.com/docs|api-reference links become local;
  ](/logs) app links become absolute aistudio.google.com URLs.
  Link rewriting never touches fenced code blocks or inline code spans.
"""
import re
import shutil
from pathlib import Path

BASE = Path(__file__).parent
REPO = BASE / "repo"
DOCS = REPO / "docs"
FENCE_RE = re.compile(r"^(\s*)(`{3,}|~{3,})(.*)$")

REDIRECT_HTML = """<!DOCTYPE html>
<html lang="zh-TW">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Google AI Studio 文件｜繁體中文版</title>
<meta name="description" content="Google AI Studio 與 Gemini API 官方文件的繁體中文翻譯，每日同步官方版本。">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Google AI Studio 文件｜繁體中文版">
<meta property="og:locale" content="zh_TW">
<meta property="og:title" content="Google AI Studio 文件｜繁體中文版">
<meta property="og:description" content="Google AI Studio 與 Gemini API 官方文件的繁體中文翻譯，每日同步官方版本。">
<meta property="og:url" content="https://aistudio.gh.miniasp.com/docs/">
<meta property="og:image" content="https://aistudio.gh.miniasp.com/assets/og-image.png">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Google AI Studio 文件｜繁體中文版">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="https://aistudio.gh.miniasp.com/docs/">
<meta http-equiv="refresh" content="0; url=/docs/">
<script>window.location.replace("/docs/");</script>
</head>
<body>
<p>正在前往 <a href="/docs/">Google AI Studio 文件（繁體中文版）</a>…</p>
</body>
</html>
"""


def _local_url(m):
    section, path, query, anchor = m.group(1), m.group(2) or "", m.group(3) or "", m.group(4) or ""
    if path.endswith("/index"):
        path = path[: -len("/index")]
    elif path == "/index":
        path = ""
    if not path:
        path = "/"
    elif not path.endswith("/"):
        path += "/"
    return "](" + "/" + section + path + query + anchor + ")"


def rewrite_links_in_line(line):
    # split out inline code spans and rewrite links only in prose segments
    parts = re.split(r"(`+[^`]*?`+)", line)
    for i, seg in enumerate(parts):
        if i % 2 == 1:
            continue
        seg = re.sub(r"\]\(https://aistudio\.google\.com(/(?:docs|api-reference|learn|case-studies)[^)\s]*)\)",
                     r"](\1)", seg)
        seg = re.sub(r"\]\(/(docs|api-reference|learn|case-studies)(/[^)\s?#]*)?(\?[^)\s#]*)?(#[^)\s]*)?\)",
                     _local_url, seg)
        seg = seg.replace("](/logs)", "](https://aistudio.google.com/logs)")
        # endpoints that exist on the origin but are outside the mirrored corpus
        seg = seg.replace("](/api-reference/models/predict/)",
                          "](https://aistudio.google.com/api-reference/models/predict)")
        seg = seg.replace("](/api-reference/models/predict-long-running/)",
                          "](https://aistudio.google.com/api-reference/models/predict-long-running)")
        parts[i] = seg
    return "".join(parts)


MIDLINE_FENCE_RE = re.compile(r"^(.*?[：:](?:\*\*)?)\s*(`{3,}|~{3,})(\w*)\s*$")
# 2026-12-16: numbered list item that is only a fence opener ("4. ```prompt")
LIST_FENCE_RE = re.compile(r"^(\s*\d+\.)\s+(`{3,}|~{3,})(\w*)\s*$")


def split_midline_fences(text):
    """Upstream quirk: a few list items end with `:**```lang`, opening a fence
    mid-line. Python-Markdown/superfences then swallows the following prose
    into the code block. Split the fence onto its own line (list-content
    indent) so the page renders as intended. Only fires when a fence marker
    sits at end-of-line right after a colon — verified to match only the
    known upstream cases (coding-agents x2, lyria x3)."""
    out = []
    for ln in text.split("\n"):
        m = MIDLINE_FENCE_RE.match(ln) or LIST_FENCE_RE.match(ln)
        if m and m.group(1).strip() and not m.group(1).lstrip().startswith(("`", "~")):
            prose = m.group(1)
            base = len(ln) - len(ln.lstrip())
            is_list = bool(re.match(r"^\s*(?:[-*]|\d+\.)\s", ln))
            # content/closing fences in the source sit at the item content
            # indent: base+2 for top-level items, base for already-indented ones
            fence_indent = " " * (base + 2 if base == 0 else base) if is_list else " " * base
            out.append(prose)
            out.append(fence_indent + m.group(2) + m.group(3))
        else:
            out.append(ln)
    return "\n".join(out)


def fix_coding_agents(text):
    """coding-agents.md: two sections sit after mid-line fences, so clean.py
    left their {% id %} shortcodes unconverted; as prose they must use {#id}
    (converted only outside fenced code). Also dedent the trailing
    'What's next' block (source indents it by 2, which would trap it inside
    the preceding list)."""
    out, in_f, fc = [], False, ""
    for ln in text.split("\n"):
        m = FENCE_RE.match(ln)
        if m and (not in_f or (m.group(2)[0] == fc and not m.group(3).strip())):
            in_f = not in_f
            fc = m.group(2)[0] if in_f else ""
            out.append(ln)
            continue
        if not in_f:
            ln = re.sub(r"\{%\s*id=\"([^\"]+)\"\s*%\}", r"{#\1}", ln)
            # headings indented by the source render as plain paragraphs;
            # dedent them so they become real headings
            ln = re.sub(r"^ {1,3}(#{1,4} )", r"\1", ln)
        out.append(ln)
    lines = out
    for i, ln in enumerate(lines):
        if ln.startswith("## ") and "{#whats-next}" in ln:
            lines[i:] = [l[2:] if l.startswith("  ") else l for l in lines[i:]]
            break
    return "\n".join(lines)


def fix_lyria(text):
    """lyria-prompt-guide.md: the 'Lyria RealTime steering set' heading is
    indented by 2 in the source and renders as a plain paragraph; dedent it."""
    out, in_f, fc = [], False, ""
    for ln in text.split("\n"):
        m = FENCE_RE.match(ln)
        if m and (not in_f or (m.group(2)[0] == fc and not m.group(3).strip())):
            in_f = not in_f
            fc = m.group(2)[0] if in_f else ""
            out.append(ln)
            continue
        if not in_f and "Lyria RealTime" in ln and "操控組合" in ln:
            ln = ln.lstrip()
        out.append(ln)
    return "\n".join(out)


def rewrite_links(text):
    out, in_f, fc = [], False, ""
    for ln in text.split("\n"):
        m = FENCE_RE.match(ln)
        if m and (not in_f or (m.group(2)[0] == fc and not m.group(3).strip())):
            in_f = not in_f
            fc = m.group(2)[0] if in_f else ""
            out.append(ln)
            continue
        out.append(ln if in_f else rewrite_links_in_line(ln))
    return "\n".join(out)


def fix_volley2(text):
    """case-studies/volley-2.md: the official page's DOM interleaves two
    Cartwheel segments into Volley's model list (related-content module
    text pulled in by the extractor). Strip them at staging so the
    published article is Volley-only; en/zh sources stay untouched."""
    start = "**以 Imagen 3 進行 AI 驅動的角色構思**"
    end = "**以 Gemini 2.0 Flash 與 Veo 2 產生動態遊戲圖像**"
    i, j = text.find(start), text.find(end)
    if i != -1 and j != -1 and i < j:
        text = text[:i] + text[j:]
    return text


CASE_CARD_RE = re.compile(r"^- !\[案例研究圖片\]\(https://[^)]+\)閱讀案例(.+)$")
CASE_MODEL_RE = re.compile(
    r"(Gemini \d+(?:\.\d+)? (?:Pro Image|Flash Image|Flash-Lite|Pro|Flash)"
    r"|Gemini Flash-Lite|Gemini \d+(?:\.\d+)?|Veo \d|Imagen \d|Lyria \d|Gemma)")
CASE_SLUGS = {
    "re:cap": "recap", "Calm Studios": "calm-studios", "AddGlow": "addglow",
    "Wolffun Game": "wolffun-game", "Holywater": "holywater", "Diia": "diia",
    "Assort Health": "assorthealth", "CompScience": "compscience",
    "Forio": "forio", "Resemble AI": "resembleai", "InstaLILY": "instalily",
    "Shopify": "shopify", "Ava": "ava", "Toongether": "toongether",
    "HubX": "hubx", "Pascal AI": "pascalai", "Raindrop": "raindrop",
    "Bug0": "bug0", "Firecrawl": "firecrawl", "Passionfroot": "passionfroot",
    "Toonsutra 2": "toonsutra-2", "Synthesia": "synthesia", "Volley": "volley-2",
    "fal": "fal", "Promise Studios": "promisestudios", "Spline": "spline",
    "Harvey": "harvey", "Wolf Games": "wolfgames", "Vela Partners": "vela",
    "Jolt AI": "joltai", "Optimal AI": "optimalai", "Langbase": "langbase",
    "CalCam": "calcam", "tldraw": "tldraw", "Rooms": "rooms",
    "Viggle": "viggle", "Sublayer": "sublayer", "Sourcegraph": "sourcegraph",
    "AgentOps": "agentops",
}


def fix_case_index(text):
    """case-studies.md (section index): the extractor flattened each
    showcase card into one run-on line (thumbnail + 'Read case' + company
    + model names, no link). Rewrite each card as a clean list item:
    the case page's zh title as a link, plus its model tags."""
    out = []
    for ln in text.split("\n"):
        m = CASE_CARD_RE.match(ln)
        if not m:
            out.append(ln)
            continue
        tail = m.group(1)
        models = CASE_MODEL_RE.findall(tail)
        company = tail[: tail.index(models[0])] if models else tail
        slug = CASE_SLUGS.get(company)
        if company == "Cartwheel":
            slug = "cartwheel-2" if models == ["Gemini 2.5 Flash Image"] else "cartwheel"
        if not slug:
            out.append(ln)
            continue
        title = page_title(f"case-studies/{slug}")
        suffix = f"（{'、'.join(models)}）" if models else ""
        out.append(f"- [{title}](https://aistudio.google.com/case-studies/{slug}){suffix}")
    return "\n".join(out)


def stage_text(text, rel):
    text = split_midline_fences(text)
    if rel.as_posix() == "docs/coding-agents.md":
        text = fix_coding_agents(text)
    elif rel.as_posix() == "docs/lyria-prompt-guide.md":
        text = fix_lyria(text)
    elif rel.as_posix() == "case-studies/volley-2.md":
        text = fix_volley2(text)
    elif rel.as_posix() == "case-studies.md":
        text = fix_case_index(text)
    return rewrite_links(text)


def copy_tree(src_root, count, parents=frozenset(), site_prefix=""):
    """Stage a source tree into DOCS. site_prefix is the tree's path
    inside the site ('' for the corpus root, 'docs/terms-archive' for
    the English archive tree). Parent pages (per the nav spec) are
    staged as <path>/index.md — same URL, but the sidebar section
    label then links to the page itself.
    Landing alias: <section>/index.md is skipped when <section>.md
    exists in the same tree — MkDocs maps both to the same URL
    (/<section>/), so the alias file would collide and its own URL
    /<section>/index/ would 404 (2026-11-23: learn/index vs learn).
    The alias stays in source/ + manifests for change detection; its
    zh twin is kept in sync with the landing page."""
    all_rels = {p.relative_to(src_root).as_posix()
                for p in src_root.rglob("*.md")}
    for p in sorted(src_root.rglob("*.md")):
        rel = p.relative_to(src_root)
        if rel.name == "index.md" and str(rel.parent) != ".":
            landing = rel.parent.as_posix() + ".md"
            if landing in all_rels:
                continue
        site_rel = (site_prefix + "/" + rel.as_posix()) if site_prefix else rel.as_posix()
        url = site_rel[: -len(".md")]
        if url in parents:
            dst = DOCS / url / "index.md"
        else:
            dst = DOCS / site_rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(stage_text(p.read_text(encoding="utf-8"), rel), encoding="utf-8")
        count[0] += 1


NAV_MARKER = "# === generated nav (build_site.py, from nav-tree.json) ==="
SKIP_GROUPS = {"How agents should use this documentation",
               "Agent setup & developer tooling", "Optional"}


def llms_groups():
    """Fallback grouping from llms.txt (flat) when nav-tree.json is
    absent: [(group title, [url paths])] in official order."""
    llms_path = BASE / "llms.txt"
    if not llms_path.exists():
        return [], []
    text = llms_path.read_text(encoding="utf-8")
    docs_groups, api_groups = [], []
    for chunk in re.split(r"^## ", text, flags=re.M)[1:]:
        name = chunk.splitlines()[0].strip()
        if name in SKIP_GROUPS:
            continue
        urls = []
        for _t, url in re.findall(
                r"\[([^\]]+)\]\(https://aistudio\.google\.com(/[^)\s]+)\)", chunk):
            u = url.split("?")[0]
            if u.endswith(".md"):
                u = u[:-3]
            u = u.lstrip("/")
            if u and u not in urls:
                urls.append(u)
        if name.startswith("API reference"):
            title = name.split("—", 1)[1].strip() if "—" in name else name
            api_groups.append((title, urls))
        else:
            docs_groups.append((name, urls))
    return docs_groups, api_groups


def load_nav_spec():
    """The sidebar spec mirroring the official site's tree.
    nav-tree.json (hand-maintained from the official sidebar) wins;
    otherwise fall back to flat llms.txt groups."""
    spec_path = BASE / "nav-tree.json"
    if spec_path.exists():
        import json
        return json.loads(spec_path.read_text(encoding="utf-8"))
    docs_groups, api_groups = llms_groups()
    def flat(groups):
        return [{"title": t, "items": [{"page": u} for u in urls]}
                for t, urls in groups]
    return {"docs": flat(docs_groups), "api": flat(api_groups)}


def spec_parent_pages(spec):
    """URL paths of pages that have children; they are staged as
    <path>/index.md so Material's navigation.indexes turns the
    section label into a link to the page itself."""
    parents = set()

    def walk(items):
        for it in items:
            if it.get("children"):
                if it.get("page"):
                    parents.add(it["page"])
                walk(it["children"])

    for side in spec:
        for g in spec.get(side, []):
            walk(g["items"])
    return parents


def page_title(url_path):
    """zh H1 of a corpus page, for nav section labels."""
    for root in (BASE / "source" / "zh-tw", BASE / "clean" / "en"):
        f = root / (url_path + ".md")
        if f.exists():
            for ln in f.read_text(encoding="utf-8").splitlines():
                if ln.startswith("# "):
                    return ln[2:].strip()
    return url_path.split("/")[-1].replace("-", " ").title()


def write_nav(spec):
    staged = {p.relative_to(DOCS).as_posix() for p in DOCS.rglob("*.md")}
    parents = spec_parent_pages(spec)
    used = set()
    lines = [NAV_MARKER, "nav:"]

    def staged_path(url):
        if url in parents:
            return url + "/index.md"
        return url + ".md"

    def take(url):
        p = staged_path(url)
        if p in staged and url not in used:
            used.add(url)
            return p
        return None

    def emit_items(items, indent, out):
        pad = " " * indent
        for it in items:
            children = it.get("children") or []
            if it.get("page") and not children:
                url = it["page"]
                p = staged_path(url)
                # "also" items are cross-links: the official tree links
                # a few pages from two places; emit without claiming
                if p in staged and (url not in used or it.get("also")):
                    if not it.get("also"):
                        used.add(url)
                    out.append(f"{pad}- {p}")
            elif children:
                title = it.get("title") or page_title(it["page"])
                child_lines = []
                if it.get("page"):
                    p = take(it["page"])
                    if p:
                        child_lines.append(f"{pad}    - {p}")
                emit_items(children, indent + 4, child_lines)
                if child_lines:
                    out.append(f"{pad}- {title}:")
                    out.extend(child_lines)
            elif it.get("page"):
                p = take(it["page"])
                if p:
                    out.append(f"{pad}- {p}")

    def emit_side(landing_url, groups):
        p = take(landing_url)
        if p:
            lines.append(f"  - {p}")
        for g in groups:
            glines = []
            if g.get("title") is None:
                emit_items(g["items"], 2, glines)
                lines.extend(glines)
                continue
            emit_items(g["items"], 6, glines)
            if glines:
                lines.append(f"  - {g['title']}:")
                lines.extend(glines)

    emit_side("docs", spec.get("docs", []))
    emit_side("api-reference", spec.get("api", []))
    emit_side("learn", spec.get("learn", []))
    emit_side("case-studies", spec.get("case", []))

    # leftovers (pages the spec does not know): directory groups, then
    # loose files, so the nav always covers every staged file
    by_url = {}
    for p in staged:
        if p.endswith("/index.md") and p[: -len("/index.md")] in parents:
            by_url[p[: -len("/index.md")]] = p
        else:
            by_url[p[: -len(".md")]] = p
    leftover = sorted(u for u in by_url if u not in used)
    dir_groups, loose = {}, []
    for u in leftover:
        parts = u.split("/")
        if len(parts) > 2:
            dir_groups.setdefault("/".join(parts[:-1]), []).append(u)
        else:
            loose.append(u)
    for d, urls in dir_groups.items():
        title = d.split("/")[-1].replace("-", " ").title()
        lines.append(f"  - {title}:")
        for u in urls:
            lines.append(f"      - {by_url[u]}")
            used.add(u)
    for u in loose:
        lines.append(f"  - {by_url[u]}")
        used.add(u)

    yml_path = BASE / "repo" / "mkdocs.yml"
    yml = yml_path.read_text(encoding="utf-8")
    if NAV_MARKER in yml:
        yml = yml[: yml.index(NAV_MARKER)].rstrip() + "\n"
    else:
        old = "# === generated nav (build_site.py, from llms.txt) ==="
        if old in yml:
            yml = yml[: yml.index(old)].rstrip() + "\n"
    yml_path.write_text(yml.rstrip() + "\n\n" + "\n".join(lines) + "\n",
                        encoding="utf-8")
    print(f"nav written: {len(used)}/{len(by_url)} pages ordered")


def main():
    if DOCS.exists():
        shutil.rmtree(DOCS)
    DOCS.mkdir(parents=True)
    count = [0]
    spec = load_nav_spec()
    parents = spec_parent_pages(spec)
    copy_tree(BASE / "source" / "zh-tw", count, parents)
    copy_tree(BASE / "clean" / "en" / "docs" / "terms-archive",
              count, parents, site_prefix="docs/terms-archive")
    write_nav(spec)
    (DOCS / "index.html").write_text(REDIRECT_HTML, encoding="utf-8")
    assets = DOCS / "assets"
    assets.mkdir(parents=True, exist_ok=True)
    shutil.copy(BASE / "site-assets" / "aistudio-v14.css", assets / "aistudio-v14.css")
    shutil.copy(BASE / "site-assets" / "aistudio-v13.js", assets / "aistudio-v13.js")
    shutil.copy(BASE / "site-assets" / "og-image.png", assets / "og-image.png")
    (DOCS / "CNAME").write_text("aistudio.gh.miniasp.com\n", encoding="utf-8")
    print(f"staged {count[0]} pages + redirect homepage + theme css into {DOCS}")


if __name__ == "__main__":
    main()
