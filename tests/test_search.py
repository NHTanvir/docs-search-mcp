import unittest

from docs_search_mcp.tools.search import search_docs
from helper import DocsTest


class SearchTest(DocsTest):
    FILES = {
        "a.md": "# Install\n\nUse pip to install the package.\n",
        "b.md": "# Other\n\nThis page mentions install once, among many other words.\n",
        "c.md": "# Unrelated\n\nNothing here.\n",
    }

    def test_best_match_first(self):
        files = [hit["file"] for hit in search_docs(self.root, "install")]
        self.assertEqual(files, ["a.md", "b.md"])

    def test_no_match(self):
        self.assertEqual(search_docs(self.root, "zebra"), [])

    def test_limit(self):
        self.assertEqual(len(search_docs(self.root, "install", 1)), 1)


if __name__ == "__main__":
    unittest.main()
