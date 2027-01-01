"""Assign the fewest loading docks to a collection of truck bookings."""

from collections.abc import Sequence
from heapq import heappush, heapreplace


def assign_docks(bookings: Sequence[tuple[int, int]]) -> list[int]:
    """Return one zero-based dock ID per half-open booking, in input order."""
    assignments = [0] * len(bookings)
    # One entry per dock, ordered by its next available time and then ID.
    available: list[tuple[int, int]] = []
    for index in sorted(range(len(bookings)), key=lambda i: bookings[i][0]):
        start, end = bookings[index]
        if end <= start:
            raise ValueError("each booking must end after it starts")
        if available and available[0][0] <= start:
            dock = available[0][1]
            heapreplace(available, (end, dock))
        else:
            dock = len(available)
            heappush(available, (end, dock))
        assignments[index] = dock
    return assignments


if __name__ == "__main__":
    print(assign_docks([(6, 9), (1, 5), (3, 6), (5, 8)]))
