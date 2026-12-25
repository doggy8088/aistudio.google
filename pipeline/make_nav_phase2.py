"""Extend nav-tree.json with the Phase 2 sides (learn, case-studies).

Item order follows the official section index pages (card order in the
extracted source/en/<section>.md); anything missing falls back to the
phase2-manifest order. Landings are emitted by build_site.emit_side, so
items contain only child pages.
"""
import json
import re
from pathlib import Path

BASE = Path(__file__).parent


def index_order(section: str, slugs: list[str]) -> list[str]:
    f = BASE / "source/en" / f"{section}.md"
    ordered = []
    if f.exists():
        text = f.read_text(encoding="utf-8")
        for m in re.finditer(rf"aistudio\.google\.com/{section}/([a-z0-9\-]+)", text):
            s = m.group(1)
            if s in slugs and s not in ordered:
                ordered.append(s)
    for s in slugs:
        if s not in ordered:
            ordered.append(s)
    return ordered


def main():
    p2 = json.loads((BASE / "phase2-manifest.json").read_text(encoding="utf-8"))
    # 2026-12-17: learn moved to the official .md source (PIPELINE §8.2),
    # so its slugs come from manifest.json; phase2-manifest only carries
    # case-studies now. Reading learn from p2 would wipe the learn nav.
    manifest = json.loads((BASE / "manifest.json").read_text(encoding="utf-8"))
    learn_entries = [{"url": e["url"], "section": "learn"}
                     for e in manifest
                     if e.get("section") == "learn" and e.get("status") == "ok"]
    spec = json.loads((BASE / "nav-tree.json").read_text(encoding="utf-8"))
    for section, key in (("learn", "learn"), ("case-studies", "case")):
        slugs = []
        for e in (learn_entries if section == "learn" else p2):
            u = e["url"].rstrip("/")
            if e.get("section") == section and u != f"https://aistudio.google.com/{section}":
                slug = u.rsplit("/", 1)[-1]
                # "index" is the section-landing alias (same content as
                # <section>.md); MkDocs maps both to /<section>/, so it
                # is not a nav child (2026-11-23: learn/index).
                if slug == "index":
                    continue
                slugs.append(slug)
        order = index_order(section, slugs)
        spec[key] = [{"title": None,
                      "items": [{"page": f"{section}/{s}"} for s in order]}]
        print(f"{section}: {len(order)} items")
    (BASE / "nav-tree.json").write_text(
        json.dumps(spec, indent=1, ensure_ascii=False), encoding="utf-8")
    print("nav-tree.json updated")


if __name__ == "__main__":
    main()
