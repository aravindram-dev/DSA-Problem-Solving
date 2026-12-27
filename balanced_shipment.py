"""Find the longest contiguous run of stock changes with zero net change."""

from collections.abc import Iterable


def balanced_span(changes: Iterable[int]) -> tuple[int, int] | None:
    """Return the earliest longest nonempty zero-sum slice, or None."""
    first_seen = {0: 0}
    total = 0
    best = None
    best_length = 0

    for stop, change in enumerate(changes, start=1):
        total += change
        # A new total gives length zero and cannot become a winning span.
        start = first_seen.setdefault(total, stop)
        if stop - start > best_length:
            best = (start, stop)
            best_length = stop - start
    return best


if __name__ == "__main__":
    log = [4, 2, -2, 3, -3, 1]
    print(balanced_span(log))
