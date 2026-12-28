import unittest
from itertools import combinations, product

from truck_capacity import minimum_capacity


def best_partition(weights, trips):
    """Try every set of cuts between consecutive loads."""
    best = sum(weights)
    for cuts in range(min(trips, len(weights))):
        for positions in combinations(range(1, len(weights)), cuts):
            bounds = (0, *positions, len(weights))
            peak = max(sum(weights[a:b]) for a, b in zip(bounds, bounds[1:]))
            best = min(best, peak)
    return best


class TruckCapacityTests(unittest.TestCase):
    def test_order_matters(self):
        self.assertEqual(minimum_capacity([4, 3, 5, 2, 2], 2), 9)
        self.assertEqual(minimum_capacity([5, 3, 4, 2, 2], 2), 8)

    def test_empty_and_extreme_trip_counts(self):
        self.assertEqual(minimum_capacity([], 1), 0)
        self.assertEqual(minimum_capacity([1, 5, 2], 1), 8)
        self.assertEqual(minimum_capacity([1, 5, 2], 10), 5)

    def test_large_exact_fit(self):
        weight = 10**20 + 1
        self.assertEqual(minimum_capacity([weight] * 4, 2), 2 * weight)

    def test_invalid_inputs(self):
        for weights, trips in [([], 0), ([1], -1), ([0], 2), ([3, -1], 1)]:
            with self.assertRaises(ValueError):
                minimum_capacity(weights, trips)

    def test_against_all_partitions(self):
        for size in range(1, 7):
            for weights in product((1, 2, 4), repeat=size):
                for trips in range(1, size + 1):
                    self.assertEqual(minimum_capacity(weights, trips),
                                     best_partition(weights, trips),
                                     (weights, trips))


if __name__ == "__main__":
    unittest.main()
