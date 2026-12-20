"""Find the smallest spread after adjusting each tower exactly once."""

from collections.abc import Sequence


def minimum_gap(heights: Sequence[int], k: int) -> int:
    """Return the minimum gap for nonnegative integer heights and positive k."""
    if k <= 0:
        raise ValueError("k must be positive")
    ordered = sorted(heights)
    if ordered and ordered[0] < 0:
        raise ValueError("heights must be nonnegative")
    if len(ordered) < 2:
        return 0

    best = ordered[-1] - ordered[0]  # Raising every tower is always legal.
    for split in range(1, len(ordered)):
        # Raise the prefix and lower the suffix.
        if ordered[split] < k:
            continue
        low = min(ordered[0] + k, ordered[split] - k)
        high = max(ordered[split - 1] + k, ordered[-1] - k)
        best = min(best, high - low)
    return best


if __name__ == "__main__":
    print(minimum_gap([2, 6, 7, 11], 3))
