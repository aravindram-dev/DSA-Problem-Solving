"""Minimize the number of end-loaded lanes needed for sorted output."""

from collections.abc import Sequence


def minimum_lanes(labels: Sequence[int]) -> int:
    """Return the fewest lanes for distinct integer labels in arrival order."""
    if not labels:
        return 0

    order = sorted(range(len(labels)), key=labels.__getitem__)
    lanes = 1
    rising = False
    previous = order[0]
    for i in range(1, len(order)):
        current = order[i]
        if labels[current] == labels[previous]:
            raise ValueError("crate labels must be distinct")
        if current > previous:
            rising = True
        elif rising:
            # The current crate starts a new lane. Ignore the crossing edge.
            lanes += 1
            rising = False
        previous = current
    return lanes


if __name__ == "__main__":
    print(minimum_lanes([40, 10, 60, 30, 20, 50]))
