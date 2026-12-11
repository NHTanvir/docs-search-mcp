"""Find links to files that do not exist."""

import re
from urllib.parse import unquote

from ..core import documents, folder, scan
from ..protocol import tool

LINK = re.compile(r"\[[^\]]*\]\(\s*<?([^)\s>]+)")
EXTERNAL = re.compile(r"^([a-z][a-z0-9+.-]*:|//|#)", re.I)


@tool("Find relative links that point to missing files.",
      root="Folder with Markdown files")
def find_broken_links(root: str):
    base, broken = folder(root), []
    for path, text in documents(root):
        for number, line, in_code in scan(text):
            if in_code:
                continue
            for target in LINK.findall(re.sub(r"`[^`]*`", "", line)):
                if EXTERNAL.match(target):
                    continue
                name = unquote(re.split(r"[#?]", target)[0])
                start = base if name.startswith("/") else (base / path).parent
                if not (start / name.lstrip("/")).exists():
                    broken.append({"file": path, "line": number, "link": target})
    return broken
