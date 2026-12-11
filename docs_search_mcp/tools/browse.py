"""Tools for browsing documents."""

from ..core import document, documents, sections
from ..protocol import tool

ROOT = "Folder with Markdown files"
FILE = "Document path relative to the folder"


@tool("List the documents with their titles.", root=ROOT)
def list_docs(root: str):
    return [{"file": path, "title": next(
        (s["heading"] for s in sections(text) if s["heading"]), path)}
        for path, text in documents(root)]


@tool("Show the headings of a document.", root=ROOT, file=FILE)
def doc_outline(root: str, file: str):
    return [{"heading": s["heading"], "level": s["level"], "line": s["line"]}
            for s in sections(document(root, file)) if s["heading"]]


@tool("Read one section of a document, including its subsections.",
      root=ROOT, file=FILE, heading="Heading text, ignoring case")
def read_section(root: str, file: str, heading: str):
    parts = sections(document(root, file))
    for index, section in enumerate(parts):
        if section["heading"].lower() != heading.lower():
            continue
        chosen = [section]
        for other in parts[index + 1:]:
            if other["level"] <= section["level"]:
                break
            chosen.append(other)
        return "\n\n".join(
            f"{'#' * s['level']} {s['heading']}\n\n{s['body']}".strip() for s in chosen)
    raise ValueError(f"No such heading: {heading}")
