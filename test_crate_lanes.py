import unittest
from itertools import permutations

from crate_lanes import minimum_lanes


def reference(arrivals):
    """Try all sorted intervals by simulating end insertions, then use DP."""
    labels = sorted(arrivals)
    best = [0] + [len(labels)] * len(labels)
    for end in range(1, len(labels) + 1):
        for start in range(end):
            lane = []
            for crate in arrivals:
                if not labels[start] <= crate <= labels[end - 1]:
                    continue
                if not lane or crate > lane[-1]:
                    lane.append(crate)
                elif crate < lane[0]:
                    lane.insert(0, crate)
                else:
                    break
            else:
                best[end] = min(best[end], best[start] + 1)
    return best[-1]


class LaneTests(unittest.TestCase):
    def test_two_cuts(self):
        self.assertEqual(minimum_lanes([40, 10, 60, 30, 20, 50]), 3)

    def test_one_lane_both_ends(self):
        self.assertEqual(minimum_lanes([0, 4, -3, 7, -9]), 1)

    def test_empty_and_single(self):
        self.assertEqual(minimum_lanes([]), 0)
        self.assertEqual(minimum_lanes([42]), 1)

    def test_duplicate_labels(self):
        with self.assertRaises(ValueError):
            minimum_lanes([2, 8, 2])

    def test_every_order_through_seven_crates(self):
        for size in range(8):
            for order in permutations(range(size)):
                self.assertEqual(minimum_lanes(order), reference(order), order)


if __name__ == "__main__":
    unittest.main()
