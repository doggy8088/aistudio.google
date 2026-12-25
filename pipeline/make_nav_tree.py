#!/usr/bin/env python3
"""Build nav-tree.json: the sidebar tree mirroring aistudio.google.com.

Sources reconciled:
- llms.txt groups/order and "Parent — Child" title prefixes (Google's
  own machine-readable index; complete for parent/child relations).
- The official sidebar as rendered (extracted 2026-11-18): group set,
  top-level order, category nodes (Lyria 3.5, Robotics, Image, ...),
  and cross-links (a few pages are linked from two places; those get
  "also": true and are emitted as duplicates, which MkDocs allows).
Pages the official nav links but that are not in the .md corpus
(Status, Cookbook, SDK reference externals) are not included.
"""
import json
import re
from pathlib import Path

BASE = Path(__file__).parent

# ---- parse llms.txt into groups of (title, url) --------------------
text = (BASE / "llms.txt").read_text(encoding="utf-8")
G = {}
for chunk in re.split(r"^## ", text, flags=re.M)[1:]:
    name = chunk.splitlines()[0].strip()
    seen, out = set(), []
    for t, u in re.findall(
            r"\[([^\]]+)\]\(https://aistudio\.google\.com(/[^)\s]+)\)", chunk):
        u = u.split("?")[0]
        if u.endswith(".md"):
            u = u[:-3]
        u = u.lstrip("/")
        if u and u not in seen:
            seen.add(u)
            out.append((t, u))
    G[name] = out


def urls(group, prefix=None, contains=None):
    out = []
    for _t, u in G[group]:
        if prefix and not u.startswith(prefix):
            continue
        if contains and contains not in u:
            continue
        out.append(u)
    return out


def prefixed(group, parent):
    """children of `parent` per the 'Parent — Child' llms titles,
    in llms order, excluding the parent's own overview entry."""
    out = []
    for t, u in G[group]:
        if t.startswith(parent + " — "):
            out.append(u)
    return out


def P(page, children=None, also=False):
    d = {"page": page}
    if children:
        d["children"] = [P(c) if isinstance(c, str) else c for c in children]
    if also:
        d["also"] = True
    return d


def C(title, children):
    return {"title": title,
            "children": [P(c) if isinstance(c, str) else c for c in children]}


MG = "Models"
model_pages = [u for u in urls(MG, prefix="docs/models/")]
whats_new = prefixed(MG, "Latest Gemini models")[1:]  # drop overview (= parent)
tts = prefixed(MG, "Text-to-speech")
robotics = prefixed("Models", "Robotics")[1:]

docs_groups = [
    {"title": "Get started", "items": [
        P("docs/get-started"), P("docs/api-key"), P("docs/pricing"),
        P("docs/coding-agents"), P("docs/cli")]},
    {"title": "Models", "items": [
        P("docs/latest-model", whats_new),
        P("docs/models", model_pages),
        P("docs/image-generation"),
        P("docs/veo"),
        P("docs/omni"),
        C("Lyria 3.5", prefixed(MG, "Lyria 3.5")),
        P("docs/imagen"),
        C("文字轉語音", tts),
        P("docs/transcribe"),
        P("docs/live-api", also=True),
        P("docs/live-api/live-translate", also=True),
        P("docs/embeddings"),
        P("docs/decisions-api"),
        P("docs/robotics-overview", robotics)]},
    {"title": "Core capabilities", "items": [
        P("docs/text-generation"),
        C("圖片", [P("docs/image-generation", also=True),
                    P("docs/image-understanding")]),
        P("docs/video", ["docs/video-understanding"]),
        P("docs/document-processing"),
        C("語音與音訊", [P("docs/speech-generation", also=True),
                          P("docs/audio"),
                          P("docs/transcribe", also=True)]),
        P("docs/thinking", ["docs/thought-signatures"]),
        P("docs/structured-output"),
        P("docs/function-calling"),
        P("docs/long-context"),
        P("docs/long-decode")]},
    {"title": "Agents", "items": [P(u) for u in urls("Agents")]},
    {"title": "Tools", "items": [P(u) for u in urls("Tools")]},
    {"title": "Live API", "items": [
        P("docs/live-api"),
        C("開始使用", prefixed("Live API", "Get started")),
        P("docs/live-api/capabilities"),
        P("docs/live-api/thinking"),
        P("docs/live-api/live-transcribe"),
        P("docs/live-api/live-translate"),
        P("docs/live-api/tools"),
        P("docs/live-api/session-management"),
        P("docs/live-api/ephemeral-tokens"),
        P("docs/live-api/best-practices")]},
    {"title": "Optimization", "items": [P(u) for u in urls("Optimization")]},
    {"title": "Guides", "items": [
        P("docs/interactions-overview"),
        P("docs/streaming"),
        P("docs/background-execution"),
        C("檔案輸入", prefixed("Guides", "File input")),
        P("docs/openai"),
        P("docs/media-resolution"),
        P("docs/tokens"),
        P("docs/prompting-strategies"),
        C("記錄與資料集", prefixed("Guides", "Logs and datasets")),
        C("安全", prefixed("Guides", "Safety")),
        C("框架", prefixed("Guides", "Frameworks"))]},
    {"title": "Resources", "items": [
        P("docs/changelog"),
        P("docs/deprecations"),
        P("docs/libraries"),
        C("遷移", prefixed("Resources", "Migration")),
        P("docs/rate-limits"),
        P("docs/billing"),
        P("docs/verification"),
        P("docs/troubleshooting"),
        P("docs/api-errors"),
        P("docs/partner-integration"),
        C("Google AI Studio", prefixed("Resources", "Google AI Studio")),
        C("Google Cloud Platform", prefixed("Resources", "Google Cloud Platform")),
        P("docs/gemini-for-research"),
        P("docs/model-tuning")]},
    {"title": "Policies", "items": [
        P("docs/terms"),
        P("docs/terms-archive/index", [
            "docs/terms-archive/terms_12_18_25",
            "docs/terms-archive/terms_11_20_25",
            "docs/terms-archive/terms_10_17_25",
            "docs/terms-archive/terms_10_07_25",
            "docs/terms-archive/terms_09_25_25",
            "docs/terms-archive/terms_05_20_25",
            "docs/terms-archive/terms_04_03_25",
            "docs/terms-archive/terms_02_05_25",
            "docs/terms-archive/terms_12_20_24",
            "docs/terms-archive/terms_05_14_24",
            "docs/terms-archive/terms_05_02_24",
            "docs/terms-archive/terms_03_20_24",
            "docs/terms-archive/terms_02_15_24",
            "docs/terms-archive/terms_12_13_23",
            "docs/terms-archive/terms_09_20_23",
            "docs/terms-archive/terms_08_28_23",
            "docs/terms-archive/terms_05_10_23"]),
        P("docs/terms-preview"),
        P("docs/available-regions"),
        P("docs/usage-policies"),
        P("docs/feedback-policies"),
        P("docs/documentation-policy"),
        P("docs/zdr")]},
]


def api_parent(group, parent):
    kids = prefixed(group, parent)
    d = P(kids[0], kids[1:])  # first entry is the "— Overview" page
    d["title"] = parent  # official sidebar label (resource name)
    return d


api_groups = [
    {"title": None, "items": [P("api-reference/api-versions")]},
    {"title": "Core APIs", "items": [
        api_parent("API reference — Core APIs", "Interactions API"),
        api_parent("API reference — Core APIs", "GenerateContent")]},
    {"title": "Real-time APIs", "items": [
        api_parent("API reference — Real-time APIs", "Live API"),
        api_parent("API reference — Real-time APIs", "Live Music API")]},
    {"title": "Agent APIs", "items": [
        api_parent("API reference — Agent APIs", n) for n in
        ("Agents", "Environments", "Triggers", "Webhooks", "Credentials")]},
    {"title": "Platform APIs", "items": [
        *[api_parent("API reference — Platform APIs", n) for n in
          ("Files API", "File Search stores", "File Search documents",
           "Caching", "Embeddings", "Batch API", "Tokens", "Voices",
           "Model API", "Gemini Decisions API")],
        P("api-reference/all-methods")]},
]

spec = {"docs": docs_groups, "api": api_groups}

# ---- validation against the corpus --------------------------------
corpus = {str(p.relative_to(BASE / "source" / "en"))[:-3]
          for p in (BASE / "source" / "en").rglob("*.md")}
placed, also_pages = [], []

def walk(items):
    for it in items:
        if it.get("page"):
            (also_pages if it.get("also") else placed).append(it["page"])
        walk(it.get("children") or [])

for side in ("docs", "api"):
    for g in spec[side]:
        walk(g["items"])
placed += ["docs", "api-reference"]  # landings, emitted by write_nav

from collections import Counter
dup = [u for u, n in Counter(placed).items() if n > 1]
missing = sorted(set(placed) - corpus)
unplaced = sorted(corpus - set(placed))
print(f"placed {len(placed)} (corpus {len(corpus)}), also-dups {also_pages}")
print("duplicate primaries:", dup)
print("in spec but not in corpus:", missing)
print("in corpus but unplaced:", unplaced)
assert not dup and not missing and not unplaced, "spec/corpus mismatch"

(BASE / "nav-tree.json").write_text(
    json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
print("nav-tree.json written")
