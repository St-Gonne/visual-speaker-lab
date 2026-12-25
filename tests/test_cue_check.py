import unittest

from cue_check import CASES, compare, score


class CueCheck(unittest.TestCase):
    def test_reference_is_hidden_from_both_rules(self):
        # An indistinguishable pair exposes the limit of timing evidence.
        self.assertEqual(CASES[0][2], CASES[-1][2])
        first, *_, last = compare()
        self.assertNotEqual(first[1], last[1])
        self.assertEqual(first[2:], last[2:])
        self.assertEqual(last[2:], ("A", "A"))

    def test_both_costs_of_abstention(self):
        rows = list(compare())
        self.assertEqual(rows[1][1:], ("A", "A", None))
        self.assertEqual(rows[2][1:], ("A", "B", None))
        self.assertEqual(score(rows, 2), dict(correct=2, wrong=2, unknown=2))
        self.assertEqual(score(rows, 3), dict(correct=1, wrong=1, unknown=4))
