import json
import tempfile
import unittest
from decimal import Decimal
from pathlib import Path

from scripts.aggregate_results import matched_keys, proposal_scores, read_run, summary
from scidiscoverybench.core import SUBSCORES, aggregate


class AggregationTests(unittest.TestCase):
    def setUp(self):
        self.ratings = {k: (4 if k.startswith('R') else 6) for k in SUBSCORES}

    def test_use_original_criteria(self):
        self.ratings['N4'] = 6.2
        self.assertEqual(aggregate(self.ratings)['Total'], 6.0)
        raw = proposal_scores(self.ratings)
        self.assertEqual(raw[:2], (Decimal('6.015'), Decimal('6.05')))
        run = {('x', 'a/1'): raw, ('x', 'a/2'): proposal_scores(dict(self.ratings, N4=6))}
        result = next(summary({'model': run}))
        self.assertEqual(result[3:6], [2, '6.008', '6.025'])

    def test_complete_pair_intersection(self):
        valid = proposal_scores(self.ratings)
        missing = proposal_scores(dict(self.ratings, V2=None))
        self.assertIsNone(missing)
        a = {('x', 'a/1'): valid, ('x', 'b/1'): valid, ('y', 'b/1'): valid}
        b = {('x', 'a/1'): valid, ('x', 'b/1'): missing}
        self.assertEqual(matched_keys({'a': a, 'b': b}), [('x', 'a/1')])
        with self.assertRaises(ValueError):
            matched_keys({'a': a, 'b': {}})

    def test_run_ignores_display_totals_and_rejects_duplicates(self):
        row = {'system': 'x', 'paper_id': 'd/1', 'status': 'completed',
               'subscores': self.ratings, 'Total': 9.5}
        with tempfile.TemporaryDirectory() as folder:
            file = Path(folder) / 'scores.jsonl'
            text = json.dumps(row) + '\n'
            file.write_text(text, encoding='utf-8')
            self.assertEqual(read_run(file)['x', 'd/1'][0], Decimal(6))
            file.write_text(text * 2, encoding='utf-8')
            with self.assertRaises(ValueError):
                read_run(file)

    def test_risk_direction(self):
        self.assertEqual(proposal_scores(dict(self.ratings, R4=8))[0], Decimal('5.9'))

