"""Write the GitHub Pages index.html from build/page.html: add a document head (charset, viewport, small reset) and
escape non-ASCII characters inside the script so the page survives servers that do not declare UTF-8."""
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
page = (REPO / "build" / "page.html").read_text(encoding="utf8")
i = page.index("<script>\n\"use strict\"")
page = page[:i] + "".join(c if ord(c) < 128 else "\\u%04x" % ord(c) for c in page[i:])
HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<style>:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style>
</head>
<body>
"""
(REPO / "index.html").write_text(HEAD + page + "\n</body>\n</html>\n", encoding="utf8")
(REPO / ".nojekyll").touch()
print("wrote index.html")
