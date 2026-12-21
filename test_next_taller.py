import unittest
from itertools import product

from next_taller import next_taller_distances


def direct_scan(heights):
    result = []
    for i, height in enumerate(heights):
        for j in range(i + 1, len(heights)):
            if heights[j] > height:
                result.append(j - i)
                break
        else:
            result.append(0)
    return result


class NextTallerTests(unittest.TestCase):
    def test_example_preserves_order(self):
        heights = [6, 3, 3, 5, 8, 2]
        self.assertEqual(next_taller_distances(heights), [4, 2, 1, 1, 0, 0])
        self.assertEqual(heights, [6, 3, 3, 5, 8, 2])

    def test_empty_and_single(self):
        self.assertEqual(next_taller_distances([]), [])
        self.assertEqual(next_taller_distances([0]), [0])

    def test_equal_and_descending(self):
        self.assertEqual(next_taller_distances([5, 5, 4, 2]), [0, 0, 0, 0])

    def test_first_taller_wins(self):
        self.assertEqual(next_taller_distances([1, 2, 9]), [1, 1, 0])

    def test_against_direct_scan(self):
        for length in range(8):
            for heights in product(range(3), repeat=length):
                self.assertEqual(next_taller_distances(heights), direct_scan(heights), heights)


if __name__ == "__main__":
    unittest.main()
