#!/usr/bin/env python3
"""Build EPUB 3 exports for all AvGeek Docs books (docs/books/) and guides (docs/guides/).

Uses Pandoc (with native MathML) when available, and automatically falls back to a
built-in, zero-dependency pure-Python EPUB 3 generator when Pandoc is not installed.
"""

from __future__ import annotations

import argparse
import datetime
import html
import json
import os
import re
import shutil
import subprocess
import tempfile
import textwrap
import uuid
import zipfile
from dataclasses import dataclass
from pathlib import Path
from typing import List, Optional, Tuple


REPO_ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = REPO_ROOT / "docs"
BOOKS_DIR = DOCS_DIR / "books"
GUIDES_DIR = DOCS_DIR / "guides"
CSS_PATH = Path(__file__).resolve().parent / "epub.css"
CATALOG_PATH = DOCS_DIR / "epubs.md"


@dataclass
class ExportItem:
    kind: str          # "book" or "guide"
    slug: str          # e.g., "the_invisible_ocean" or "dc3_storytelling_guide"
    title: str
    subtitle: str
    sources: List[Path]
    output_path: Path
    web_link: str      # relative link from docs/


# ---------------------------------------------------------------------------
# Discovery & Metadata Extraction
# ---------------------------------------------------------------------------

def extract_title_subtitle(md_path: Path, fallback_slug: str) -> Tuple[str, str]:
    text = md_path.read_text(encoding="utf-8")
    title = ""
    subtitle = ""
    for line in text.splitlines():
        s = line.strip()
        if not title and s.startswith("# "):
            title = clean_inline_md(s[2:].strip())
        elif title and not subtitle and (s.startswith("### ") or s.startswith("## ")):
            candidate = clean_inline_md(re.sub(r"^#+\s*", "", s))
            if not candidate.lower().startswith(("prologue", "preface", "table of contents", "section ", "chapter ")):
                subtitle = candidate
            break
        elif title and s.startswith("---"):
            break
    if not title:
        title = fallback_slug.replace("_", " ").title()
    return title, subtitle


def clean_inline_md(s: str) -> str:
    s = re.sub(r"`([^`]+)`", r"\1", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"\1", s)
    s = re.sub(r"\*([^*]+)\*", r"\1", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    return s.strip()


def discover_books(output_dir: Path) -> List[ExportItem]:
    items: List[ExportItem] = []
    if not BOOKS_DIR.is_dir():
        return items
    for book_dir in sorted(p for p in BOOKS_DIR.iterdir() if p.is_dir()):
        md_files = sorted(book_dir.glob("*.md"))
        if not md_files:
            continue
        index_md = book_dir / "index.md"
        ordered: List[Path] = []
        if index_md.exists():
            ordered.append(index_md)
        for p in md_files:
            if p != index_md:
                ordered.append(p)
        title, subtitle = extract_title_subtitle(ordered[0], book_dir.name)
        items.append(
            ExportItem(
                kind="book",
                slug=book_dir.name,
                title=title,
                subtitle=subtitle,
                sources=ordered,
                output_path=output_dir / "books" / f"{book_dir.name}.epub",
                web_link=f"books/{book_dir.name}/index.md",
            )
        )
    return items


def discover_guides(output_dir: Path) -> List[ExportItem]:
    items: List[ExportItem] = []
    if not GUIDES_DIR.is_dir():
        return items
    for md_path in sorted(GUIDES_DIR.glob("*.md")):
        slug = md_path.stem
        title, subtitle = extract_title_subtitle(md_path, slug)
        if not subtitle:
            if slug.endswith("_storytelling_guide"):
                subtitle = "Storytelling Physics, Engineering & History Guide"
            elif slug.endswith("_tutorial"):
                subtitle = "Master Flight Tutorial (Cold & Dark to Shutdown)"
        items.append(
            ExportItem(
                kind="guide",
                slug=slug,
                title=title,
                subtitle=subtitle,
                sources=[md_path],
                output_path=output_dir / "guides" / f"{slug}.epub",
                web_link=f"guides/{md_path.name}",
            )
        )
    return items


# ---------------------------------------------------------------------------
# Markdown Pre-processing for Clean EPUB Output
# ---------------------------------------------------------------------------

WEB_NAV_FOOTER_RE = re.compile(
    r"^\s*\[←[^\]]+\]\([^)]+\)(?:\s*\|\s*\[[^\]]+\]\([^)]+\))*\s*$"
)
EPUB_DOWNLOAD_LINE_RE = re.compile(r"^\s*>\s*\[:material-book-arrow-down:[^\n]*$", re.MULTILINE)
START_CH1_RE = re.compile(r"^Ready to .*?\*\*\[Start Chapter 1[^\n]*$", re.MULTILINE)


def preprocess_markdown(text: str, is_chapter: bool = False) -> str:
    # Remove web-only EPUB download links inside book index pages
    text = EPUB_DOWNLOAD_LINE_RE.sub("", text)
    text = START_CH1_RE.sub("", text)

    lines = text.splitlines()
    cleaned: List[str] = []
    for line in lines:
        if WEB_NAV_FOOTER_RE.match(line):
            # Also drop trailing horizontal rule immediately before footer nav
            while cleaned and cleaned[-1].strip() in ("", "---"):
                cleaned.pop()
            continue
        cleaned.append(line)

    result = "\n".join(cleaned).strip() + "\n"

    # Strip trailing standalone horizontal rule
    result = re.sub(r"\n---\s*$", "\n", result)
    return result


# ---------------------------------------------------------------------------
# SVG Cover Generator
# ---------------------------------------------------------------------------

def generate_cover_svg(title: str, subtitle: str, kind: str) -> str:
    badge = "AVGEEK DOCS · BOOK" if kind == "book" else "AVGEEK DOCS · AIRCRAFT GUIDE"
    title_lines = textwrap.wrap(title, width=22)[:4]
    sub_lines = textwrap.wrap(subtitle, width=38)[:3] if subtitle else []

    title_svg = []
    y = 380
    for line in title_lines:
        title_svg.append(
            f'  <text x="100" y="{y}" font-family="Helvetica, Arial, sans-serif" '
            f'font-size="56" font-weight="700" fill="#f8fafc">{html.escape(line)}</text>'
        )
        y += 72

    sub_svg = []
    y += 30
    for line in sub_lines:
        sub_svg.append(
            f'  <text x="100" y="{y}" font-family="Georgia, serif" font-style="italic" '
            f'font-size="30" fill="#cbd5e1">{html.escape(line)}</text>'
        )
        y += 44

    return f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1400" width="1000" height="1400">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#0f172a"/>
      <stop offset="100%" stop-color="#1e293b"/>
    </linearGradient>
  </defs>
  <rect width="1000" height="1400" fill="url(#bg)"/>
  <rect x="60" y="60" width="880" height="1280" fill="none" stroke="#334155" stroke-width="3"/>
  <rect x="100" y="150" width="120" height="8" fill="#f59e0b"/>
  <text x="100" y="215" font-family="Helvetica, Arial, sans-serif" font-size="24" font-weight="700" letter-spacing="4" fill="#f59e0b">{html.escape(badge)}</text>
{chr(10).join(title_svg)}
{chr(10).join(sub_svg)}
  <g stroke="#334155" stroke-width="2" fill="none" opacity="0.7">
    <circle cx="760" cy="1120" r="130"/>
    <circle cx="760" cy="1120" r="85"/>
    <line x1="600" y1="1120" x2="920" y2="1120"/>
    <line x1="760" y1="960" x2="760" y2="1280"/>
  </g>
  <line x1="100" y1="1190" x2="540" y2="1190" stroke="#475569" stroke-width="2"/>
  <text x="100" y="1245" font-family="Helvetica, Arial, sans-serif" font-size="24" fill="#94a3b8">AvGeek Docs · EPUB 3 Edition</text>
  <text x="100" y="1285" font-family="Helvetica, Arial, sans-serif" font-size="20" fill="#64748b">emergencybutter.github.io/avgeek-docs</text>
</svg>
"""


# ---------------------------------------------------------------------------
# Engine 1: Pandoc EPUB 3 Builder (preferred when installed)
# ---------------------------------------------------------------------------

def convert_alerts_for_pandoc(md: str) -> str:
    """Turn GitHub > [!TYPE] alerts into clean titled blockquotes for Pandoc."""
    lines = md.splitlines()
    out: List[str] = []
    i = 0
    while i < len(lines):
        m = re.match(r"^>\s*\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\s*$", lines[i])
        if m:
            kind = m.group(1).title()
            out.append(f"> **{kind}:**")
            out.append(">")
            i += 1
            continue
        out.append(lines[i])
        i += 1
    return "\n".join(out) + "\n"


def pandoc_major_version() -> int:
    try:
        out = subprocess.check_output(["pandoc", "--version"], text=True)
        m = re.search(r"pandoc\s+(\d+)\.", out)
        return int(m.group(1)) if m else 3
    except Exception:
        return 3


def build_epub_pandoc(item: ExportItem) -> None:
    item.output_path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)
        cover_svg = tmp / "cover.svg"
        cover_svg.write_text(generate_cover_svg(item.title, item.subtitle, item.kind), encoding="utf-8")

        meta = {
            "title": item.title,
            "author": "AvGeek Docs",
            "lang": "en",
        }
        if item.subtitle:
            meta["subtitle"] = item.subtitle
        meta_file = tmp / "metadata.json"
        meta_file.write_text(json.dumps(meta, ensure_ascii=False), encoding="utf-8")

        input_files: List[str] = []
        for idx, src in enumerate(item.sources):
            raw = src.read_text(encoding="utf-8")
            processed = convert_alerts_for_pandoc(preprocess_markdown(raw, is_chapter=(idx > 0)))
            out_md = tmp / f"part_{idx:02d}.md"
            out_md.write_text(processed, encoding="utf-8")
            input_files.append(str(out_md))

        split_flag = "--split-level=1" if pandoc_major_version() >= 3 else "--epub-chapter-level=1"
        cmd = [
            "pandoc",
            *input_files,
            "--from=markdown+tex_math_dollars+pipe_tables+fenced_code_blocks+footnotes+strikeout+task_lists+raw_html",
            "--to=epub3",
            "--mathml",
            "--toc",
            "--toc-depth=2",
            split_flag,
            f"--css={CSS_PATH}",
            f"--epub-cover-image={cover_svg}",
            f"--metadata-file={meta_file}",
            "-o",
            str(item.output_path),
        ]
        subprocess.run(cmd, check=True)


# ---------------------------------------------------------------------------
# Engine 2: Built-in Zero-Dependency Pure-Python EPUB 3 Builder
# ---------------------------------------------------------------------------

LATEX_SYMBOLS = {
    r"\alpha": "α", r"\beta": "β", r"\gamma": "γ", r"\Gamma": "Γ",
    r"\delta": "δ", r"\Delta": "Δ", r"\epsilon": "ε", r"\eta": "η",
    r"\theta": "θ", r"\Theta": "Θ", r"\lambda": "λ", r"\Lambda": "Λ",
    r"\mu": "μ", r"\pi": "π", r"\rho": "ρ", r"\sigma": "σ",
    r"\tau": "τ", r"\phi": "φ", r"\omega": "ω", r"\Omega": "Ω",
    r"\infty": "∞", r"\approx": "≈", r"\equiv": "≡", r"\neq": "≠",
    r"\le": "≤", r"\leq": "≤", r"\ge": "≥", r"\geq": "≥",
    r"\times": "×", r"\cdot": "·", r"\pm": "±", r"\implies": "⇒",
    r"\rightarrow": "→", r"\leftarrow": "←", r"\propto": "∝",
    r"\circ": "°", r"\partial": "∂", r"\sum": "∑", r"\int": "∫",
    r"\sqrt": "√",
}


def prettify_tex(expr: str) -> str:
    """Convert common LaTeX expressions into clean Unicode HTML for e-readers without MathML."""
    s = expr.strip()
    # Simplify \text{...}, \mathrm{...}, \mathbf{...}, \underbrace{a}_{b}
    s = re.sub(r"\\underbrace\{([^{}]+)\}_\{([^{}]+)\}", r"\1 (\2)", s)
    s = re.sub(r"\\(?:text|mathrm|mathbf|mathit)\{([^{}]+)\}", r"\1", s)
    s = re.sub(r"\\vec\{([^{}]+)\}", r"\1", s)
    s = re.sub(r"\\dot\{([^{}]+)\}", r"\1̇", s)
    s = re.sub(r"\\frac\{([^{}]+)\}\{([^{}]+)\}", r"(\1) / (\2)", s)
    s = re.sub(r"\\sqrt\{([^{}]+)\}", r"√(\1)", s)
    s = s.replace(r"\left", "").replace(r"\right", "")
    s = s.replace(r"\quad", "  ").replace(r"\;", " ").replace(r"\,", " ")
    for k, v in sorted(LATEX_SYMBOLS.items(), key=lambda kv: -len(kv[0])):
        s = re.sub(re.escape(k) + r"(?![a-zA-Z])", v, s)
    s = html.escape(s)
    # Render simple superscripts and subscripts cleanly in XHTML
    s = re.sub(r"\^\{([^{}]+)\}", r"<sup>\1</sup>", s)
    s = re.sub(r"\^([A-Za-z0-9°])", r"<sup>\1</sup>", s)
    s = re.sub(r"_\{([^{}]+)\}", r"<sub>\1</sub>", s)
    s = re.sub(r"_([A-Za-z0-9∞])", r"<sub>\1</sub>", s)
    return s


def render_inline(text: str) -> str:
    # Protect inline code first
    tokens: List[str] = []

    def stash(replacement: str) -> str:
        idx = len(tokens)
        tokens.append(replacement)
        return f"\x00TOK{idx}\x00"

    # Inline code
    text = re.sub(
        r"`([^`]+)`",
        lambda m: stash(f"<code>{html.escape(m.group(1))}</code>"),
        text,
    )
    # Escaped currency dollar \$
    text = text.replace(r"\$", stash("$"))
    # Display math inside line (rare)
    text = re.sub(
        r"\$\$([^$]+)\$\$",
        lambda m: stash(f'<span class="math-display">{prettify_tex(m.group(1))}</span>'),
        text,
    )
    # Inline math $...$
    text = re.sub(
        r"(?<!\$)\$(?!\$)([^$\n]+?)(?<!\$)\$(?!\$)",
        lambda m: stash(f'<span class="math-inline">{prettify_tex(m.group(1))}</span>'),
        text,
    )
    # Strip MkDocs icon shortcodes like :material-airplane:
    text = re.sub(r":[a-z0-9_-]+:(?:\{[^}]*\})?", "", text)
    # Links [label](url)
    def repl_link(m: re.Match) -> str:
        label = render_inline(m.group(1))
        url = m.group(2).strip()
        if url.startswith(("http://", "https://", "#")):
            return stash(f'<a href="{html.escape(url, quote=True)}">{label}</a>')
        # Internal .md links within an EPUB become plain styled text (navigation is in TOC)
        return stash(f"<span>{label}</span>")

    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", repl_link, text)

    # Escape remaining HTML, preserving safe <br>
    text = text.replace("<br>", "\x00BR\x00").replace("<br/>", "\x00BR\x00")
    text = html.escape(text)
    text = text.replace("\x00BR\x00", "<br/>")

    # Bold + italic
    text = re.sub(r"\*\*\*([^*]+)\*\*\*", r"<strong><em>\1</em></strong>", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", text)
    text = re.sub(r"~~([^~]+)~~", r"<del>\1</del>", text)

    # Restore stashed HTML tokens
    for idx, val in enumerate(tokens):
        text = text.replace(f"\x00TOK{idx}\x00", val)
    return text


def slugify_id(text: str, used: set) -> str:
    base = re.sub(r"[^a-z0-9]+", "-", clean_inline_md(text).lower()).strip("-") or "section"
    cand = base
    n = 2
    while cand in used:
        cand = f"{base}-{n}"
        n += 1
    used.add(cand)
    return cand


def markdown_to_xhtml_body(md: str) -> Tuple[str, List[Tuple[int, str, str]]]:
    """Convert Markdown into well-formed XHTML body fragment + heading list (level, id, title)."""
    lines = md.splitlines()
    out: List[str] = []
    headings: List[Tuple[int, str, str]] = []
    used_ids: set = set()
    i = 0
    n = len(lines)

    while i < n:
        line = lines[i]
        stripped = line.strip()

        # Blank line
        if not stripped:
            i += 1
            continue

        # Skip raw wrapper divs from MkDocs grid cards
        if stripped.startswith("<div") or stripped == "</div>":
            i += 1
            continue

        # Display math block $$ ... $$
        if stripped.startswith("$$"):
            if stripped.endswith("$$") and len(stripped) > 4:
                expr = stripped[2:-2]
                out.append(f'<div class="math-display">{prettify_tex(expr)}</div>')
                i += 1
                continue
            math_lines = [stripped[2:]]
            i += 1
            while i < n and not lines[i].strip().endswith("$$"):
                math_lines.append(lines[i])
                i += 1
            if i < n:
                math_lines.append(lines[i].strip()[:-2])
                i += 1
            out.append(f'<div class="math-display">{prettify_tex(" ".join(math_lines))}</div>')
            continue

        # Fenced code block ```
        if stripped.startswith("```"):
            fence = stripped[:3]
            code_lines: List[str] = []
            i += 1
            while i < n and not lines[i].strip().startswith(fence):
                code_lines.append(lines[i])
                i += 1
            if i < n:
                i += 1
            out.append(f"<pre><code>{html.escape(chr(10).join(code_lines))}</code></pre>")
            continue

        # Horizontal rule
        if re.match(r"^[-*_]{3,}\s*$", stripped):
            out.append("<hr/>")
            i += 1
            continue

        # Headings
        hm = re.match(r"^(#{1,4})\s+(.+)$", stripped)
        if hm:
            level = len(hm.group(1))
            raw_title = hm.group(2).strip()
            hid = slugify_id(raw_title, used_ids)
            headings.append((level, hid, clean_inline_md(raw_title)))
            out.append(f'<h{level} id="{hid}">{render_inline(raw_title)}</h{level}>')
            i += 1
            continue

        # Blockquote / GitHub Alert callout
        if stripped.startswith(">"):
            bq_lines: List[str] = []
            while i < n and lines[i].strip().startswith(">"):
                bq_lines.append(re.sub(r"^>\s?", "", lines[i].strip()))
                i += 1
            alert_m = re.match(r"^\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\s*$", bq_lines[0]) if bq_lines else None
            if alert_m:
                kind = alert_m.group(1).lower()
                inner_html, _ = markdown_to_xhtml_body("\n".join(bq_lines[1:]))
                out.append(
                    f'<div class="callout callout-{kind}">'
                    f'<p class="callout-title">{html.escape(kind.upper())}</p>'
                    f"{inner_html}</div>"
                )
            else:
                inner_html, _ = markdown_to_xhtml_body("\n".join(bq_lines))
                out.append(f"<blockquote>{inner_html}</blockquote>")
            continue

        # Pipe table
        if "|" in stripped and i + 1 < n and re.match(r"^\|?[\s:|-]+\|[\s:|-]*$", lines[i + 1].strip()):
            def split_row(row_str: str) -> List[str]:
                r = row_str.strip()
                if r.startswith("|"):
                    r = r[1:]
                if r.endswith("|"):
                    r = r[:-1]
                return [c.strip() for c in r.split("|")]

            headers = split_row(lines[i])
            i += 2
            rows: List[List[str]] = []
            while i < n and "|" in lines[i] and lines[i].strip():
                rows.append(split_row(lines[i]))
                i += 1
            tbl = ["<table><thead><tr>"]
            for h in headers:
                tbl.append(f"<th>{render_inline(h)}</th>")
            tbl.append("</tr></thead><tbody>")
            for r in rows:
                tbl.append("<tr>")
                for c_idx in range(len(headers)):
                    val = r[c_idx] if c_idx < len(r) else ""
                    tbl.append(f"<td>{render_inline(val)}</td>")
                tbl.append("</tr>")
            tbl.append("</tbody></table>")
            out.append("".join(tbl))
            continue

        # Unordered or ordered list
        ul_m = re.match(r"^(\s*)[-*+]\s+(.+)$", line)
        ol_m = re.match(r"^(\s*)\d+\.\s+(.+)$", line)
        if ul_m or ol_m:
            tag = "ul" if ul_m else "ol"
            pat = r"^\s*[-*+]\s+(.+)$" if ul_m else r"^\s*\d+\.\s+(.+)$"
            items_html: List[str] = []
            while i < n:
                lm = re.match(pat, lines[i])
                if lm:
                    item_text = lm.group(1)
                    i += 1
                    # Consume continuation indented lines
                    while i < n and lines[i].startswith(("  ", "\t")) and not re.match(pat, lines[i]):
                        cont = lines[i].strip()
                        if cont.startswith(("- ", "* ", "+ ")):
                            item_text += "<br/>• " + cont[2:]
                        elif cont:
                            item_text += " " + cont
                        i += 1
                    items_html.append(f"<li>{render_inline(item_text)}</li>")
                else:
                    break
            out.append(f"<{tag}>" + "".join(items_html) + f"</{tag}>")
            continue

        # Regular paragraph
        para_lines = [stripped]
        i += 1
        while i < n:
            nxt = lines[i].strip()
            if (
                not nxt
                or nxt.startswith(("#", ">", "```", "$$", "<div", "</div>"))
                or re.match(r"^[-*_]{3,}\s*$", nxt)
                or re.match(r"^[-*+]\s+", nxt)
                or re.match(r"^\d+\.\s+", nxt)
                or ("|" in nxt and i + 1 < n and re.match(r"^\|?[\s:|-]+\|[\s:|-]*$", lines[i + 1].strip()))
            ):
                break
            para_lines.append(nxt)
            i += 1
        out.append(f"<p>{render_inline(' '.join(para_lines))}</p>")

    return "\n".join(out), headings


def wrap_xhtml(title: str, body: str) -> str:
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="en" lang="en">
<head>
  <meta charset="UTF-8"/>
  <title>{html.escape(title)}</title>
  <link rel="stylesheet" type="text/css" href="styles.css"/>
</head>
<body>
{body}
</body>
</html>
"""


def build_epub_python(item: ExportItem) -> None:
    item.output_path.parent.mkdir(parents=True, exist_ok=True)
    book_uuid = f"urn:uuid:{uuid.uuid5(uuid.NAMESPACE_URL, f'https://emergencybutter.github.io/avgeek-docs/{item.kind}/{item.slug}')}"
    modified = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    css_text = CSS_PATH.read_text(encoding="utf-8")
    cover_svg = generate_cover_svg(item.title, item.subtitle, item.kind)

    chapters: List[Tuple[str, str, str, List[Tuple[int, str, str]]]] = []
    for idx, src in enumerate(item.sources):
        raw = src.read_text(encoding="utf-8")
        cleaned = preprocess_markdown(raw, is_chapter=(idx > 0))
        body, headings = markdown_to_xhtml_body(cleaned)
        ch_title = headings[0][2] if headings else src.stem.replace("_", " ").title()
        fname = f"chapter_{idx:02d}.xhtml"
        chapters.append((fname, ch_title, wrap_xhtml(ch_title, body), headings))

    cover_xhtml = wrap_xhtml(
        item.title,
        '<div class="cover-page"><img src="cover.svg" alt="Cover"/></div>',
    )

    # Build EPUB 3 nav.xhtml & EPUB 2 toc.ncx
    nav_items: List[str] = []
    ncx_points: List[str] = []
    play_order = 1
    for fname, ch_title, _, headings in chapters:
        if len(chapters) == 1:
            # Single-file guide: list H2 sections in TOC
            h2s = [h for h in headings if h[0] == 2]
            if h2s:
                for _, hid, htitle in h2s:
                    nav_items.append(f'      <li><a href="{fname}#{hid}">{html.escape(htitle)}</a></li>')
                    ncx_points.append(
                        f'    <navPoint id="np-{play_order}" playOrder="{play_order}">'
                        f'<navLabel><text>{html.escape(htitle)}</text></navLabel>'
                        f'<content src="{fname}#{hid}"/></navPoint>'
                    )
                    play_order += 1
            else:
                nav_items.append(f'      <li><a href="{fname}">{html.escape(ch_title)}</a></li>')
                ncx_points.append(
                    f'    <navPoint id="np-{play_order}" playOrder="{play_order}">'
                    f'<navLabel><text>{html.escape(ch_title)}</text></navLabel>'
                    f'<content src="{fname}"/></navPoint>'
                )
                play_order += 1
        else:
            nav_items.append(f'      <li><a href="{fname}">{html.escape(ch_title)}</a></li>')
            ncx_points.append(
                f'    <navPoint id="np-{play_order}" playOrder="{play_order}">'
                f'<navLabel><text>{html.escape(ch_title)}</text></navLabel>'
                f'<content src="{fname}"/></navPoint>'
            )
            play_order += 1

    nav_xhtml = f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="en" lang="en">
<head>
  <meta charset="UTF-8"/>
  <title>Table of Contents</title>
  <link rel="stylesheet" type="text/css" href="styles.css"/>
</head>
<body>
  <nav epub:type="toc" id="toc">
    <h1>Table of Contents</h1>
    <ol>
{chr(10).join(nav_items)}
    </ol>
  </nav>
</body>
</html>
"""

    toc_ncx = f"""<?xml version="1.0" encoding="UTF-8"?>
<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">
  <head>
    <meta name="dtb:uid" content="{book_uuid}"/>
    <meta name="dtb:depth" content="1"/>
    <meta name="dtb:totalPageCount" content="0"/>
    <meta name="dtb:maxPageNumber" content="0"/>
  </head>
  <docTitle><text>{html.escape(item.title)}</text></docTitle>
  <navMap>
{chr(10).join(ncx_points)}
  </navMap>
</ncx>
"""

    manifest_lines = [
        '    <item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>',
        '    <item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/>',
        '    <item id="css" href="styles.css" media-type="text/css"/>',
        '    <item id="cover-img" href="cover.svg" media-type="image/svg+xml" properties="cover-image"/>',
        '    <item id="cover" href="cover.xhtml" media-type="application/xhtml+xml"/>',
    ]
    spine_lines = ['    <itemref idref="cover"/>']
    for idx, (fname, _, _, _) in enumerate(chapters):
        cid = f"ch_{idx:02d}"
        manifest_lines.append(f'    <item id="{cid}" href="{fname}" media-type="application/xhtml+xml"/>')
        spine_lines.append(f'    <itemref idref="{cid}"/>')

    content_opf = f"""<?xml version="1.0" encoding="UTF-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="pub-id" xml:lang="en">
  <metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
    <dc:identifier id="pub-id">{book_uuid}</dc:identifier>
    <dc:title>{html.escape(item.title)}</dc:title>
    <dc:creator>AvGeek Docs</dc:creator>
    <dc:language>en</dc:language>
    <meta property="dcterms:modified">{modified}</meta>
  </metadata>
  <manifest>
{chr(10).join(manifest_lines)}
  </manifest>
  <spine toc="ncx">
{chr(10).join(spine_lines)}
  </spine>
</package>
"""

    container_xml = """<?xml version="1.0" encoding="UTF-8"?>
<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">
  <rootfiles>
    <rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/>
  </rootfiles>
</container>
"""

    with zipfile.ZipFile(item.output_path, "w") as zf:
        # EPUB spec requires uncompressed mimetype as the very first entry
        zf.writestr("mimetype", "application/epub+zip", compress_type=zipfile.ZIP_STORED)
        zf.writestr("META-INF/container.xml", container_xml, compress_type=zipfile.ZIP_DEFLATED)
        zf.writestr("OEBPS/content.opf", content_opf, compress_type=zipfile.ZIP_DEFLATED)
        zf.writestr("OEBPS/nav.xhtml", nav_xhtml, compress_type=zipfile.ZIP_DEFLATED)
        zf.writestr("OEBPS/toc.ncx", toc_ncx, compress_type=zipfile.ZIP_DEFLATED)
        zf.writestr("OEBPS/styles.css", css_text, compress_type=zipfile.ZIP_DEFLATED)
        zf.writestr("OEBPS/cover.svg", cover_svg, compress_type=zipfile.ZIP_DEFLATED)
        zf.writestr("OEBPS/cover.xhtml", cover_xhtml, compress_type=zipfile.ZIP_DEFLATED)
        for fname, _, xhtml, _ in chapters:
            zf.writestr(f"OEBPS/{fname}", xhtml, compress_type=zipfile.ZIP_DEFLATED)


# ---------------------------------------------------------------------------
# Catalog Page Generator (docs/epubs.md)
# ---------------------------------------------------------------------------

def human_size(path: Path) -> str:
    if not path.exists():
        return "—"
    b = path.stat().st_size
    if b < 1024:
        return f"{b} B"
    if b < 1024 * 1024:
        return f"{b / 1024:.0f} KB"
    return f"{b / (1024 * 1024):.1f} MB"


def write_catalog(books: List[ExportItem], guides: List[ExportItem]) -> None:
    lines = [
        "# EPUB 3 Library",
        "",
        "Download any **AvGeek Docs** book or aircraft guide as a standalone **EPUB 3** e-book for Apple Books, Kindle, Kobo, or Calibre.",
        "",
        "Every EPUB is generated automatically from the Markdown sources in `docs/books/` and `docs/guides/` using `scripts/build_epubs.py`.",
        "",
        "---",
        "",
        "## Books",
        "",
        "| Book | Chapters | Online | EPUB Download |",
        "| :--- | :--- | :--- | :--- |",
    ]
    for b in books:
        ch_count = max(1, len(b.sources) - 1)
        rel_epub = f"epubs/books/{b.slug}.epub"
        label = f"**{b.title}**" + (f" *({b.subtitle})*" if b.subtitle else "")
        lines.append(
            f"| {label} | {ch_count} chapters | [Read Online]({b.web_link}) | [:material-book-arrow-down: Download EPUB]({rel_epub}) |"
        )

    lines += [
        "",
        "---",
        "",
        "## Aircraft Guides",
        "",
        "| Guide | Type | Online | EPUB Download |",
        "| :--- | :--- | :--- | :--- |",
    ]
    for g in guides:
        gtype = "Storytelling Guide" if g.slug.endswith("_storytelling_guide") else "Master Flight Tutorial"
        rel_epub = f"epubs/guides/{g.slug}.epub"
        lines.append(
            f"| **{g.title}** | {gtype} | [Read Online]({g.web_link}) | [:material-book-arrow-down: Download EPUB]({rel_epub}) |"
        )

    lines += [
        "",
        "---",
        "",
        "## Build EPUBs Locally",
        "",
        "```bash",
        "# Export every book and guide into docs/epubs/",
        "python3 scripts/build_epubs.py",
        "",
        "# Export a single book or aircraft family to a custom directory",
        "python3 scripts/build_epubs.py --only books --output-dir dist/epubs",
        "python3 scripts/build_epubs.py --only guides --filter dc3 --output-dir dist/epubs",
        "```",
        "",
    ]
    CATALOG_PATH.write_text("\n".join(lines), encoding="utf-8")


# ---------------------------------------------------------------------------
# Main CLI
# ---------------------------------------------------------------------------

def main() -> None:
    parser = argparse.ArgumentParser(description="Export AvGeek Docs books and guides to EPUB 3.")
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DOCS_DIR / "epubs",
        help="Output directory for generated .epub files (default: docs/epubs)",
    )
    parser.add_argument(
        "--only",
        choices=["all", "books", "guides"],
        default="all",
        help="Export only books, only guides, or all (default: all)",
    )
    parser.add_argument(
        "--filter",
        type=str,
        default="",
        help="Optional case-insensitive substring filter on slug/title",
    )
    parser.add_argument(
        "--engine",
        choices=["auto", "pandoc", "python"],
        default="auto",
        help="EPUB builder backend (default: auto — uses pandoc if available, else pure Python)",
    )
    parser.add_argument(
        "--no-catalog",
        action="store_true",
        help="Do not update docs/epubs.md catalog page",
    )
    args = parser.parse_args()

    use_pandoc = False
    if args.engine == "pandoc":
        if not shutil.which("pandoc"):
            raise SystemExit("Error: --engine pandoc requested, but 'pandoc' is not on PATH.")
        use_pandoc = True
    elif args.engine == "auto":
        use_pandoc = shutil.which("pandoc") is not None

    engine_name = "pandoc (MathML)" if use_pandoc else "pure-python (stdlib)"
    print(f"Building EPUB 3 exports using engine: {engine_name}")

    all_books = discover_books(args.output_dir)
    all_guides = discover_guides(args.output_dir)

    items: List[ExportItem] = []
    if args.only in ("all", "books"):
        items.extend(all_books)
    if args.only in ("all", "guides"):
        items.extend(all_guides)

    if args.filter:
        flt = args.filter.lower()
        items = [it for it in items if flt in it.slug.lower() or flt in it.title.lower()]

    if not items:
        raise SystemExit("No matching books or guides found.")

    for it in items:
        if use_pandoc:
            build_epub_pandoc(it)
        else:
            build_epub_python(it)
        print(f"  [{it.kind:5s}] {it.output_path.relative_to(REPO_ROOT) if it.output_path.is_relative_to(REPO_ROOT) else it.output_path} ({human_size(it.output_path)})")

    if not args.no_catalog and args.only == "all" and not args.filter:
        write_catalog(all_books, all_guides)
        print(f"Updated catalog: {CATALOG_PATH.relative_to(REPO_ROOT)}")

    print(f"Done! Exported {len(items)} EPUB 3 file(s).")


if __name__ == "__main__":
    main()
