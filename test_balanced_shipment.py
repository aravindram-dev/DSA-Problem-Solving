import unittest
from itertools import product

from balanced_shipment import balanced_span


def direct_search(log):
    """Try longer slices first, then earlier starts."""
    for length in range(len(log), 0, -1):
        for start in range(len(log) - length + 1):
            if sum(log[start:start + length]) == 0:
                return start, start + length
    return None


class BalancedShipmentTests(unittest.TestCase):
    def test_repeated_total(self):
        self.assertEqual(balanced_span([4, 2, -2, 3, -3, 1]), (1, 5))

    def test_full_log_from_iterator(self):
        self.assertEqual(balanced_span(iter([3, -1, -2])), (0, 3))

    def test_earliest_tie(self):
        self.assertEqual(balanced_span([1, -1, 9, 2, -2]), (0, 2))

    def test_no_match_and_single_zero(self):
        self.assertIsNone(balanced_span([]))
        self.assertIsNone(balanced_span([3, -1, 2]))
        self.assertEqual(balanced_span([0]), (0, 1))

    def test_against_direct_search(self):
        for size in range(9):
            for log in product((-1, 0, 1), repeat=size):
                self.assertEqual(balanced_span(log), direct_search(log), log)


if __name__ == "__main__":
    unittest.main()
