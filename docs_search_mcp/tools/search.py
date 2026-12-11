"""Ranked full-text search (BM25) over sections."""

import math
import re
from collections import Counter

from ..core import documents, sections
from ..protocol import tool


def words(text):
    return re.findall(r"\w+", text.lower())


def rank(query, entries):
    """Yield (score, entry), counting heading words three times."""
    terms = set(words(query))
    bags = [Counter(words(e["heading"]) * 3 + words(e["body"])) for e in entries]
    sizes = [sum(bag.values()) for bag in bags]
    average = sum(sizes) / len(sizes) if sizes else 1
    for entry, bag, size in zip(entries, bags, sizes):
        score = 0
        for term in terms & bag.keys():
            holders = sum(term in other for other in bags)
            rarity = math.log(1 + (len(bags) - holders + 0.5) / (holders + 0.5))
            length = 1.2 * (0.25 + 0.75 * size / average)
            score += rarity * bag[term] * 2.2 / (bag[term] + length)
        if score:
            yield score, entry


@tool("Search all documents and return the best matching sections.",
      root="Folder with Markdown files", query="Words to look for",
      limit="Maximum sections to return")
def search_docs(root: str, query: str, limit: int = 5):
    entries = [{**section, "file": path}
               for path, text in documents(root) for section in sections(text)]
    ranked = sorted(rank(query, entries), key=lambda pair: -pair[0])
    return [{"file": e["file"], "heading": e["heading"], "line": e["line"],
             "score": round(score, 2), "text": e["body"][:800]}
            for score, e in ranked[:max(1, limit)]]
