import unittest
from itertools import product

from tower_gap import minimum_gap


def exhaustive_gap(heights, k):
    """Independent reference for tiny nonempty inputs."""
    gaps = []
    for changes in product((-k, k), repeat=len(heights)):
        result = [h + change for h, change in zip(heights, changes)]
        if min(result) >= 0:
            gaps.append(max(result) - min(result))
    return min(gaps)


class TowerGapTests(unittest.TestCase):
    def test_example_and_input_preservation(self):
        heights = [11, 2, 7, 6]
        self.assertEqual(minimum_gap(heights, 3), 5)
        self.assertEqual(heights, [11, 2, 7, 6])

    def test_empty_and_single(self):
        self.assertEqual(minimum_gap([], 1), 0)
        self.assertEqual(minimum_gap([0], 2), 0)

    def test_all_must_grow(self):
        self.assertEqual(minimum_gap([0, 2, 2], 3), 2)

    def test_equal_after_adjustment(self):
        self.assertEqual(minimum_gap([0, 4, 4], 2), 0)

    def test_invalid_values(self):
        for heights, k in [([-1], 1), ([1], 0), ([1, 2], -1)]:
            with self.assertRaises(ValueError):
                minimum_gap(heights, k)

    def test_against_exhaustive_search(self):
        for size in range(1, 5):
            for heights in product(range(5), repeat=size):
                for k in range(1, 4):
                    self.assertEqual(minimum_gap(heights, k),
                                     exhaustive_gap(heights, k), (heights, k))


if __name__ == "__main__":
    unittest.main()
