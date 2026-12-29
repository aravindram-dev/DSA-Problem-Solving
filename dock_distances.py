"""Map each warehouse aisle to its walking distance from the nearest dock."""

from collections import deque
from collections.abc import Sequence


def dock_distances(layout: Sequence[str]) -> list[list[int | None]]:
    """Return shortest four-way distances. Walls and unreachable cells get None."""
    if not layout:
        return []
    height, width = len(layout), len(layout[0])
    distances: list[list[int | None]] = []
    queue = deque()

    for r, row in enumerate(layout):
        if len(row) != width:
            raise ValueError("all rows must have the same width")
        distances.append([None] * width)
        for c, cell in enumerate(row):
            if cell == "D":
                distances[r][c] = 0
                queue.append((r, c, 0))
            elif cell not in ".#":
                raise ValueError(f"unknown cell at ({r}, {c})")

    # All docks enter the queue before any distance-one cell.
    while queue:
        r, c, steps = queue.popleft()
        for i, j in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
            if not (0 <= i < height and 0 <= j < width):
                continue
            if layout[i][j] == "#" or distances[i][j] is not None:
                continue
            distances[i][j] = steps + 1
            queue.append((i, j, steps + 1))
    return distances


if __name__ == "__main__":
    for row in dock_distances(["D#..", ".#.#", "...D"]):
        print(row)
