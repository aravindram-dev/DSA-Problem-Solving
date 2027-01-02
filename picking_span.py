"""Find the shortest stretch of shelves that fills a picking order."""

from collections import Counter
from collections.abc import Iterable, Sequence


def picking_span(shelves: Sequence[str], order: Iterable[str]) -> tuple[int, int] | None:
    """Return the earliest shortest half-open interval covering all requested units."""
    remaining = Counter(order)
    missing = sum(remaining.values())
    if missing == 0:
        return (0, 0)

    left = 0
    best = None
    for stop, item in enumerate(shelves, start=1):
        if item in remaining:
            if remaining[item] > 0:
                missing -= 1
            remaining[item] -= 1

        while missing == 0:
            if best is None or stop - left < best[1] - best[0]:
                best = (left, stop)
            outgoing = shelves[left]
            left += 1
            if outgoing in remaining:
                remaining[outgoing] += 1
                if remaining[outgoing] > 0:
                    missing += 1
    return best


if __name__ == "__main__":
    print(picking_span("AXBCAAB", "AAB"))
