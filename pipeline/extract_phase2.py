"""Phase 2 extraction: render learn + case-studies pages with headless
Chromium (via the local relay) and convert the article DOM to Markdown.
Output: source/en/<section>/<slug>.md + phase2-manifest.json (sha256 of the
extracted Markdown = change-detection baseline for the daily sync).
"""
import hashlib
import json
import re
import sys
import time
from pathlib import Path

import relay
from playwright.sync_api import sync_playwright

BASE = Path(__file__).parent

WALKER_JS = r"""
() => {
  const SKIP_TAGS = new Set(['SCRIPT', 'STYLE', 'SVG', 'NOSCRIPT', 'IFRAME', 'VIDEO', 'CANVAS', 'BUTTON', 'INPUT', 'TEXTAREA', 'SELECT', 'FORM']);
  const SKIP_CLS = ['sidebar', 'cta-banner', 'section-cta', 'cookie', 'footer', 'site-header', 'breadcrumb'];
  const skip = el => {
    if (SKIP_TAGS.has(el.tagName)) return true;
    const cls = (typeof el.className === 'string' ? el.className : '').toLowerCase();
    if (SKIP_CLS.some(s => cls.includes(s))) return true;
    const st = getComputedStyle(el);
    if (st.display === 'none' || st.visibility === 'hidden') return true;
    return false;
  };
  const esc = s => s.replace(/\s+/g, ' ').trim();
  function inline(node) {
    let out = '';
    for (const n of node.childNodes) {
      if (n.nodeType === 3) { out += n.textContent.replace(/\s+/g, ' '); continue; }
      if (n.nodeType !== 1) continue;
      const t = n.tagName;
      if (SKIP_TAGS.has(t) || t === 'BR') { if (t === 'BR') out += ' '; continue; }
      const inner = inline(n);
      if (t === 'STRONG' || t === 'B') out += inner.trim() ? '**' + inner.trim() + '**' : '';
      else if (t === 'EM' || t === 'I') out += inner.trim() ? '*' + inner.trim() + '*' : '';
      else if (t === 'CODE') out += inner.trim() ? '`' + inner.trim() + '`' : '';
      else if (t === 'A') {
        const href = n.href || '';
        const txt = inner.trim();
        out += txt ? (href && !href.startsWith('javascript:') ? '[' + txt + '](' + href + ')' : txt) : '';
      }
      else if (t === 'IMG') { const src = n.currentSrc || n.src || ''; if (src) out += '![' + (n.alt || '') + '](' + src + ')'; }
      else out += inner;
    }
    return out;
  }
  function table(el) {
    const rows = [...el.querySelectorAll('tr')].map(tr =>
      [...tr.querySelectorAll('th,td')].map(c => esc(inline(c)).replace(/\|/g, '\\|')));
    if (!rows.length) return '';
    const w = Math.max(...rows.map(r => r.length));
    rows.forEach(r => { while (r.length < w) r.push(''); });
    const head = rows[0];
    const lines = ['| ' + head.join(' | ') + ' |', '| ' + head.map(() => '---').join(' | ') + ' |'];
    for (const r of rows.slice(1)) lines.push('| ' + r.join(' | ') + ' |');
    return lines.join('\n');
  }
  function blocks(el, depth) {
    const out = [];
    for (const n of el.children) {
      if (skip(n)) continue;
      const t = n.tagName;
      if (/^H[1-6]$/.test(t)) { const txt = esc(inline(n)); if (txt) out.push('#'.repeat(+t[1]) + ' ' + txt); }
      else if (t === 'P') { const txt = esc(inline(n)); if (txt) out.push(txt); }
      else if (t === 'UL' || t === 'OL') {
        const items = [];
        [...n.children].forEach((li, i) => {
          if (li.tagName !== 'LI') return;
          const txt = esc(inline(li));
          if (txt) items.push((t === 'OL' ? (i + 1) + '. ' : '- ') + txt);
        });
        if (items.length) out.push(items.join('\n'));
      }
      else if (t === 'BLOCKQUOTE') { const txt = esc(inline(n)); if (txt) out.push('> ' + txt.replace(/\n/g, '\n> ')); }
      else if (t === 'PRE') { const txt = n.innerText.replace(/\n+$/, ''); if (txt.trim()) out.push('```\n' + txt + '\n```'); }
      else if (t === 'TABLE') { const md = table(n); if (md) out.push(md); }
      else if (t === 'IMG') { const src = n.currentSrc || n.src || ''; if (src) out.push('![' + (n.alt || '') + '](' + src + ')'); }
      else if (t === 'HR') out.push('---');
      else if (t === 'DETAILS') {
        const sum = n.querySelector('summary');
        if (sum) { const txt = esc(inline(sum)); if (txt) out.push('**' + txt + '**'); }
        out.push(...blocks(n, depth + 1));
      }
      // Author byline (MS-MARKETING-AUTHOR-BYLINE) is an inline-only
      // container (divs + name links, no <p>); the generic recursion
      // drops it entirely, and plain inline() concatenates the label
      // and names with no separator (2026-11-25: upstream switched
      // the byline to names-only, avatars removed, and the walker
      // stopped capturing the names too).
      // Names may be links (a.byline-name) or plain text
      // (div.byline-name); some pages also carry a metadata bar
      // (publish/update date, reading time) inside the byline element,
      // emitted as separate blocks like the standalone meta lines.
      else if (t === 'MS-MARKETING-AUTHOR-BYLINE') {
        const label = n.querySelector('.authors-label');
        const names = [...n.querySelectorAll('.byline-name')].map(el => {
          const nm = esc(el.innerText || '');
          if (!nm) return '';
          return (el.tagName === 'A' && el.href) ? '[' + nm + '](' + el.href + ')' : nm;
        }).filter(Boolean);
        if (names.length) out.push((label ? esc(label.innerText) + ' ' : '') + names.join(', '));
        n.querySelectorAll('.meta-item').forEach(mi => {
          const txt = esc(inline(mi));
          if (txt) out.push(txt);
        });
        if (!names.length && !n.querySelector('.meta-item')) { const txt = esc(inline(n)); if (txt) out.push(txt); }
      }
      else out.push(...blocks(n, depth + 1));
    }
    return out;
  }
  // Tables nested inside a <p> (the CMS wraps some tables in
  // <p class="section-body"><span><table>...) are flattened to plain
  // text by the P branch (inline()), losing the table entirely
  // (2026-11-20: learn/multimodal-rag-file-search's embedding-model
  // table came out as one concatenated line). Hoist them out of the
  // paragraph so blocks() sees them as tables.
  document.querySelectorAll('p table').forEach(t => {
    const p = t.closest('p');
    if (p && p.parentElement) p.parentElement.insertBefore(t, p.nextSibling);
  });
  // content root
  let root = document.querySelector('main.main-col')
    || document.querySelector('.detail-container')
    || document.querySelector('.main-content-col')
    || document.querySelector('main')
    || document.body;
  const parts = blocks(root, 0);
  return { title: document.title, h1: (document.querySelector('h1') || {}).innerText || '', md: parts.join('\n\n') };
}
"""


def slug_path(url: str) -> Path:
    p = url.replace("https://aistudio.google.com/", "").strip("/")
    return BASE / "source/en" / (p + ".md")


# Only content hosts are ever requested. The pages also load ad,
# analytics and CSP-reporting endpoints (doubleclick.net,
# csp.withgoogle.com, ...); each such host makes the egress proxy ask
# for approval and stalls the extraction waiting for it. The article
# content does not depend on any of them, so abort everything outside
# the allowlist. (2026-11-20: first run stalled on doubleclick.net,
# second run on csp.withgoogle.com.)
ALLOWED_HOSTS = ("aistudio.google.com", "fonts.googleapis.com",
                 "fonts.gstatic.com", "storage.googleapis.com",
                 "googleusercontent.com", "gstatic.com",
                 # docs-platform content API (learn moved there
                 # 2026-12-15; case-studies may follow)
                 "clients6.google.com")


def _block_tracking(route):
    from urllib.parse import urlparse
    host = urlparse(route.request.url).hostname or ""
    if any(host == h or host.endswith("." + h) for h in ALLOWED_HOSTS):
        route.continue_()
    else:
        route.abort()


def main():
    manifest = json.loads((BASE / "manifest.json").read_text(encoding="utf-8"))
    targets = [e for e in manifest if e["status"] == "needs_render_extract"]
    # manual entries recorded in phase2-manifest that are no longer in
    # the sitemap manifest at all are re-extracted too; entries that
    # moved to the official .md source (learn, 2026-12-15) are in the
    # manifest with status=ok and must NOT be re-extracted
    p2_path = BASE / "phase2-manifest.json"
    prev_entries = {}
    if p2_path.exists():
        seen = {e["url"] for e in manifest}
        for e in json.loads(p2_path.read_text(encoding="utf-8")):
            prev_entries[e["url"]] = e
            if e["url"] not in seen:
                targets.append({"url": e["url"], "section": e["section"]})
    force_all = "--all" in sys.argv
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    only = args[0] if args else None
    if only:
        targets = [e for e in targets if only in e["url"]]
    print(f"targets: {len(targets)}")
    relay.start_relay()
    results = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch(proxy={"server": f"http://127.0.0.1:{relay.PORT}"})
        for e in targets:
            url = e["url"]
            out = slug_path(url)
            if not force_all and out.exists() and out.stat().st_size > 200:
                md = out.read_text(encoding="utf-8").rstrip("\n")
                results.append({"url": url, "section": e["section"],
                                "path": str(out.relative_to(BASE)),
                                "sha256": hashlib.sha256(md.encode()).hexdigest(),
                                "chars": len(md), "cached": True})
                print(f"SKIP {url} (already extracted)")
                continue
            page = browser.new_page(viewport={"width": 1400, "height": 1000},
                                    ignore_https_errors=True)
            page.route("**/*", _block_tracking)
            try:
                page.goto(url, wait_until="domcontentloaded", timeout=60000)
                page.wait_for_timeout(4500)
                page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                page.wait_for_timeout(1200)
                page.evaluate("window.scrollTo(0, 0)")
                page.wait_for_timeout(400)
                data = page.evaluate(WALKER_JS)
                md = data["md"].strip()
                h1 = (data["h1"] or "").strip()
                if h1:
                    first = md.split("\n", 1)[0]
                    if re.match(r"^#{1,6}\s", first) and first.lstrip("# ").strip() == h1:
                        md = "# " + h1 + md[len(first):]
                    elif not md.startswith("# "):
                        md = "# " + h1 + "\n\n" + md
                if len(md) < 100 or md.startswith("## Page Not Found"):
                    # extraction failure (e.g. content API blocked,
                    # 2026-12-15 learn): never overwrite a good file or
                    # baseline with the stub
                    print(f"STUB {url}  {len(md)} chars (kept previous)")
                    if url in prev_entries:
                        results.append(prev_entries[url])
                    else:
                        results.append({"url": url, "section": e["section"],
                                        "error": "stub extraction"})
                    continue
                out.parent.mkdir(parents=True, exist_ok=True)
                out.write_text(md + "\n", encoding="utf-8")
                sha = hashlib.sha256(md.encode()).hexdigest()
                results.append({"url": url, "section": e["section"],
                                "path": str(out.relative_to(BASE)),
                                "sha256": sha, "chars": len(md)})
                print(f"OK  {url}  {len(md)} chars")
            except Exception as ex:
                print(f"ERR {url}: {str(ex).splitlines()[0]}")
                results.append({"url": url, "section": e["section"], "error": str(ex)[:200]})
            finally:
                page.close()
        browser.close()
    (BASE / "phase2-manifest.json").write_text(
        json.dumps(results, indent=1, ensure_ascii=False), encoding="utf-8")
    ok = [r for r in results if "sha256" in r]
    print(f"done: {len(ok)}/{len(results)} extracted")


if __name__ == "__main__":
    main()
