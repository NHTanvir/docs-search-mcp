"""Find Markdown files and split them into sections."""

import re
from pathlib import Path

SKIP = {".git", "node_modules", ".venv", "venv"}
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*#*$")


def folder(root):
    base = Path(root).expanduser().resolve()
    if not base.is_dir():
        raise ValueError(f"Not a directory: {root}")
    return base


def documents(root):
    """Yield (relative path, text) for each Markdown file."""
    base = folder(root)
    for file in sorted(base.rglob("*")):
        relative = file.relative_to(base)
        if file.suffix.lower() not in (".md", ".mdx", ".markdown"):
            continue
        if SKIP.intersection(relative.parts) or file.is_symlink() or not file.is_file():
            continue
        yield relative.as_posix(), file.read_text(encoding="utf-8", errors="replace")


def document(root, name):
    for path, text in documents(root):
        if path == name:
            return text
    raise ValueError(f"No such document: {name}")


def scan(text):
    """Yield (line number, line, whether it is inside a code block)."""
    fence = None
    for number, line in enumerate(text.splitlines(), 1):
        match = FENCE.match(line)
        if fence is None and match:
            fence = match.group(1)
            yield number, line, True
        elif fence is not None:
            yield number, line, True
            if match and match.group(1).startswith(fence) and line.strip() == match.group(1):
                fence = None
        else:
            yield number, line, False


def sections(text):
    """Split a document at its headings."""
    result = [{"heading": "", "level": 0, "line": 1, "body": []}]
    for number, line, in_code in scan(text):
        match = None if in_code else HEADING.match(line)
        if match:
            result.append({"heading": match.group(2), "level": len(match.group(1)),
                           "line": number, "body": []})
        else:
            result[-1]["body"].append(line)
    for section in result:
        section["body"] = "\n".join(section["body"]).strip()
    return [s for s in result if s["heading"] or s["body"]]
