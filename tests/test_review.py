import unittest

from docs_search_mcp.tools import review
from helper import DocsTest


class ReviewTest(DocsTest):
    FILES = {"a.md": "one two\n\nTODO: write\n", "b.md": "one\n\n```\nTODO\n```\n"}

    def test_todos_skip_code(self):
        self.assertEqual(review.find_todos(self.root),
                         [{"file": "a.md", "line": 3, "text": "TODO: write"}])

    def test_stats(self):
        result = review.docs_stats(self.root)
        self.assertEqual((result["documents"], result["words"]), (2, 8))
        self.assertEqual(result["longest"][0]["file"], "a.md")


if __name__ == "__main__":
    unittest.main()
