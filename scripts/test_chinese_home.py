from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from chinese_home import apply


class LegacyLinks(unittest.TestCase):
    def test_chinese_aliases_preserve_query_and_fragment(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            for path in ("index.html", "en/index.html", "authors/学生/index.html",
                         "slides/demo/index.html", "zh/js/app.js"):
                file = root / path
                file.parent.mkdir(parents=True, exist_ok=True)
                file.write_text("zh-Hans" if path == "index.html" else path)
            apply(root)
            self.assertEqual((root / "index.html").read_text(), "zh-Hans")
            self.assertEqual((root / "en/index.html").read_text(), "en/index.html")
            self.assertIn('replace("/"+location.search+location.hash)', (root / "zh/index.html").read_text())
            self.assertIn('/authors/%E5%AD%A6%E7%94%9F/', (root / "zh/authors/学生/index.html").read_text())
            self.assertFalse((root / "zh/slides").exists())
            self.assertEqual((root / "zh/js/app.js").read_text(), "zh/js/app.js")
