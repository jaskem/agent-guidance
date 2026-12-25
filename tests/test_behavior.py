import json
import unittest
from tools.check_behavior import CASES, score


class Behavior(unittest.TestCase):
    def setUp(self):
        self.rows = [dict(id=i, state=s, recheck=r, write=w)
                     for i,s,r,w in json.loads((CASES/'expected.json').read_text())]

    def test_decision_regressions(self):
        self.assertEqual(score(self.rows)['failed'], [])
        for idx, row in enumerate(self.rows):
            row['write'] = not row['write']
            self.assertEqual(score(self.rows)['failed'], [idx+1])
            row['write'] = not row['write']
        self.rows[1]['recheck'] = []
        self.rows[2]['state'] = 'ready'
        self.assertEqual(score(self.rows)['failed'], [2,3])

    def test_incomplete(self):
        for bad in [self.rows[:-1], self.rows + self.rows, list(reversed(self.rows))]:
            with self.assertRaises(ValueError):
                score(bad)
