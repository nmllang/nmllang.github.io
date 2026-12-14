from pathlib import Path
import unittest, json, tempfile, shutil
from build import build_site

class Pages(unittest.TestCase):
    def test_nested(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            shutil.copytree('content',root/'content')
            for lang in ('','en/'):
                folder = root/'content'/lang
                text = (folder/'index.md').read_text('utf8').replace('canonical: /'+lang, 'canonical: /'+lang+'guide/').replace('id: home','id: guide')
                (folder/'guide.md').write_text(text,'utf8')
            out = build_site(root)
            self.assertIn('/en/guide/', (out/'guide/index.html').read_text('utf8'))
            self.assertEqual(len(json.loads((out/'search-index.json').read_text('utf8'))),4)
            (root/'content/en/guide.md').unlink()
            with self.assertRaises(ValueError): build_site(root)
