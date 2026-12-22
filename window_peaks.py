"""Locate the leftmost maximum in each fixed-width window."""

from collections import deque
from collections.abc import Sequence


def tallest_positions(heights: Sequence[int], k: int) -> list[int]:
    """Return absolute indices of the earliest tallest towers in each view."""
    if not 1 <= k <= len(heights):
        raise ValueError("window width must be between 1 and the row length")

    candidates: deque[int] = deque()
    winners = []
    for right, height in enumerate(heights):
        left = right - k + 1
        while candidates and candidates[0] < left:
            candidates.popleft()
        # Keep equal heights so the earlier position wins until it expires.
        while candidates and heights[candidates[-1]] < height:
            candidates.pop()
        candidates.append(right)
        if left >= 0:
            winners.append(candidates[0])
    return winners


if __name__ == "__main__":
    print(tallest_positions([4, 7, 7, 3, 6, 8], 3))
