# DSA Problem Solving

Python practice for understanding how an algorithm works, why it is correct and how to test its limits.

## Practice index

| Exercise | Technique | Time | Extra space |
| --- | --- | --- | --- |
| [Balance tower heights](#balance-tower-heights) | Sort and scan | O(n log n) | O(n) |

## Balance tower heights

Each tower must grow or shrink by exactly the same positive amount `k`. Final heights must stay nonnegative. How small can the gap between the highest and lowest tower become?

[Python solution](tower_gap.py) · [Tests](test_tower_gap.py)

Try `python tower_gap.py`. With heights `[2, 6, 7, 11]` and `k = 3`, the answer is **5**.

| Towers raised in sorted order | Resulting heights | Gap |
| --- | --- | --- |
| First one | 5, 3, 4, 8 | 5 |
| First two | 5, 9, 4, 8 | 5 |
| First three | 5, 9, 10, 8 | 5 |
| All four | 5, 9, 10, 14 | 9 |

Lowering all four would turn 2 into −1, so that choice is invalid.

### Why a single split works

Suppose two heights satisfy `a <= b` and we lower the shorter tower while raising the taller one. The results span `[a-k, b+k]`. Reverse the choices and both new heights, `a+k` and `b-k`, stay inside that interval. They also remain nonnegative. Repeating this swap places every raise before every decrease in sorted order without increasing the gap.

Start with the original gap because raising every tower preserves it. For each split, skip the case if the smallest tower on the right would go below zero. Each side stays sorted, so only its first and last elements can set the new minimum or maximum.

Sorting a copy preserves the input and costs O(n log n) time and O(n) space. The scan takes O(n) time and constant additional space.

### Edge cases

Empty and single-tower inputs return zero. A tower may shrink to exactly zero. If every height is less than `k`, all towers must grow. The tests also compare the algorithm against every possible choice of signs for small arrays.

## Running the exercises

Use Python 3.10 or newer. From the repository root, run all checks with `python -m unittest discover -v`. No third-party packages are required.

The explanations, Python implementations and tests are created with AI assistance. These are study materials, not records of submissions or challenge results.
