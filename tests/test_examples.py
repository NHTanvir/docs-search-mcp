import unittest

from docs_search_mcp.tools.examples import find_code_examples
from helper import DocsTest


class ExamplesTest(DocsTest):
    FILES = {"a.md": "Hi\n\n```python\nprint(1)\n```\n\n```bash\nls\n```\n"}

    def test_all(self):
        self.assertEqual(len(find_code_examples(self.root)), 2)

    def test_by_language(self):
        found = find_code_examples(self.root, language="Python")
        self.assertEqual((found[0]["code"], found[0]["line"]), ("print(1)\n", 3))

    def test_by_text(self):
        self.assertEqual(find_code_examples(self.root, text="ls")[0]["language"], "bash")


if __name__ == "__main__":
    unittest.main()
