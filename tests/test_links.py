import unittest

from docs_search_mcp.tools.links import find_broken_links
from helper import DocsTest


class LinksTest(DocsTest):
    FILES = {
        "a.md": "[ok](sub/b.md#x) [bad](gone.md) [web](https://example.com) [top](#a)\n"
                "`[code](no.md)`\n\n```\n[code](no.md)\n```\n",
        "sub/b.md": "[up](../a.md) [root](/a.md) ![image](no.png)\n",
    }

    def test_only_missing_files_are_reported(self):
        links = [entry["link"] for entry in find_broken_links(self.root)]
        self.assertEqual(links, ["gone.md", "no.png"])


if __name__ == "__main__":
    unittest.main()
