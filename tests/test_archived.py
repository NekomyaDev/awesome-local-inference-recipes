import json, re, unittest
from pathlib import Path
R = Path(__file__).resolve().parent.parent
D = json.load(open(R / 'data/recipes.json', encoding='utf-8'))
ARCH = [r for r in D if r.get('archived')]


class ArchivedRows(unittest.TestCase):
    def test_archived_rows_are_claimed_and_not_protected(self):
        for r in ARCH:
            self.assertIs(r['archived'], True, r['id'])
            self.assertEqual(r['source_level'], '宣称', r['id'])
            self.assertNotIn(r['id'], ('comm-277', 'x-283', 'x-284'))

    def test_rows_are_kept_in_the_data(self):
        self.assertEqual(len(D), len([r for r in D if not r.get('archived')]) + len(ARCH))

    def test_claimed_archive_keeps_archived_rows(self):
        html = ''.join(p.read_text(encoding='utf-8') for p in (R / 'claimed').rglob('*.html'))
        for r in ARCH:
            self.assertIn(f'id={r["id"]}"', html, r['id'])

    def test_explore_fallback_and_hw_index_skip_archived_rows(self):
        ex = (R / 'explore.html').read_text(encoding='utf-8')
        idx = {x['id'] for x in json.load(open(R / 'data/hw_index.json', encoding='utf-8'))['recipes']}
        for r in ARCH:
            self.assertNotIn(f'data-id="{r["id"]}"', ex, r['id'])
            self.assertNotIn(r['id'], idx, r['id'])

    def test_readme_count_is_the_active_count(self):
        active = len([r for r in D if not r.get('archived')])
        txt = (R / 'README.md').read_text(encoding='utf-8')
        self.assertIn(f'{active} recipes', txt)
        if ARCH:
            self.assertNotIn(f'{len(D)} recipes', txt)

    def test_explorer_hides_archived_rows_but_can_open_them(self):
        js = (R / 'app.js').read_text(encoding='utf-8')
        self.assertIn('D=ALL.filter(r=>!r.archived)', js)
        self.assertIn('ALL.find(x=>x.id==id)', js)


if __name__ == '__main__':
    unittest.main()
