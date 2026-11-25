import random
import unittest
from fractions import Fraction

from ruin import exact_table, expected_duration, simulate, win_probability


class RuinTests(unittest.TestCase):
    def test_fair_game(self):
        self.assertAlmostEqual(win_probability(10, 20, 0.5), 0.5)
        self.assertEqual(expected_duration(10, 20, 0.5), 100)
        self.assertEqual(expected_duration(1, 100, 0.5), 99)

    def test_formulas_match_exact_recurrences(self):
        for N, p in [(10, Fraction(1, 2)), (10, Fraction(18, 37)), (7, Fraction(3, 5))]:
            win, dur = exact_table(N, p)
            for k in range(N + 1):
                self.assertAlmostEqual(win_probability(k, N, float(p)), float(win[k]), places=12)
                self.assertAlmostEqual(expected_duration(k, N, float(p)), float(dur[k]), places=9)

    def test_roulette(self):
        # Red on a single-zero wheel wins 18 times in 37. Doubling 10 units to 20 a unit at a time:
        p = 18 / 37
        self.assertAlmostEqual(win_probability(10, 20, p), 0.3680, places=4)
        # Small edge, big effect: the same game from 50 to 100 is won less than 7% of the time.
        self.assertLess(win_probability(50, 100, p), 0.07)

    def test_boundaries(self):
        for p in (0.3, 0.5, 0.7):
            self.assertEqual(win_probability(0, 10, p), 0)
            self.assertAlmostEqual(win_probability(10, 10, p), 1)
            self.assertAlmostEqual(expected_duration(0, 10, p), 0)
            self.assertAlmostEqual(expected_duration(10, 10, p), 0, places=9)

    def test_simulation(self):
        rng = random.Random(4)
        for k, N, p in [(10, 20, 0.5), (5, 12, 0.45)]:
            w, d = simulate(k, N, p, 20000, rng)
            self.assertAlmostEqual(w, win_probability(k, N, p), delta=0.015)
            self.assertAlmostEqual(d, expected_duration(k, N, p), delta=0.05 * expected_duration(k, N, p))


if __name__ == "__main__":
    unittest.main()
