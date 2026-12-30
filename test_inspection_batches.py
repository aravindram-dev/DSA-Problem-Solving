import unittest
from itertools import product

from inspection_batches import inspection_batches


class InspectionBatchTests(unittest.TestCase):
    def test_example_with_one_pass_input(self):
        labels = [8, 2, 8, 5, 2, 8, 7]
        self.assertEqual(inspection_batches(iter(labels)), [[0, 1, 6], [2, 4], [5, 3]])

    def test_empty(self):
        self.assertEqual(inspection_batches([]), [])

    def test_identical_and_distinct(self):
        self.assertEqual(inspection_batches([5] * 3), [[0], [1], [2]])
        self.assertEqual(inspection_batches([-4, 0, 7]), [[0, 1, 2]])

    def test_many_singletons_share_the_work(self):
        batches = inspection_batches([9, 9, 9, 1, 2, 3, 4, 5, 6])
        self.assertEqual(list(map(len, batches)), [3, 3, 3])

    def test_every_short_three_label_queue(self):
        for size in range(1, 9):
            for labels in product((-1, 0, 1), repeat=size):
                batches = inspection_batches(labels)
                # Every copy of a repeated label needs a separate batch.
                lower_bound = max(labels.count(label) for label in set(labels))
                self.assertEqual(len(batches), lower_bound, labels)
                indices = sorted(i for batch in batches for i in batch)
                self.assertEqual(indices, list(range(size)), labels)
                sizes = list(map(len, batches))
                self.assertLessEqual(max(sizes) - min(sizes), 1, labels)
                for batch in batches:
                    self.assertEqual(len({labels[i] for i in batch}), len(batch), labels)


if __name__ == "__main__":
    unittest.main()
