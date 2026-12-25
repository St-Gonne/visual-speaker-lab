import unittest
from fractions import Fraction

from sampling_check import ALERTS, DURATION, STEP, WIDTHS, rate, schedule


class SamplingCheck(unittest.TestCase):
    def test_equal_budget_including_collisions(self):
        for period, alerts in ((1000, ()), (2000, ALERTS)):
            for phase in range(0, period, STEP):
                times = schedule(period, phase, alerts)
                self.assertEqual(len(times), 12)
                self.assertEqual(len(set(times)), 12)
                self.assertTrue(all(0 <= t < DURATION for t in times))

    def test_uniform_matches_grid_probability(self):
        for width in WIDTHS:
            self.assertEqual(rate(1000, (), width), Fraction(width, 1000))

    def test_look_at_end_is_excluded(self):
        # At 600 ms the targeted look falls exactly outside [500, 600).
        self.assertEqual(rate(2000, (500,), 100, events=(500,)), Fraction(1, 20))

    def test_lag_reverses_short_cue_advantage(self):
        for width in (100, 300):
            baseline = rate(1000, (), width)
            self.assertEqual(baseline, rate(1000, (), width, delay=150))
            self.assertGreater(rate(2000, ALERTS, width), baseline)
            self.assertLess(rate(2000, ALERTS, width, delay=150), baseline)

    def test_missed_alert_subset(self):
        for width in WIDTHS:
            for delay in (0, 150):
                self.assertEqual(rate(2000, ALERTS, width, delay, (8360, 11010)),
                                 Fraction(width, 2000))
