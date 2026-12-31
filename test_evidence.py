import unittest
from evidence_demo import Record, cases, decide


class EvidenceTests(unittest.TestCase):
    def test_examples(self):
        expected = ['UNKNOWN_ABSTAIN', 'UNKNOWN_ABSTAIN', 'POSITIVE',
                    'NEGATIVE_NULL', 'CONTRADICTORY']
        for rows, result in zip(cases.values(), expected, strict=True):
            self.assertEqual(decide('drug', rows), result)
            self.assertEqual(decide('drug', reversed(rows)), result)

    def test_missing_and_invalid(self):
        self.assertEqual(decide('drug', [Record('drug', 0, 'POSITIVE'),
                                         Record('drug', 1, 'INCONCLUSIVE')]),
                         'UNKNOWN_ABSTAIN')
