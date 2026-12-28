"""Find the smallest truck capacity for a fixed number of ordered trips."""

from collections.abc import Sequence


def minimum_capacity(weights: Sequence[int], trips: int) -> int:
    """Carry positive integer loads in order, using at most trips journeys."""
    if trips < 1:
        raise ValueError("trips must be positive")
    if any(weight <= 0 for weight in weights):
        raise ValueError("weights must be positive")
    if not weights:
        return 0

    total = sum(weights)
    low = max(max(weights), (total + trips - 1) // trips)
    high = total
    while low < high:
        capacity = (low + high) // 2
        used = 1
        load = 0
        for weight in weights:
            if load + weight > capacity:
                used += 1
                if used > trips:
                    break
                load = 0
            load += weight

        if used > trips:
            low = capacity + 1
        else:
            high = capacity
    return low


if __name__ == "__main__":
    print(minimum_capacity([4, 3, 5, 2, 2], 2))
