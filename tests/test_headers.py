import unittest
from headers import compare


class Contract(unittest.TestCase):
    def test_reordering(self):
        self.assertTrue(compare(["a", "b"], ["b", "a"])["matches"])
        self.assertTrue(compare(["a", "b"], ["b", "a"], True)["reordered"])

    def test_rename_and_repeat(self):
        self.assertEqual(compare(["a", "b"], ["a", "c", "c"]),
                         dict(matches=False, missing=["b"], extra=["c"], duplicates=["c"], reordered=False))

    def test_invalid_contract(self):
        with self.assertRaises(ValueError):
            compare(["a", "a"], ["a"])
