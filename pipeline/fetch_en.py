#!/usr/bin/env python3
"""Fetch English source for aistudio.google.com docs mirror.

Scope: sitemap URLs under /docs/, /learn/, /case-studies/, /api-reference/.
For /docs/, /api-reference/ and /learn/ pages, download the official
Markdown version (URL + '.md'; learn gained .md on 2026-12-15 when it
moved to the docs platform). Case-studies has no .md; those pages are
recorded in the manifest as needs_render_extract and handled separately.

Writes:
  source/en/<path>.md        raw English markdown (docs/api only)
  manifest.json              per-URL: section, md_url, sha256, bytes, words, status
  sitemap-urls.txt           sorted in-scope URL list (daily-sync baseline)
"""
import concurrent.futures
import hashlib
import json
import os
import re
import urllib.request

BASE = os.path.dirname(os.path.abspath(__file__))
SITEMAP_URL = "https://aistudio.google.com/sitemap/latest.xml"
ORIGIN = "https://aistudio.google.com"
SECTIONS = ("docs", "learn", "case-studies", "api-reference")
MD_SECTIONS = ("docs", "api-reference", "learn")


def get(url, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read(), r.headers.get_content_type()


def section_of(url):
    path = url[len(ORIGIN):].strip("/")
    return path.split("/")[0] if path else ""


def main():
    raw, _ = get(SITEMAP_URL)
    urls = sorted(set(re.findall(r"<loc>([^<]+)</loc>", raw.decode("utf-8"))))
    scoped = [u for u in urls if section_of(u) in SECTIONS]
    print(f"sitemap total={len(urls)} in-scope={len(scoped)}", flush=True)

    os.makedirs(os.path.join(BASE, "source", "en"), exist_ok=True)
    with open(os.path.join(BASE, "sitemap-urls.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(scoped) + "\n")

    # llms.txt carries the official sidebar order; build_site.py turns
    # it into mkdocs.yml's nav. Keep the last good copy on failure.
    try:
        llms_raw, _ = get("https://aistudio.google.com/llms.txt")
        with open(os.path.join(BASE, "llms.txt"), "wb") as f:
            f.write(llms_raw)
        print("llms.txt refreshed", flush=True)
    except Exception as e:
        print(f"llms.txt fetch failed (keeping previous): {e}", flush=True)

    def fetch_one(url):
        sec = section_of(url)
        rel = url[len(ORIGIN):].strip("/")  # e.g. docs/get-started
        entry = {"url": url, "section": sec, "path": rel}
        if sec not in MD_SECTIONS:
            entry.update(status="needs_render_extract")
            return entry
        md_url = url + ".md"
        try:
            data, ctype = get(md_url)
            text = data.decode("utf-8")
            out = os.path.join(BASE, "source", "en", rel + ".md")
            os.makedirs(os.path.dirname(out), exist_ok=True)
            with open(out, "w", encoding="utf-8") as f:
                f.write(text)
            entry.update(
                status="ok",
                md_url=md_url,
                sha256=hashlib.sha256(data).hexdigest(),
                bytes=len(data),
                words=len(re.findall(r"[A-Za-z0-9']+", text)),
            )
        except Exception as e:  # noqa: BLE001
            entry.update(status="error", error=str(e))
        return entry

    manifest = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as ex:
        for i, entry in enumerate(ex.map(fetch_one, scoped), 1):
            manifest.append(entry)
            if i % 50 == 0:
                print(f"  {i}/{len(scoped)}", flush=True)

    manifest.sort(key=lambda e: e["url"])
    with open(os.path.join(BASE, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=1)

    ok = [m for m in manifest if m["status"] == "ok"]
    err = [m for m in manifest if m["status"] == "error"]
    render = [m for m in manifest if m["status"] == "needs_render_extract"]
    total_words = sum(m.get("words", 0) for m in ok)
    total_bytes = sum(m.get("bytes", 0) for m in ok)
    print(f"md ok={len(ok)} words={total_words} bytes={total_bytes}")
    print(f"render-extract needed={len(render)} errors={len(err)}")
    for e in err:
        print("ERROR", e["url"], e.get("error"))


if __name__ == "__main__":
    main()
