import unittest

from docs_search_mcp.tools import browse
from helper import DocsTest


class BrowseTest(DocsTest):
    FILES = {
        "guide.md": "# Guide\n\nHi\n\n## Install\n\n```bash\n# not a heading\n```\n\n"
                    "### Linux\n\nApt\n\n## Use\n\nRun\n",
        "node_modules/x.md": "# Hidden\n",
    }

    def test_list_docs(self):
        self.assertEqual(browse.list_docs(self.root),
                         [{"file": "guide.md", "title": "Guide"}])

    def test_outline_ignores_code(self):
        headings = [h["heading"] for h in browse.doc_outline(self.root, "guide.md")]
        self.assertEqual(headings, ["Guide", "Install", "Linux", "Use"])

    def test_read_section(self):
        text = browse.read_section(self.root, "guide.md", "install")
        self.assertIn("Apt", text)
        self.assertNotIn("Run", text)

    def test_file_outside_folder(self):
        with self.assertRaises(ValueError):
            browse.doc_outline(self.root, "../secret.md")


if __name__ == "__main__":
    unittest.main()
