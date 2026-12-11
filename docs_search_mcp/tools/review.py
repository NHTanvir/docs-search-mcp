"""Tools for reviewing a documentation folder."""

import re

from ..core import documents, scan
from ..protocol import tool

ROOT = "Folder with Markdown files"
TODO = re.compile(r"\b(TODO|FIXME|TBD)\b")


@tool("Find unfinished notes: TODO, FIXME and TBD.", root=ROOT)
def find_todos(root: str):
    return [{"file": path, "line": number, "text": line.strip()}
            for path, text in documents(root)
            for number, line, in_code in scan(text)
            if not in_code and TODO.search(line)]


@tool("Count documents and words, and list the longest documents.", root=ROOT)
def docs_stats(root: str):
    sizes = {path: len(text.split()) for path, text in documents(root)}
    longest = sorted(sizes.items(), key=lambda item: -item[1])[:5]
    return {"documents": len(sizes), "words": sum(sizes.values()),
            "longest": [{"file": path, "words": count} for path, count in longest]}
