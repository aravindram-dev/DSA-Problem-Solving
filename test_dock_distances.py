import unittest
from itertools import product

from dock_distances import dock_distances


def reference(layout):
    """Repeatedly relax horizontal and vertical edges until no distance improves."""
    costs = {(r, c): 0 if cell == "D" else float("inf")
             for r, row in enumerate(layout)
             for c, cell in enumerate(row) if cell != "#"}
    changed = True
    while changed:
        changed = False
        for r, c in costs:
            for other in ((r + 1, c), (r, c + 1)):
                if other not in costs:
                    continue
                a, b = costs[r, c], costs[other]
                if a > b + 1:
                    costs[r, c] = b + 1
                    changed = True
                elif b > a + 1:
                    costs[other] = a + 1
                    changed = True
    return {pos: cost for pos, cost in costs.items() if cost != float("inf")}


class DockDistanceTests(unittest.TestCase):
    def test_detour_and_competing_docks(self):
        self.assertEqual(dock_distances(["D#..", ".#.#", "...D"]), [
            [0, None, 3, 4],
            [1, None, 2, None],
            [2, 2, 1, 0],
        ])

    def test_tie(self):
        self.assertEqual(dock_distances(["D...D"]), [[0, 1, 2, 1, 0]])

    def test_diagonal_is_unreachable(self):
        self.assertEqual(dock_distances(["D#", "#."]), [[0, None], [None, None]])

    def test_empty_or_no_dock(self):
        self.assertEqual(dock_distances([]), [])
        self.assertEqual(dock_distances(["", ""]), [[], []])
        self.assertEqual(dock_distances(["..."]), [[None] * 3])

    def test_invalid_map(self):
        for layout in (["D.", "."], ["D?"]):
            with self.assertRaises(ValueError):
                dock_distances(layout)

    def test_every_two_by_three_layout(self):
        for cells in product(".#D", repeat=6):
            layout = ["".join(cells[:3]), "".join(cells[3:])]
            costs = reference(layout)
            expected = [[costs.get((r, c)) for c in range(3)] for r in range(2)]
            self.assertEqual(dock_distances(layout), expected, layout)


if __name__ == "__main__":
    unittest.main()
