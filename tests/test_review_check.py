import io
import unittest
from contextlib import redirect_stdout
from itertools import combinations, product

import sampling_check as timing
from review_check import CALLS, Call, audit, main


class ReviewTests(unittest.TestCase):
    def test_hybrid_budget_and_delay(self):
        worst = 7
        for pair in combinations(timing.ALERTS, 2):
            for phase in range(0, 1200, timing.STEP):
                times = timing.schedule(1200, phase, pair)
                self.assertEqual(len(times), len(set(times)))
                self.assertEqual(len(times), 12)
                self.assertTrue(all(0 <= t < timing.DURATION for t in times))
                hits = sum(any(a + 150 <= t < a + 450 for t in times)
                           for a in timing.ONSETS)
                worst = min(worst, hits)
        self.assertEqual(worst, 0)
        self.assertAlmostEqual(timing.hybrid(300), 3/7)
        self.assertEqual(timing.hybrid(300, 150), 0.25)
        self.assertEqual(timing.hybrid(300, events=timing.ONSETS[-2:]), 0.25)
        with redirect_stdout(io.StringIO()) as output:
            timing.main()
        self.assertIn("42.9%", output.getvalue())

    def test_compare_to_exhaustive_small_audit(self):
        calls = [Call(3, 2, 1, 1, 1), Call(4, 2, 2, 0, 0), Call(3, 0, 0, 2, 0)]
        effects = [(1, -1, 0), (1, 1, 0, 0), (-1, -1, 0)]
        # Each pair of calls is equally likely even with different sizes.
        expected = [0.0] * 3
        for a, b in combinations(effects, 2):
            totals = [sum(x + y) for x, y in product(combinations(a, 2), combinations(b, 2))]
            for i, sign in enumerate((1, 0, -1)):
                expected[i] += sum((t > 0) - (t < 0) == sign for t in totals) / len(totals) / 3
        for actual, target in zip(audit(calls, 2, 2), expected):
            self.assertAlmostEqual(actual, target)

    def test_synthetic_counts_and_probabilities(self):
        for c in CALLS:
            self.assertLessEqual(c.fixed + c.switched_wrong, c.wrong_before)
            self.assertLessEqual(c.spoiled, c.frames - c.wrong_before)
        for k, loss in ((5, 0.310827588), (10, 0.175136743)):
            chances = audit(CALLS, k, 200 // k)
            self.assertAlmostEqual(sum(chances), 1)
            self.assertAlmostEqual(chances[2], loss)
        with redirect_stdout(io.StringIO()) as output:
            main()
        for result in ("34.13%", "4.28%", "1.78 points", "Calls made worse: 10"):
            self.assertIn(result, output.getvalue())

    def test_impossible_sample(self):
        with self.assertRaises(ValueError):
            audit(CALLS, 15, 1)
        with self.assertRaises(ValueError):
            audit(CALLS, 1, 4000)
