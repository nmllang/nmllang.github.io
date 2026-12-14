import tempfile
import unittest
from pathlib import Path

from build import build_site

TEMPLATE = (
    '<html lang="{{ lang }}"><head>'
    '<link rel="stylesheet" href="/assets/css/spec.css">'
    '<link rel="stylesheet" href="/assets/css/portal.css"></head>'
    "<body>{{ body|safe }}</body></html>"
)


class BuildSiteTest(unittest.TestCase):
    def test_builds_bilingual_dist_and_cname(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "content" / "en").mkdir(parents=True)
            (root / "templates").mkdir()
            (root / "templates" / "base.html").write_text(TEMPLATE, encoding="utf-8")
            (root / "content" / "index.md").write_text("---\nid: home\ntitle: NML\nupdated: 2026-12-14\nnml_version: '0.5'\nstatus: draft\ncanonical: /\n---\n# NML\n", encoding="utf-8")
            (root / "content" / "en" / "index.md").write_text("---\nid: home\ntitle: NML\nupdated: 2026-12-14\nnml_version: '0.5'\nstatus: draft\ncanonical: /en/\n---\n# NML\n", encoding="utf-8")
            (root / "content" / "CNAME").write_text("nml-lang.org\n", encoding="utf-8")
            out = build_site(root)
            self.assertTrue((out / "index.html").is_file())
            self.assertTrue((out / "en" / "index.html").is_file())
            self.assertEqual((out / "CNAME").read_text(encoding="utf-8"), "nml-lang.org\n")
            html = (out / "index.html").read_text(encoding="utf-8")
            self.assertNotIn("canonical:", html)
            self.assertIn('lang="zh"', html)
            self.assertIn("/assets/css/spec.css", html)
            self.assertIn("<h1>NML</h1>", html)


if __name__ == "__main__":
    unittest.main()
