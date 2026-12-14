"""Add legacy /zh/ entry points after Hugo builds the native Chinese site."""

import html
import json
from pathlib import Path
import sys
from urllib.parse import quote


def apply(directory):
    root = Path(directory)
    if not (root / "en/index.html").exists() or "zh-Hans" not in (root / "index.html").read_text():
        raise ValueError("Expected Chinese root and English /en/ homepages")

    # Only mirror Hugo content, never independent apps or language-specific JS.
    sections = ("authors", "categories", "category", "course", "event", "gallery",
                "post", "project", "publication", "publication-type", "publication_types",
                "tag", "tags", "talk")
    pages = [root / "index.html"]
    for section in sections:
        pages.extend((root / section).rglob("index.html"))
    for page in pages:
        relative = page.relative_to(root)
        alias = root / "zh" / relative
        alias.parent.mkdir(parents=True, exist_ok=True)
        url = quote("/" + relative.as_posix()[:-len("index.html")])
        alias.write_text(
            '<!doctype html><html lang="zh-Hans"><meta charset="utf-8">'
            '<meta name="robots" content="noindex">'
            f'<link rel="canonical" href="{html.escape(url)}">'
            f'<script>location.replace({json.dumps(url)}+location.search+location.hash)</script>'
            f'<meta http-equiv="refresh" content="0;url={url}">'
            f'<a href="{url}">进入中文页面</a></html>', encoding="utf-8")


if __name__ == "__main__":
    apply(sys.argv[1])
