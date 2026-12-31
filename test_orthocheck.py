import unittest
import examples as ex
from checks import audit, reference
from orthocheck import FUNCTIONS


class Verification(unittest.TestCase):
    def test_known(self):
        self.assertEqual(reference((1, 3)), 1)

    def test_circular(self):
        self.assertEqual(ex.sample((1, 3)), ex.mirrored_test((1, 3)))
        self.assertNotEqual(ex.sample((1, 3)), reference((1, 3)))

    def test_control(self):
        self.assertEqual(audit(ex.correct), [])

    def test_mutants(self):
        for fn in FUNCTIONS[1:]:
            with self.subTest(fn=fn):
                self.assertTrue(any(row[1] == "pairwise" for row in audit(fn)))

    def test_nonfinite(self):
        self.assertTrue(audit(lambda xs: float("nan")))

    def test_exception(self):
        self.assertTrue(audit(lambda xs: 1/0))
