"""Check retrieval and linkage. These tests cannot judge biological comparability."""
import csv
import json
import unittest
from collections import Counter
from pathlib import Path

from tools.search import candidates, normalize


class Screen(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.atlas = json.loads(Path('atlas/works.json').read_text())
        cls.snapshot = json.loads(Path('evidence/search.json').read_text())
        with open('evidence/screen.csv', newline='') as f:
            cls.rows = list(csv.DictReader(f))

    def test_coverage_and_provenance(self):
        self.assertEqual(self.snapshot['count'], len(self.snapshot['records']))
        self.assertEqual(self.snapshot['count'], 29)
        keys = candidates(self.atlas, self.snapshot)
        self.assertEqual(sum(bool(a) for a, b in keys.values()), 36)
        self.assertEqual(sum(bool(a and b) for a, b in keys.values()), 5)
        self.assertEqual(len(keys), 60)
        self.assertEqual(len(self.rows), len(keys))
        self.assertEqual(len({r['source'] for r in self.rows}), len(keys))
        titles = {w['id']: w['title'] for w in self.atlas['works']}
        for key, (a, b) in keys.items():
            url = ('https://doi.org/' + key if key.startswith('10.') else
                   'https://europepmc.org/article/' + b.replace(':', '/'))
            row, = [r for r in self.rows if r['source'] == url]
            self.assertEqual((row['citing_id'], row['epmc']), (a, b))
            self.assertEqual(row['title'], titles[a] if a else self.snapshot['records'][b]['title'])
            self.assertTrue(row['reason'].strip())

    def test_review_counts_and_seed_exclusion(self):
        self.assertEqual(Counter(r['depth'] for r in self.rows),
                         {'full text': 13, 'abstract': 33, 'metadata': 10, 'title': 4})
        self.assertEqual(Counter(r['classification'] for r in self.rows),
                         {'seed': 2, 'different model': 39, 'methods': 4,
                          'related data': 1, 'synthesis': 12, 'unresolved': 2})
        self.assertEqual({r['epmc'] for r in self.rows if r['classification'] == 'seed'},
                         {'MED:26935106', 'MED:28600325'})

    def test_reject_partial_or_duplicate_search(self):
        item = dict(source='MED', id='1', title='study', pubYear='2021')
        response = dict(hitCount=2, request={'queryString': 'test'},
                        resultList={'result': [item]})
        with self.assertRaisesRegex(ValueError, 'Incomplete'):
            normalize(response)
        response['resultList']['result'].append(item)
        with self.assertRaisesRegex(ValueError, 'Duplicate'):
            normalize(response)

    def test_id_namespace_and_doi_matching(self):
        atlas = {'seeds': ['W0'], 'works': [
            dict(id='W1', refs=['W0'], doi='https://doi.org/10.X/Y')]}
        snap = {'records': {'MED:1': {'doi': '10.x/y'}, 'ETH:1': {'doi': ''}}}
        self.assertEqual(candidates(atlas, snap),
                         {'10.x/y': ['W1', 'MED:1'], 'ETH:1': ['', 'ETH:1']})
