"""Find code examples in documents."""

import re

from ..core import documents
from ..protocol import tool

BLOCK = re.compile(r"^(`{3,}|~{3,})[ \t]*([\w+-]*)[^\n]*\n(.*?)^\1", re.M | re.S)


@tool("Find code examples, optionally by language or text.",
      root="Folder with Markdown files", language="For example python or bash",
      text="Only examples containing this text")
def find_code_examples(root: str, language: str = "", text: str = ""):
    found = []
    for path, body in documents(root):
        for match in BLOCK.finditer(body):
            if language and match.group(2).lower() != language.lower():
                continue
            if text.lower() in match.group(3).lower():
                found.append({"file": path, "line": body.count("\n", 0, match.start()) + 1,
                              "language": match.group(2), "code": match.group(3)})
    return found
