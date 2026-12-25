#!/usr/bin/env python3
"""Clean aistudio.google.com English Markdown for translation + MkDocs build.

Transforms source/en/**.md -> clean/en/**.md (same relative paths):
- strips the leading "> ## AI Agent Context" blockquote block
- converts {% %} shortcodes to standard Markdown (MkDocs Material /
  pymdownx): callout -> admonition, tabs/tab -> content tabs,
  button -> link, card -> section, details/summary -> HTML passthrough,
  heading {% id %} -> {#id}; {% table %} blocks become real Markdown
  pipe tables (see convert_table); layout/section/mark/sup wrappers are
  stripped keeping inner text; icon dropped; hr -> ---; badge -> `type`;
  video -> link. Unknown tags: tag stripped, inner kept, name logged.
- strips the .md suffix from link destinations
- NEVER touches fenced code blocks or inline code spans: both are
  extracted to placeholders before any transform and restored after.
  Code blocks nested in admonitions/tabs are re-indented (MkDocs
  nesting requirement); integrity is verified after dedent-normalising
  each block, and inline spans are verified byte-identical in sequence.

Usage: python3 clean.py [--src source/en] [--dst clean/en]
Writes clean-report.json next to this script and prints a summary.
"""
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

CALLOUT_MAP = {"note": "note", "info": "info", "warning": "warning", "tip": "tip"}
PAIRED = {
    "callout", "tabs", "tab", "button", "card", "card-grid",
    "two-column-layout", "left-column", "right-column", "section",
    "mark", "details", "summary", "sup", "table",
    # learn section (official .md since 2026-12-15)
    "sidebar", "related-card", "steps", "step", "bento-grid",
    "audio-showcase", "prompt-card",
}
STANDALONE = {"icon", "hr", "badge", "video", "align", "id", "class",
              "cta-banner", "applet", "audio", "prompt-blank",
              "stats-card", "model-chip"}
KNOWN = PAIRED | STANDALONE

TAG_RE = re.compile(r"\{%\s*(/?)\s*([a-zA-Z][\w-]*)?(.*?)\s*(/?)\s*%\}", re.S)
ATTR_RE = re.compile(r"""([\w-]+)\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s%]+))""")
FENCE_RE = re.compile(r"^(\s*)(`{3,}|~{3,})(.*)$")


def parse_attrs(raw):
    attrs = {}
    for m in ATTR_RE.finditer(raw or ""):
        attrs[m.group(1)] = next(g for g in m.groups()[1:] if g is not None)
    # upstream sometimes writes title=Unquoted Words (with spaces/parens)
    # without quotes; ATTR_RE's unquoted branch stops at the first space,
    # so re-capture the value up to the next attr= or the end of the tag.
    m = re.search(r"""\btitle\s*=\s*([^"'][^%]*?)(?=\s+[\w-]+\s*=|\s*$)""", raw or "")
    if m and ("title" not in attrs or attrs["title"] == m.group(1).split()[0]):
        attrs["title"] = m.group(1).strip()
    return attrs


def strip_agent_context(text):
    lines = text.split("\n")
    i = 0
    while i < len(lines) and lines[i].startswith(">"):
        i += 1
    if i and "AI Agent Context" in "\n".join(lines[:i]):
        del lines[:i]
        while lines and not lines[0].strip():
            del lines[0]
        return "\n".join(lines), True
    return text, False


BULLET_FENCE_RE = re.compile(r"^(\s*)\*\s+(`{3,}|~{3,})(.*)$")


def _find_close(lines, i, fence):
    j = i + 1
    while j < len(lines):
        cm = FENCE_RE.match(lines[j])
        if cm and cm.group(2)[0] == fence[0] and len(cm.group(2)) >= len(fence) \
                and not cm.group(3).strip():
            return j
        j += 1
    return None


def extract_fences(text):
    """Replace each fenced code block with a placeholder line.

    Returns (text_with_placeholders, blocks) where blocks is a list of
    (raw_block_text, fence_indent). The placeholder line keeps the
    original fence indent so later re-indentation can be measured.

    A fence may also open right after a "* " table-cell marker (the
    only place this occurs is docs/files.md): without recognising it,
    the block's closing ``` line would be misread as a new fence and
    swallow the rest of the table. Such blocks are normalised to start
    at the fence marker, and their placeholder line keeps the "* "
    prefix so table parsing still sees the cell start; convert_table
    then moves the placeholder out of the cell. A bullet-prefixed
    fence with no closing fence is left as plain text.
    """
    lines = text.split("\n")
    out, blocks = [], []
    i = 0
    while i < len(lines):
        m = FENCE_RE.match(lines[i])
        if m:
            fence, indent = m.group(2), m.group(1)
            j = _find_close(lines, i, fence)
            if j is None:  # unterminated fence: treat rest as block
                j = len(lines) - 1
            blocks.append(("\n".join(lines[i:j + 1]), indent))
            out.append(f"{indent}\x00CB{len(blocks) - 1}\x00")
            i = j + 1
            continue
        bm = BULLET_FENCE_RE.match(lines[i])
        if bm:
            fence, indent = bm.group(2), bm.group(1)
            j = _find_close(lines, i, fence)
            if j is not None:
                raw = bm.group(2) + bm.group(3) + "\n" + "\n".join(lines[i + 1:j + 1])
                blocks.append((raw, indent))
                out.append(f"{indent}* \x00CB{len(blocks) - 1}\x00")
                i = j + 1
                continue
        out.append(lines[i])
        i += 1
    return "\n".join(out), blocks


def extract_inline(text):
    spans = []

    def repl(m):
        spans.append(m.group(0))
        return f"\x00IC{len(spans) - 1}\x00"

    # A code span never crosses a blank line; without this guard a stray
    # backtick pairs with a distant one and swallows whole sections.
    text = re.sub(r"(`+)((?:(?!\n[ \t]*\n).)+?)\1", repl, text, flags=re.S)
    return text, spans


class Node:
    __slots__ = ("kind", "text", "name", "attrs", "children")

    def __init__(self, kind, text="", name="", attrs=None, children=None):
        self.kind, self.text, self.name = kind, text, name
        self.attrs = attrs or {}
        self.children = children or []


def parse_tree(text, stats, unhandled):
    root = Node("root")
    stack = [root]
    pos = 0
    for m in TAG_RE.finditer(text):
        if m.start() > pos:
            stack[-1].children.append(Node("text", text=text[pos:m.start()]))
        closing, name, raw_attrs, selfclose = m.group(1), m.group(2) or "", m.group(3), m.group(4)
        pos = m.end()
        if not name:
            continue
        if closing:
            for k in range(len(stack) - 1, 0, -1):
                if stack[k].name == name:
                    del stack[k:]
                    break
            continue
        is_self = bool(selfclose) or name in STANDALONE
        node = Node("tag", name=name, attrs=parse_attrs(raw_attrs))
        stack[-1].children.append(node)
        stats[name] += 1
        if name not in KNOWN:
            unhandled.add(name)
        if not is_self and name in PAIRED:
            stack.append(node)
    if pos < len(text):
        stack[-1].children.append(Node("text", text=text[pos:]))
    return root


def render_children(node, stats, unhandled, tstats=None):
    return "".join(render(n, stats, unhandled, tstats) for n in node.children)


def indent_block(body):
    body = body.strip("\n")
    if not body.strip():
        return ""
    lines = [("    " + ln) if ln.strip() else "" for ln in body.split("\n")]
    return "\n".join(lines)


# Fenced-code placeholders look like <NUL>CB<n><NUL> at this stage.
FENCE_TOK_RE = re.compile(chr(0) + r"CB\d+" + chr(0))


def _join_cell(lines):
    parts = [ln.strip() for ln in lines]
    text = " ".join(p for p in parts if p)
    return re.sub(r" {2,}", " ", text).strip()


def convert_table(inner, tstats):
    """Convert a rendered {% table %} body to a Markdown pipe table.

    Source format: rows are separated by a line containing only "---";
    a cell starts at a line whose stripped form begins with "* " and
    continues until the next cell start, a row separator, or the end of
    the block. The first cell group is the header row. Multi-line cell
    content is joined with single spaces. Inner shortcodes have already
    been rendered away by render() before this runs (align/mark/icon/
    section/sup stripped keeping their text, icon dropped), so the
    mark+icon+code pattern used for HTTP methods collapses to just the
    code span. Literal "|" in cell text is escaped as "\\|" (inline
    code spans are still placeholders here, so their content is never
    touched). Short rows are padded to the header width; rows with
    extra cells keep them and are logged as anomalies. A fenced code
    block (still a placeholder) cannot live inside a pipe-table cell,
    so placeholders found in cells are moved to just after the table
    and logged as anomalies. The emitted pipe lines are ordinary
    content lines, so the existing admonition/tab nesting logic
    indents them like any other content.
    """
    rows, row, cell, preamble = [], [], None, []

    def end_cell():
        nonlocal cell
        if cell is not None:
            row.append(cell)
            cell = None

    def end_row():
        nonlocal preamble
        end_cell()
        if row:
            rows.append(list(row))
            row.clear()
        elif preamble:
            rows.append([preamble])
        preamble = []

    for line in inner.split("\n"):
        s = line.strip()
        if s == "---":
            end_row()
        elif s.startswith("* ") or s.startswith("*\t") or s == "*":
            end_cell()
            cell = ["" if s == "*" else s[2:]]
        elif cell is not None:
            cell.append(line)
        elif s:
            preamble.append(line)
    end_row()

    moved_fences = []
    grid = []
    for r in rows:
        out_row = []
        for cell_lines in r:
            text = _join_cell(cell_lines)
            moved_fences.extend(FENCE_TOK_RE.findall(text))
            text = FENCE_TOK_RE.sub(" ", text)
            text = re.sub(r" {2,}", " ", text).strip()
            text = re.sub(r"(?<!\\)\|", r"\\|", text)
            # artefact: stray asterisk runs at cell edges (from "* "
            # cell markers colliding with bold spans) render literally;
            # drop an edge run when the rest of the cell stays balanced
            m = re.search(r"\*{2,}$", text)
            if m and text[: m.start()].count("**") % 2 == 0:
                text = text[: m.start()].rstrip()
            if text.startswith("**") and text.count("**") % 2 == 1:
                text = re.sub(r"^\*{2,}\s*", "", text)
            out_row.append(text)
        grid.append(out_row)
    # Drop data rows that ended up completely empty (separator artefacts).
    grid = grid[:1] + [r for r in grid[1:] if any(c for c in r)] if grid else grid

    if not grid or not any(grid[0]):
        tstats["anomalies"].append(
            {"kind": "empty_table", "detail": inner.strip()[:120]})
        body = inner.strip()
        return ("\n\n" + body + "\n\n") if body else ""

    header, width = grid[0], len(grid[0])
    tstats["converted"] += 1
    tstats["rows"] += len(grid)
    tstats["data_rows"] += len(grid) - 1
    out_lines = ["| " + " | ".join(header) + " |",
                 "| " + " | ".join(["---"] * width) + " |"]
    for idx, r in enumerate(grid[1:], start=1):
        if len(r) < width:
            r = r + [""] * (width - len(r))
        elif len(r) > width:
            tstats["anomalies"].append(
                {"kind": "extra_cells", "header_width": width,
                 "row_cells": len(r), "row_index": idx,
                 "detail": " | ".join(r)[:160]})
        out_lines.append("| " + " | ".join(r) + " |")
    out = "\n\n" + "\n".join(out_lines) + "\n\n"
    if moved_fences:
        for tok in moved_fences:
            tstats["anomalies"].append(
                {"kind": "fence_moved_out_of_cell", "detail": tok})
        out += "\n\n".join(moved_fences) + "\n\n"
    return out


def render(node, stats, unhandled, tstats=None):
    if node.kind == "text":
        return node.text
    name = node.name
    # tabs/details render their children themselves below; computing
    # `inner` for them as well would render (and table-convert) every
    # child twice, so they are handled before the generic inner render.
    if name == "tabs":
        parts = [render(c, stats, unhandled, tstats) for c in node.children
                 if c.kind == "tag" and c.name == "tab"]
        return "\n\n" + "\n\n".join(p.strip("\n") for p in parts) + "\n\n"
    if name == "details":
        summary, rest = "", []
        for c in node.children:
            if c.kind == "tag" and c.name == "summary" and not summary:
                summary = re.sub(r"\s+", " ", render_children(c, stats, unhandled, tstats)).strip()
            else:
                rest.append(render(c, stats, unhandled, tstats))
        body = "".join(rest).strip("\n")
        # pymdownx.details syntax: raw <details> HTML would leave the
        # body's Markdown unparsed, so emit ??? note blocks instead.
        title = summary.replace('"', "'") or "詳細資料"
        if body:
            return f'\n\n??? note "{title}"\n\n{indent_block(body)}\n\n'
        return f'\n\n??? note "{title}"\n\n'
    inner = render_children(node, stats, unhandled, tstats)
    if name == "callout":
        kind = CALLOUT_MAP.get(node.attrs.get("type", "note"), "note")
        body = indent_block(inner)
        return f'\n\n!!! {kind} " "\n\n{body}\n\n' if body else f'\n\n!!! {kind} " "\n\n'
    if name == "tab":
        label = node.attrs.get("label") or node.attrs.get("title") or node.attrs.get("filename") or "Code"
        label = label.replace('"', "'")
        body = indent_block(inner)
        return f'=== "{label}"\n\n{body}' if body else f'=== "{label}"'
    if name == "button":
        href = node.attrs.get("href", "")
        text = inner.strip() or node.attrs.get("tooltip") or node.attrs.get("title") or href
        return f"[{text}]({href})" if href else text
    if name in ("card", "card-grid"):
        if name == "card-grid":
            return "\n\n" + inner.strip("\n") + "\n\n"
        title = node.attrs.get("title", "")
        href = node.attrs.get("href", "")
        head = f"**[{title}]({href})**" if title and href else (f"**{title}**" if title else "")
        bits = [b for b in (head, node.attrs.get("subtitle", ""),
                            node.attrs.get("description", ""), inner.strip()) if b]
        return "\n\n" + "\n\n".join(bits) + "\n\n"
    if name in ("sidebar", "steps", "bento-grid", "audio-showcase"):
        title = node.attrs.get("title", "")
        bits = [b for b in ((f"**{title}**" if title else ""), inner.strip()) if b]
        return "\n\n" + "\n\n".join(bits) + "\n\n"
    if name in ("related-card", "step", "prompt-card"):
        title = node.attrs.get("title", "")
        bits = [b for b in ((f"**{title}**" if title else ""),
                            node.attrs.get("description", ""),
                            inner.strip()) if b]
        return "\n\n" + "\n\n".join(bits) + "\n\n"
    if name == "cta-banner":
        title = node.attrs.get("title", "")
        href = node.attrs.get("href", "")
        button = node.attrs.get("buttontext", "")
        bits = [b for b in ((f"**{title}**" if title else ""),
                            node.attrs.get("description", ""),
                            (f"[{button}]({href})" if button and href else ""))
                if b]
        return "\n\n" + "\n\n".join(bits) + "\n\n"
    if name == "applet":
        title = node.attrs.get("title", "")
        href = node.attrs.get("href", "")
        head = f"**[{title}]({href})**" if title and href else (f"**{title}**" if title else "")
        image = node.attrs.get("image", "")
        img = f"![{node.attrs.get('imagealt', '')}]({image})" if image else ""
        bits = [b for b in (head, node.attrs.get("description", ""), img) if b]
        return "\n\n" + "\n\n".join(bits) + "\n\n"
    if name == "audio":
        src = node.attrs.get("src", "")
        title = node.attrs.get("title", "") or "Audio"
        return f"\n\n[{title}]({src})\n\n" if src else ""
    if name == "prompt-blank":
        placeholder = node.attrs.get("placeholder", "")
        return f"_{placeholder}_" if placeholder else ""
    if name == "stats-card":
        value = node.attrs.get("value", "")
        label = node.attrs.get("label", "")
        bits = [b for b in ((f"**{value}**" if value else ""), label) if b]
        return "\n\n" + "\n\n".join(bits) + "\n\n"
    if name == "model-chip":
        # plain text (no backticks) so the inline-span inventory is unchanged
        return node.attrs.get("id", "")
    if name == "summary":
        return inner
    if name == "icon":
        return ""
    if name == "hr":
        return "\n\n---\n\n"
    if name == "badge":
        # plain text (no backticks) so the inline-span inventory is unchanged
        return node.attrs.get("type", "")
    if name == "video":
        if node.attrs.get("id"):
            return f"[Watch video](https://www.youtube.com/watch?v={node.attrs['id']})"
        if node.attrs.get("src"):
            return f"[Video]({node.attrs['src']})"
        return ""
    if name == "table":
        if tstats is None:
            tstats = {"converted": 0, "rows": 0, "data_rows": 0, "anomalies": []}
        return convert_table(inner, tstats)
    # two-column-layout, left/right-column, section, mark, sup,
    # align, id, class and any unknown tag: strip tag, keep inner text.
    return inner


def heading_suffix_pass(text):
    """On heading lines, {% id="x" %} / {% class=.. id="y" %} -> {#x}."""
    out = []
    for line in text.split("\n"):
        if line.lstrip().startswith("#"):
            def sub(m):
                raw = m.group(3) or ""
                if m.group(2) == "id":  # {% id="x" %}: value has no key name
                    vm = re.match(r'\s*=\s*"([^"]+)"', raw)
                    return f" {{#{vm.group(1)}}}" if vm else ""
                attrs = parse_attrs(raw)
                return f" {{#{attrs['id']}}}" if attrs.get("id") else ""
            line = TAG_RE.sub(
                lambda m: sub(m) if m.group(2) in ("id", "class") and not m.group(1) else m.group(0),
                line)
        out.append(line)
    return "\n".join(out)


def rewrite_links(text):
    def fix(url):
        return re.sub(r"\.md(?=#|$)", "", url)

    text = re.sub(r"\]\((<?)([^)\s]+)(>?)\)",
                  lambda m: f"]({m.group(1)}{fix(m.group(2))}{m.group(3)})", text)
    text = re.sub(r"""href="([^"]+)\"""", lambda m: f'href="{fix(m.group(1))}"', text)
    text = re.sub(r"https://aistudio\.google\.com/[^\s)\"']+?\.md(?=#|\s|$)",
                  lambda m: m.group(0)[:-3] if not m.group(0).endswith(".md#") else m.group(0),
                  text)
    return text


def dedent_block(raw, indent):
    lines = raw.split("\n")
    return "\n".join(ln[len(indent):] if indent and ln.startswith(indent) else ln
                     for ln in lines)


def restore_fences(text, blocks):
    def repl(m):
        line_start = text.rfind("\n", 0, m.start()) + 1
        prefix = text[line_start:m.start()]
        raw, _indent = blocks[int(m.group(1))]
        base = dedent_block(raw, _indent)
        body = "\n".join((prefix + ln) if ln.strip() else ln
                         for ln in base.split("\n")[1:])
        return base.split("\n")[0] + ("\n" + body if body else "")

    return re.sub(r"\x00CB(\d+)\x00", repl, text)


def restore_inline(text, spans):
    return re.sub(r"\x00IC(\d+)\x00", lambda m: spans[int(m.group(1))], text)


def extract_fences_list(text):
    _, blocks = extract_fences(text)
    return [dedent_block(raw, ind) for raw, ind in blocks]


def extract_inline_list(text):
    no_fences, _ = extract_fences(text)
    _, spans = extract_inline(no_fences)
    return spans


def _pipe_cells(line):
    """Split a pipe-table line into cells, honouring escaped \\| and
    treating pipes inside code spans as literal text, not separators."""
    s = line.strip()
    cells, cur, i, in_code = [], [], 0, False
    while i < len(s):
        ch = s[i]
        if ch == "\\" and i + 1 < len(s):
            cur.append(s[i:i + 2])
            i += 2
            continue
        if ch == "`":
            j = i
            while j < len(s) and s[j] == "`":
                j += 1
            in_code = not in_code
            cur.append(s[i:j])
            i = j
            continue
        if ch == "|" and not in_code:
            cells.append("".join(cur))
            cur = []
            i += 1
            continue
        cur.append(ch)
        i += 1
    cells.append("".join(cur))
    if cells and not cells[0].strip():
        cells = cells[1:]
    if cells and not cells[-1].strip():
        cells = cells[:-1]
    return cells


def verify_pipe_tables(text):
    """Check every pipe table in cleaned text: the separator row sets
    the width and no row may have fewer cells than the header. Rows
    with MORE cells are the logged extra-cell anomalies, not failures.
    Fenced code blocks are excluded (their content may look tabular).
    """
    no_fences, _ = extract_fences(text)
    lines = no_fences.split("\n")
    failures = []
    i = 0
    while i < len(lines):
        if not lines[i].strip().startswith("|"):
            i += 1
            continue
        j = i
        group = []
        while j < len(lines) and lines[j].strip().startswith("|"):
            group.append(lines[j])
            j += 1
        if len(group) >= 2:
            sep = _pipe_cells(group[1])
            if sep and all(re.fullmatch(r":?-{3,}:?", c.strip()) for c in sep):
                width = len(sep)
                for k, gl in enumerate(group):
                    n = len(_pipe_cells(gl))
                    if n < width:
                        failures.append(
                            f"line {i + k + 1}: {n} cells < header width {width}")
        i = j
    return failures


def count_pipe_tables(text):
    """Count pipe tables present in cleaned text (fences excluded):
    returns (tables, rows_incl_header, data_rows). This counts both
    tables converted from {% table %} and native Markdown tables the
    source already contained, so it exceeds the converted count."""
    no_fences, _ = extract_fences(text)
    lines = no_fences.split("\n")
    tables = rows = 0
    i = 0
    while i < len(lines):
        if not lines[i].strip().startswith("|"):
            i += 1
            continue
        j = i
        group = []
        while j < len(lines) and lines[j].strip().startswith("|"):
            group.append(lines[j])
            j += 1
        if len(group) >= 2:
            sep = _pipe_cells(group[1])
            if sep and all(re.fullmatch(r":?-{3,}:?", c.strip()) for c in sep):
                tables += 1
                rows += len(group)
        i = j
    return tables, rows, rows - tables


def join_wrapped_table_rows(text):
    """Join pipe-table rows the upstream source wrapped across lines.

    Some upstream pages wrap a long table cell onto the next physical
    line, so a row starts with ``|`` but does not end with ``|``.
    Python-Markdown renders such a row as a broken 1-cell row, so join
    the continuation lines (single space) until the row closes with
    ``|``. Only applies inside a confirmed pipe table (header row
    followed by a ``---`` separator); fenced code blocks are excluded
    and ordinary ``|``-containing prose is untouched.
    """
    no_fences, blocks = extract_fences(text)
    lines = no_fences.split("\n")
    out = []
    i = 0
    while i < len(lines):
        line = lines[i]
        s = line.strip()
        if s.startswith("|") and i + 1 < len(lines):
            sep = _pipe_cells(lines[i + 1])
            if sep and all(re.fullmatch(r":?-{3,}:?", c.strip()) for c in sep):
                # confirmed table: copy header + separator, then rows
                out.append(line)
                out.append(lines[i + 1])
                i += 2
                while i < len(lines):
                    row = lines[i]
                    rs = row.strip()
                    if not rs:
                        break
                    if not rs.startswith("|"):
                        break
                    while not row.rstrip().endswith("|") and i + 1 < len(lines):
                        nxt = lines[i + 1]
                        if not nxt.strip():
                            break
                        row = row.rstrip() + " " + nxt.strip()
                        i += 1
                    out.append(row)
                    i += 1
                continue
        out.append(line)
        i += 1
    return restore_fences("\n".join(out), blocks)


# --- 2026-12-16 upstream .md format migration ---------------------------
# Overnight the official .md switched from {% %} shortcodes to flattened
# plain Markdown: callouts became blockquotes ("> **Note:**" alone, or
# "> **Warning:** body..." / "> Note: body..."), tables became HTML
# <table> blocks, heading anchors gained classes ("{#id .hide-from-toc}",
# "{.h0}"), and tabs/cards flattened to label lines / one-line cards.
# The zh-TW corpus keeps the canonical admonition/tab/pipe-table forms,
# so clean normalises the new format back where QA and diff detection
# depend on it: blockquote callouts -> !!! admonitions, HTML tables ->
# pipe tables, heading classes stripped. Flattened tabs/cards are left
# as-is (fences/spans/links are unaffected; zh keeps real tabs).

_CALLOUT_KIND = {"note": "note", "info": "info", "warning": "warning",
                 "tip": "tip"}


def convert_blockquote_callouts(text):
    lines = text.split("\n")
    out, i = [], 0
    while i < len(lines):
        if not lines[i].startswith(">"):
            out.append(lines[i]); i += 1; continue
        j = i
        while j < len(lines) and lines[j].startswith(">"):
            j += 1
        block = [re.sub(r"^> ?", "", ln) for ln in lines[i:j]]
        first = block[0].strip() if block else ""
        kind, body = None, block
        m = re.fullmatch(r"\*\*([A-Za-z]+):\*\*", first)
        if m:  # "> **Note:**" alone: title line, body follows
            kind = _CALLOUT_KIND.get(m.group(1).lower(), "note")
            body = block[1:]
            while body and not body[0].strip():
                body = body[1:]
        else:
            m = re.match(r"\*\*([A-Za-z][^*]*):\*\* ", first)
            if m:  # "> **Warning:** body": label stays in body
                kind = _CALLOUT_KIND.get(m.group(1).strip().lower(), "note")
            else:
                m = re.match(r"(Note|Preview|Tip): ", first)
                if m:
                    kind = "note"
        if kind is None:
            out.extend(lines[i:j]); i = j; continue
        out.append("")
        out.append(f'!!! {kind} " "')
        out.append("")
        for ln in body:
            out.append(("    " + ln) if ln.strip() else "")
        out.append("")
        i = j
    return "\n".join(out)


def convert_html_tables(text, tstats):
    def cell_text(raw):
        raw = re.sub(r"<br\s*/?>", " ", raw)
        raw = re.sub(r"</?[a-zA-Z][^>]*>", " ", raw)
        text_ = " ".join(raw.split())
        return re.sub(r"(?<!\\)\|", r"\\|", text_)

    def repl(m):
        rows = []
        for rm in re.finditer(r"<tr[^>]*>(.*?)</tr>", m.group(0), re.S):
            cells = [cell_text(cm.group(1)) for cm in
                     re.finditer(r"<t[hd][^>]*>(.*?)</t[hd]>", rm.group(1), re.S)]
            if cells:
                rows.append(cells)
        if not rows:
            return m.group(0)
        moved = []
        for r in rows:
            for k, c in enumerate(r):
                moved.extend(FENCE_TOK_RE.findall(c))
                r[k] = re.sub(r" {2,}", " ", FENCE_TOK_RE.sub(" ", c)).strip()
        header, width = rows[0], len(rows[0])
        tstats["converted"] += 1
        tstats["rows"] += len(rows)
        tstats["data_rows"] += len(rows) - 1
        out = ["| " + " | ".join(header) + " |",
               "| " + " | ".join(["---"] * width) + " |"]
        for r in rows[1:]:
            if len(r) < width:
                r = r + [""] * (width - len(r))
            out.append("| " + " | ".join(r) + " |")
        result = "\n\n" + "\n".join(out) + "\n\n"
        if moved:
            for tok in moved:
                tstats["anomalies"].append(
                    {"kind": "fence_moved_out_of_cell", "detail": tok})
            result += "\n\n".join(moved) + "\n\n"
        return result

    return re.sub(r"<table[^>]*>.*?</table>", repl, text, flags=re.S)


def normalize_heading_attrs(text):
    out = []
    for line in text.split("\n"):
        if line.lstrip().startswith("#"):
            line = re.sub(r"\{#([^}\s]+)(?:\s+\.[^}]+)?\}", r"{#\1}", line)
            line = re.sub(r"\s*\{\.[^}]+\}", "", line)
        else:
            # e.g. "**Possible Types:** {.api-ref-label}"
            line = re.sub(r"\s*\{\.[\w-]+\}\s*$", "", line)
        out.append(line)
    return "\n".join(out)


def collapse_double_fence(text):
    # 2026-12-16 flattened tabs: inner code fence + tab-wrapper fence
    # collapse to two consecutive plain ``` lines; the second would
    # open a bogus block swallowing the next heading. Drop duplicates.
    return re.sub(r"(?m)^(```[ \t]*\n)```[ \t]*\n", r"\1", text)


def split_list_fence(text):
    # 2026-12-16: numbered item that is only a fence opener
    # ("4. ```prompt"); without splitting, the closing fence is
    # misread as an opener and swallows the rest of the page.
    return re.sub(r"(?m)^(\d+\.)[ \t]+(`{3,}|~{3,})(\w*)[ \t]*$",
                  r"\1\n\n   \2\3", text)


def clean_text(text):
    stats, unhandled = Counter(), set()
    tstats = {"converted": 0, "rows": 0, "data_rows": 0, "anomalies": []}
    text, had_ctx = strip_agent_context(text)
    text = convert_blockquote_callouts(text)
    text = split_list_fence(collapse_double_fence(text))
    text, blocks = extract_fences(text)
    text, spans = extract_inline(text)
    text = heading_suffix_pass(text)
    tree = parse_tree(text, stats, unhandled)
    text = render_children(tree, stats, unhandled, tstats)
    text = convert_html_tables(text, tstats)
    text = normalize_heading_attrs(text)
    text = re.sub(r" {2,}\{#", " {#", text)  # normalise heading-anchor spacing
    text = rewrite_links(text)
    text = restore_inline(text, spans)
    text = restore_fences(text, blocks)
    text = join_wrapped_table_rows(text)
    text = re.sub(r"\n{4,}", "\n\n\n", text)
    if not text.endswith("\n"):
        text += "\n"
    return text, stats, unhandled, had_ctx, tstats


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", default="source/en")
    ap.add_argument("--dst", default="clean/en")
    args = ap.parse_args()
    base = Path(__file__).parent
    src, dst = base / args.src, base / args.dst
    report = {"files": [], "shortcode_counts": Counter(), "unhandled_tags": Counter(),
              "files_with_leftover_shortcode": [], "code_integrity_failures": [],
              "inline_integrity_failures": [], "agent_context_stripped": 0,
              "tables": {"converted": 0, "rows": 0, "data_rows": 0,
                         "files_with_tables": 0, "anomalies": []},
              "table_verification_failures": []}
    for path in sorted(src.rglob("*.md")):
        rel = path.relative_to(src)
        original = path.read_text(encoding="utf-8")
        cleaned, stats, unhandled, had_ctx, tstats = clean_text(original)
        report["shortcode_counts"].update(stats)
        report["unhandled_tags"].update({t: stats[t] for t in unhandled})
        report["agent_context_stripped"] += int(had_ctx)
        if stats.get("table"):
            report["tables"]["files_with_tables"] += 1
        report["tables"]["converted"] += tstats["converted"]
        report["tables"]["rows"] += tstats["rows"]
        report["tables"]["data_rows"] += tstats["data_rows"]
        for a in tstats["anomalies"]:
            report["tables"]["anomalies"].append({"file": str(rel), **a})
        tcount, trows, _ = count_pipe_tables(cleaned)
        report["tables"]["pipe_tables_in_output"] = \
            report["tables"].get("pipe_tables_in_output", 0) + tcount
        report["tables"]["pipe_rows_in_output"] = \
            report["tables"].get("pipe_rows_in_output", 0) + trows
        for f in verify_pipe_tables(cleaned):
            report["table_verification_failures"].append(f"{rel}: {f}")
        out_path = dst / rel
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(cleaned, encoding="utf-8")
        # verify: no {% outside code blocks
        no_fences, _ = extract_fences(cleaned)
        if "{%" in no_fences:
            report["files_with_leftover_shortcode"].append(str(rel))
        # 2026-12-16: fences inside blockquote callouts are invisible to
        # extract_fences in the raw source; verify against the
        # callout-normalised original so they are compared like-for-like.
        original_norm = split_list_fence(collapse_double_fence(convert_blockquote_callouts(
            strip_agent_context(original)[0])))
        if extract_fences_list(original_norm) != extract_fences_list(cleaned):
            report["code_integrity_failures"].append(str(rel))
        # Inline spans are compared with line breaks normalised to a
        # space: join_wrapped_table_rows legitimately turns a newline
        # inside a wrapped table cell's code span into a space, which
        # Markdown renders identically.
        norm = lambda spans: [s.replace("\n", " ") for s in spans]
        if norm(extract_inline_list(original_norm)) != norm(extract_inline_list(cleaned)):
            report["inline_integrity_failures"].append(str(rel))
        report["files"].append({"path": str(rel), "before_bytes": len(original.encode()),
                                "after_bytes": len(cleaned.encode())})
    report["shortcode_counts"] = dict(report["shortcode_counts"].most_common())
    report["unhandled_tags"] = dict(report["unhandled_tags"].most_common())
    report["total_files"] = len(report["files"])
    (base / "clean-report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"files: {report['total_files']}")
    print(f"shortcodes: {report['shortcode_counts']}")
    print(f"unhandled: {report['unhandled_tags']}")
    print(f"agent-context stripped: {report['agent_context_stripped']}")
    print(f"leftover-shortcode files: {report['files_with_leftover_shortcode']}")
    print(f"code integrity failures: {report['code_integrity_failures']}")
    print(f"inline integrity failures: {report['inline_integrity_failures']}")
    print(f"tables converted: {report['tables']['converted']} "
          f"(rows incl header: {report['tables']['rows']}, "
          f"data rows: {report['tables']['data_rows']}, "
          f"files: {report['tables']['files_with_tables']})")
    print(f"table anomalies: {len(report['tables']['anomalies'])}")
    print(f"table verification failures: {report['table_verification_failures']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
