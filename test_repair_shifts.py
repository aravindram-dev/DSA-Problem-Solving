import unittest
from itertools import product

from repair_shifts import best_recovery


def brute_force(gains):
    """Try every subset and discard any containing adjacent shifts."""
    best = 0
    for mask in range(1 << len(gains)):
        if mask & (mask >> 1):
            continue
        total = sum(gain for i, gain in enumerate(gains) if mask & (1 << i))
        best = max(best, total)
    return best


class RepairShiftTests(unittest.TestCase):
    def test_skipping_largest_gain_can_help(self):
        self.assertEqual(best_recovery([6, 10, 6, -2, 5]), 17)

    def test_no_profitable_shift(self):
        for gains in ([], [-3], [-2, 0, -9]):
            self.assertEqual(best_recovery(gains), 0)

    def test_single_and_adjacent_shifts(self):
        self.assertEqual(best_recovery([7]), 7)
        self.assertEqual(best_recovery([7, 8]), 8)
        self.assertEqual(best_recovery([8, 8]), 8)

    def test_one_pass_input(self):
        self.assertEqual(best_recovery(3 for _ in range(10_001)), 15_003)

    def test_against_every_subset(self):
        for size in range(8):
            for gains in product((-2, 0, 3, 5), repeat=size):
                self.assertEqual(best_recovery(gains), brute_force(gains), gains)


if __name__ == "__main__":
    unittest.main()
