import tempfile
import unittest
from pathlib import Path

from build import build_site


class BuildSiteTest(unittest.TestCase):
    def test_builds_bilingual_dist_and_cname(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "content").mkdir()
            (root / "content" / "index.md").write_text("---\ncanonical: /\n---\n# NML\n", encoding="utf-8")
            (root / "content" / "en" / "index.md").parent.mkdir()
            (root / "content" / "en" / "index.md").write_text("---\ncanonical: /en/\n---\n# NML\n", encoding="utf-8")
            (root / "content" / "CNAME").write_text("nml-lang.org\n", encoding="utf-8")
            out = build_site(root)
            self.assertTrue((out / "index.html").is_file())
            self.assertTrue((out / "en" / "index.html").is_file())
            self.assertEqual((out / "CNAME").read_text(encoding="utf-8"), "nml-lang.org\n")


if __name__ == "__main__":
    unittest.main()
