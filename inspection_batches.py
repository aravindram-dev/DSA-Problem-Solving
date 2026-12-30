"""Split crates into the fewest balanced batches with distinct labels."""

from collections.abc import Iterable


def inspection_batches(labels: Iterable[int]) -> list[list[int]]:
    """Return zero-based crate indices grouped into batches of nearly equal size."""
    positions: dict[int, list[int]] = {}
    for index, label in enumerate(labels):
        positions.setdefault(label, []).append(index)

    count = max(map(len, positions.values()), default=0)
    batches: list[list[int]] = [[] for _ in range(count)]
    cursor = 0
    for group in positions.values():
        for index in group:
            batches[cursor].append(index)
            # Keep rotating across label boundaries to balance the workload.
            cursor = (cursor + 1) % count
    return batches


if __name__ == "__main__":
    labels = [8, 2, 8, 5, 2, 8, 7]
    for batch in inspection_batches(labels):
        print(batch, "->", [labels[i] for i in batch])
