"""Find the distance to the first strictly taller tower on the right."""

from collections.abc import Sequence


def next_taller_distances(heights: Sequence[int]) -> list[int]:
    """Return zero for each position without a taller successor."""
    distances = [0] * len(heights)
    waiting: list[int] = []
    for index, height in enumerate(heights):
        # Equal heights must keep waiting for a strictly taller tower.
        while waiting and heights[waiting[-1]] < height:
            earlier = waiting.pop()
            distances[earlier] = index - earlier
        waiting.append(index)
    return distances


if __name__ == "__main__":
    print(next_taller_distances([6, 3, 3, 5, 8, 2]))
