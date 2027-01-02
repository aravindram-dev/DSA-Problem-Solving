import unittest
from collections import Counter
from itertools import product

from picking_span import picking_span


def shortest_by_enumeration(shelves, order):
    needed = Counter(order)
    for width in range(len(shelves) + 1):
        for start in range(len(shelves) - width + 1):
            if Counter(shelves[start:start + width]) >= needed:
                return start, start + width
    return None


class PickingSpanTests(unittest.TestCase):
    def test_later_shorter_span(self):
        self.assertEqual(picking_span("AXBCAAB", "AAB"), (4, 7))

    def test_surplus_and_ties(self):
        self.assertEqual(picking_span("AAABAA", "AAB"), (1, 4))

    def test_empty_and_impossible_orders(self):
        self.assertEqual(picking_span("ABC", ""), (0, 0))
        self.assertIsNone(picking_span("", "A"))
        self.assertIsNone(picking_span("ABC", "AAC"))

    def test_whole_labels_and_one_pass_order(self):
        shelves = ["red pen", "pad", "blue pen", "pad"]
        self.assertEqual(picking_span(shelves, iter(["pad", "blue pen"])), (1, 3))

    def test_all_small_aisles(self):
        for size in range(6):
            for shelves in product("ABX", repeat=size):
                for length in range(4):
                    for order in product("AB", repeat=length):
                        self.assertEqual(picking_span(shelves, order),
                                         shortest_by_enumeration(shelves, order),
                                         (shelves, order))


if __name__ == "__main__":
    unittest.main()
