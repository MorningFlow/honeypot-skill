import io
import json
import os
import sys
import unittest
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import library  # noqa: E402


class LibraryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.entries = library.load()

    def test_catalog_shape(self):
        self.assertGreater(len(self.entries), 300)
        for e in self.entries:
            for k in ("name", "url", "description", "section", "category", "subcategory"):
                self.assertIn(k, e)
            self.assertTrue(e["name"])
            self.assertTrue(e["url"].startswith(("http://", "https://")), e["url"])

    def test_search_requires_every_word(self):
        rows = library.search(self.entries, "ssh honeypot")
        self.assertTrue(rows)
        for e in rows:
            self.assertIn("ssh", library.haystack(e))
            self.assertIn("honeypot", library.haystack(e))

    def test_known_entries_present(self):
        names = {e["name"].lower() for e in self.entries}
        for n in ("cowrie", "opencanary", "canarytokens"):
            self.assertTrue(any(n in x for x in names), n)

    def test_cli_search_json(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            library.main(["search", "elasticsearch", "--json", "--limit", "3"])
        rows = json.loads(buf.getvalue())
        self.assertLessEqual(len(rows), 3)
        self.assertTrue(rows)

    def test_cli_categories(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            library.main(["categories"])
        self.assertIn("Honeytokens", buf.getvalue())


if __name__ == "__main__":
    unittest.main()
