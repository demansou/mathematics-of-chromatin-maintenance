import csv
import unittest
from fractions import Fraction as F
from pathlib import Path

from tools.atlas import graph
from tools.model import fiber_metrics


class FiberModel(unittest.TestCase):
    def test_masked_loss_and_empty_sample(self):
        self.assertEqual(fiber_metrics(F(1,2), F(5,4), F(1,2), F(3,4)),
                         (F(3,4), F(13,16), F(13,12)))
        self.assertEqual(fiber_metrics(F(1), F(5,4), F(0), F(1)), (0, 0, None))

    def test_crossing_and_yield_ambiguity(self):
        with Path('evidence/growth.csv').open() as f:
            data = list(csv.DictReader(f))
        self.assertEqual(len(data), 24)
        def series(case):
            return {F(r['d']): r for r in data if r['case'] == case}
        few, small = series('few'), series('small')
        self.assertEqual(set(few), {0,F(1,4),F(2,7),F(1,2),F(3,4),1})
        for d, row in few.items():
            self.assertEqual(row['total_area'], small[d]['total_area'])
            self.assertEqual(F(row['total_area'])-1, (2-7*d)/8)
            self.assertEqual(F(small[d]['count'])-F(row['count']), d/4)
        self.assertEqual(series('empty')[1]['mean_area'], '')
        self.assertTrue(all(r['total_area']=='1' for r in series('reference').values()))

    def test_comparison_with_incomplete_reference(self):
        # Gain = 1/5. Replacement yield loss = 3/10. Crossing = 2/5.
        for i in range(11):
            d = F(i,10)
            focus = fiber_metrics(d, F(6,5), F(1,2), F(4,5))
            control = fiber_metrics(d, F(1), F(7,10), F(1))
            self.assertEqual(focus[1]<control[1], i>4)
            self.assertEqual(focus[1]==control[1], i==4)

    def test_replacement_progress(self):
        p, k, d, s = F(1,4), F(1,2), F(1,2), F(3,4)
        for _ in range(5):
            q = p+k*(1-p)
            self.assertTrue(p <= q <= 1)
            after = fiber_metrics(d, F(5,4), q, s)[1]
            before = fiber_metrics(d, F(5,4), p, s)[1]
            self.assertEqual(after-before, d*s*k*(1-p))
            p = q

    def test_connected_evidence(self):
        data = graph()
        ids = {r['id']:r['work'] for r in data['claims']}
        self.assertEqual(ids['C4'], ids['C1'])
        self.assertEqual(ids['R1'], 'MED:34103504')
        paper = data['works'][ids['R1']]
        self.assertEqual(paper['doi'], 'https://doi.org/10.1038/s41467-021-23775-9')
        self.assertIsNone(paper['rank'][ids['S1']][1])
        self.assertIn([ids['S1'], ids['R1']], [t[:2] for t in data['transfers']])
