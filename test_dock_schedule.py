import unittest
from itertools import combinations, product

from dock_schedule import assign_docks


class DockScheduleTests(unittest.TestCase):
    def test_input_order_and_no_mutation(self):
        bookings = [(6, 9), (1, 5), (3, 6), (5, 8)]
        original = bookings.copy()
        self.assertEqual(assign_docks(bookings), [1, 0, 1, 0])
        self.assertEqual(bookings, original)

    def test_empty_and_touching(self):
        self.assertEqual(assign_docks([]), [])
        self.assertEqual(assign_docks([(0, 1), (1, 2), (2, 3)]), [0, 0, 0])

    def test_same_start_and_end(self):
        self.assertEqual(assign_docks([(1, 4), (1, 4), (4, 6)]), [0, 1, 0])

    def test_invalid_duration(self):
        for booking in [(2, 2), (3, 1)]:
            with self.assertRaises(ValueError):
                assign_docks([(0, 1), booking])

    def test_all_small_schedules(self):
        intervals = list(combinations(range(4), 2))
        for size in range(1, 6):
            for bookings in product(intervals, repeat=size):
                docks = assign_docks(bookings)
                self.assertEqual(len(docks), size)
                # Occupancy can only increase when a booking starts.
                peak = 0
                for time, _ in bookings:
                    active = [dock for (start, end), dock in zip(bookings, docks)
                              if start <= time < end]
                    self.assertEqual(len(active), len(set(active)), bookings)
                    peak = max(peak, len(active))
                self.assertEqual(set(docks), set(range(peak)), bookings)


if __name__ == "__main__":
    unittest.main()
