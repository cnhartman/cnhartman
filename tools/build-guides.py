#!/usr/bin/env python3
"""Build the HTML guide pages from the Markdown sources.

Source:  docs/git-vscode-guide/        (README.md + docs/*.md)
Output:  guides/git-vscode/            (index.html + one page per guide)

Requires pandoc (https://pandoc.org). Run from anywhere:

    python tools/build-guides.py

GitHub-style alerts ("> [!NOTE]") are converted to colored callout boxes.
"""
import html
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "docs" / "git-vscode-guide"
OUT = ROOT / "guides" / "git-vscode"
GUIDE_TITLE = "Git and VS Code for Content Teams"
SOURCE_URL = "https://github.com/cnhartman/cnhartman/tree/main/docs/git-vscode-guide"

ALERTS = {
    "NOTE": ("ℹ️", "Note", "note"),
    "TIP": ("💡", "Tip", "tip"),
    "IMPORTANT": ("❗", "Important", "important"),
    "WARNING": ("⚠️", "Warning", "warning"),
    "CAUTION": ("🛑", "Caution", "caution"),
}


def convert_alerts(text):
    """Turn '> [!TYPE]' blockquotes into pandoc fenced divs."""
    lines = text.split("\n")
    out, i = [], 0
    while i < len(lines):
        m = re.match(r"^> \[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\s*$", lines[i])
        if not m:
            out.append(lines[i])
            i += 1
            continue
        icon, label, css = ALERTS[m.group(1)]
        i += 1
        body = []
        while i < len(lines) and lines[i].startswith(">"):
            body.append(re.sub(r"^> ?", "", lines[i]))
            i += 1
        if body:  # the box already has a title, so drop a duplicate "Note:" / "Tip." label
            body[0] = re.sub(r"^\*\*(?:Note|Tip)[.:]\*\*\s*", "", body[0])
        out.append("::: {.callout .%s}" % css)
        out.append("[%s %s]{.callout-title}" % (icon, label))
        out.append("")
        out.extend(body)
        out.append("")
        out.append(":::")
    return "\n".join(out)


def rewrite_links(text):
    """Point links to the Markdown files at the generated HTML pages."""
    return re.sub(
        r"\]\((?:docs/)?(\d\d-[a-z-]+)\.md(#[^)]*)?\)",
        lambda m: "](%s.html%s)" % (m.group(1), m.group(2) or ""),
        text,
    )


def pandoc(md):
    result = subprocess.run(
        ["pandoc", "-f", "markdown-smart", "-t", "html5", "--wrap=none"],
        input=md, capture_output=True, text=True, encoding="utf-8",
    )
    if result.returncode != 0:
        sys.exit(result.stderr)
    return result.stdout


def first_heading(md):
    m = re.search(r"^# (.+)$", md, flags=re.M)
    return re.sub(r"[`*]", "", m.group(1)) if m else GUIDE_TITLE


def main():
    pages = [("index", SRC / "README.md", "Overview")]
    for f in sorted((SRC / "docs").glob("*.md")):
        pages.append((f.stem, f, None))

    sources = {}
    for slug, path, label in pages:
        md = rewrite_links(convert_alerts(path.read_text(encoding="utf-8")))
        sources[slug] = (md, label or first_heading(md))

    OUT.mkdir(parents=True, exist_ok=True)
    slugs = [p[0] for p in pages]
    for n, slug in enumerate(slugs):
        md, title = sources[slug]
        content = pandoc(md)
        nav = "\n".join(
            '<li><a href="%s.html"%s>%s</a></li>'
            % (s, ' aria-current="page"' if s == slug else "", html.escape(sources[s][1]))
            for s in slugs
        )
        pager = ""
        if n > 0:
            prev = slugs[n - 1]
            pager += '<a class="prev" href="%s.html">&larr; %s</a>' % (prev, html.escape(sources[prev][1]))
        if n < len(slugs) - 1:
            nxt = slugs[n + 1]
            pager += '<a class="next" href="%s.html">%s &rarr;</a>' % (nxt, html.escape(sources[nxt][1]))
        page_title = GUIDE_TITLE if slug == "index" else "%s | %s" % (title, GUIDE_TITLE)
        doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(page_title)}</title>
<link rel="stylesheet" href="guide.css">
</head>
<body>
<header class="topbar">
<a href="../../">&larr; Portfolio</a>
<span class="topbar-title">{GUIDE_TITLE}</span>
<a href="{SOURCE_URL}">View source</a>
</header>
<div class="layout">
<nav class="side" aria-label="Guide sections">
<ul>
{nav}
</ul>
</nav>
<main>
{content}
<footer class="pager">{pager}</footer>
</main>
</div>
</body>
</html>
"""
        (OUT / (slug + ".html")).write_text(doc, encoding="utf-8")
        print("wrote", OUT / (slug + ".html"))


if __name__ == "__main__":
    main()
