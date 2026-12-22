import unittest
from itertools import product

from window_peaks import tallest_positions


class WindowPeakTests(unittest.TestCase):
    def test_tie_expires(self):
        row = [4, 7, 7, 3, 6, 8]
        self.assertEqual(tallest_positions(row, 3), [1, 1, 2, 5])
        self.assertEqual(row, [4, 7, 7, 3, 6, 8])

    def test_all_equal(self):
        self.assertEqual(tallest_positions([2, 2, 2, 2], 2), [0, 1, 2])

    def test_boundary_widths(self):
        self.assertEqual(tallest_positions([2, 9, 9], 1), [0, 1, 2])
        self.assertEqual(tallest_positions([2, 9, 9], 3), [1])

    def test_invalid_windows(self):
        for row, width in [([], 1), ([4], -1), ([4], 0), ([4], 2)]:
            with self.subTest(row=row, width=width), self.assertRaises(ValueError):
                tallest_positions(row, width)

    def test_every_width_against_direct_scan(self):
        for size in range(1, 8):
            for row in product(range(3), repeat=size):
                for width in range(1, size + 1):
                    expected = [
                        max(range(i, i + width), key=row.__getitem__)
                        for i in range(size - width + 1)
                    ]
                    self.assertEqual(tallest_positions(row, width), expected, (row, width))


if __name__ == "__main__":
    unittest.main()
