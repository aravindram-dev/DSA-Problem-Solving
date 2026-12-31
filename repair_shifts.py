"""Maximize recovered production time with a cooldown between repairs."""

from collections.abc import Iterable


def best_recovery(gains: Iterable[int]) -> int:
    """Return the largest sum of nonadjacent gains, allowing an empty choice."""
    two_back = previous = 0
    for gain in gains:
        # Taking this shift rules out the preceding one.
        current = max(previous, two_back + gain)
        two_back, previous = previous, current
    return previous


if __name__ == "__main__":
    print(best_recovery([6, 10, 6, -2, 5]))
