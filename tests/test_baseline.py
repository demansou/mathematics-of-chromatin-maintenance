import math
import unittest
from fractions import Fraction
from tools.atlas import graph
from tools.proofs import audit
from tools.model import scenarios


class Baseline(unittest.TestCase):
    def test_directions_and_rank(self):
        g = graph()
        a,b = g['seeds']
        x,y = g['works'][a],g['works'][b]
        self.assertIn(b,x['incoming'])
        self.assertIn(a,y['out'])
        self.assertNotIn(b,x['out'])
        self.assertEqual(y['rank'][a],[17,17/math.sqrt(47*44)])
        self.assertEqual(len(set(x['incoming']+y['incoming'])),36)
        self.assertEqual(sum(len(w['out']) for w in g['works'].values()),441)

    def test_threshold(self):
        for row in scenarios()['sensitivity.csv'].splitlines()[1:]:
            f,k,w,u = map(Fraction,row.split(','))
            self.assertEqual(u>=1, k*f>=4*(1-f))
            self.assertEqual((1-w)*u,Fraction(1,5))

    def test_history(self):
        x = [Fraction(row.split(',')[-1]) for row in
             scenarios()['trajectories.csv'].splitlines()[2::6]]
        self.assertEqual(x,[Fraction(3,4),1,Fraction(7,8)])

    def test_incomplete_or_unsafe_audit(self):
        for report in ['',"'Chromatin.x' depends on axioms: [sorryAx]",
                       "'Chromatin.x' depends on axioms: [NewAssumption]"]:
            with self.assertRaises(ValueError):
                audit(report,['x'])
