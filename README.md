# DSA Problem Solving

Python practice for understanding how an algorithm works, why it is correct and how to test its limits.

## Practice index

| Exercise | Technique | Time | Extra space |
| --- | --- | --- | --- |
| [Balance tower heights](#balance-tower-heights) | Sort and scan | O(n log n) | O(n) |
| [Next taller tower](#next-taller-tower) | Monotonic stack | O(n) | O(n) |
| [Tallest tower in each window](#tallest-tower-in-each-window) | Monotonic deque | O(n) | O(k) |
| [Sort arriving crates](#sort-arriving-crates) | Sorting and greedy partitioning | O(n log n) | O(n) |
| [Longest balanced shipment](#longest-balanced-shipment) | Prefix sums and a hash map | O(n) average | O(n) |
| [Minimum truck capacity](#minimum-truck-capacity) | Binary search and greedy packing | O(n log(S + 1)) | O(1) |
| [Nearest loading dock](#nearest-loading-dock) | Multi-source breadth-first search | O(R × C) | O(R × C) |
| [Balanced inspection batches](#balanced-inspection-batches) | Hash grouping and round-robin distribution | O(n) average | O(n) |
| [Repair shifts](#repair-shifts) | Dynamic programming | O(n) | O(1) |
| [Loading dock schedule](#loading-dock-schedule) | Greedy scheduling with a min-heap | O(n log n) | O(n) |
| [Shortest picking span](#shortest-picking-span) | Sliding window and frequency counts | O(n + m) average | O(k) |

## Shortest picking span

Each shelf holds one item. Find the shortest consecutive stretch of shelves that fills an order, including repeated items. Return the earliest start and exclusive stop so the result works as a Python slice.

[Python solution](picking_span.py) · [Tests](test_picking_span.py)

Run `python picking_span.py` for shelves `AXBCAAB` and order `AAB`. You need two copies of A and one B in any order.

| Slice | Items | What happens |
| --- | --- | --- |
| `[0:5]` | AXBCA | The first complete window contains five items. |
| `[2:6]` | BCAA | The A at index 5 lets us drop the first A and skip X. |
| `[4:7]` | AAB | Three items fill the order, so the answer is `(4, 7)`. |

### How do we know when to shrink?

Keep a count for each requested label. A positive count means more units are needed, zero means exactly enough, and a negative count means there are extras. Track the total number of missing units separately. Removing an extra A leaves the order complete. Removing a required A makes the missing total positive.

Expand the right edge until the order is complete. Record the window and move the left edge forward until an item is missing. A discarded start already produced a valid window, and extending it later could only make it longer. Updating the answer only for strictly shorter windows preserves the earliest tie.

An empty order returns `(0, 0)`. Insufficient stock returns `None`. For shelves `AAABAA` and order `AAB`, several windows tie at length three, so the earliest result is `(1, 4)`.

Both edges move forward at most n times for n shelves. Counting m requested units and scanning the shelves takes O(n + m) average time. Storing only the k distinct requested labels takes O(k) extra space.

## Loading dock schedule

Assign each truck a dock for its entire booking using the fewest docks possible. A booking `(start, end)` releases its dock exactly at `end`. Return one dock ID per truck in the original input order.

[Python solution](dock_schedule.py) · [Tests](test_dock_schedule.py)

Run `python dock_schedule.py` with the built-in example `[(6, 9), (1, 5), (3, 6), (5, 8)]`. The trucks arrive in a different order from the input.

| Input index | Booking | Dock | Decision |
| --- | --- | --- | --- |
| 1 | (1, 5) | 0 | Open the first dock. |
| 2 | (3, 6) | 1 | Dock 0 is still busy. |
| 3 | (5, 8) | 0 | Dock 0 just became free. |
| 0 | (6, 9) | 1 | Dock 1 just became free. |

The result is `[1, 0, 1, 0]`. At time 3 both of the first two arrivals need service, so one dock cannot suffice.

### Why is the earliest release enough?

Process trucks by start time. A min-heap keeps the earliest release at the top. If that dock is free, reuse it and replace its release time. If even that dock is busy, every existing dock has a truck present at this arrival. Opening another dock is unavoidable. This proves the final count is minimal.

An empty schedule returns `[]`. Identical bookings need separate docks. Zero-length and reversed bookings raise `ValueError`. Equal start times follow input order, and equal release times favor the smaller dock ID.

Sorting n indices and updating the heap once per truck take O(n log n) time. The sorted indices use O(n) space and the heap holds one entry per dock. The tests independently check for collisions and compare the dock count with peak occupancy.

## Repair shifts

A warehouse crew can repair equipment during any shift, but must leave at least one shift between repairs. Each number gives the net minutes of production recovered by a repair. A negative number means the repair costs more time than it saves. What is the most time the crew can recover?

[Python solution](repair_shifts.py) · [Tests](test_repair_shifts.py)

Run `python repair_shifts.py` for gains `[6, 10, 6, -2, 5]`. Picking the largest gain first blocks both neighboring sixes. Instead, choose shifts 1, 3 and 5 to recover **17 minutes**.

| Shift | Gain | Skip this shift | Take this shift | Best so far |
| --- | ---: | ---: | ---: | ---: |
| 1 | 6 | 0 | 6 | 6 |
| 2 | 10 | 6 | 10 | 10 |
| 3 | 6 | 10 | 12 | 12 |
| 4 | −2 | 12 | 8 | 12 |
| 5 | 5 | 12 | 17 | 17 |

### Why two running totals suffice

Every valid plan either skips the current shift or takes it. Skipping preserves the best total through the previous shift. Taking it adds the current gain to the best total from two shifts back, leaving the required gap. The larger of these two totals is optimal because the cases cover every valid plan.

Start both totals at zero because the crew can skip every repair. Empty input and all-negative gains therefore return zero. Adjacent equal gains count only once when they are the only two shifts.

The function reads n gains once in O(n) time and uses O(1) extra space. The tests check all 21,845 sequences of length zero through seven over `[-2, 0, 3, 5]` by enumerating subsets independently.

## Balanced inspection batches

An inspector can check only one crate of each label per batch. Use the fewest batches possible and keep their sizes within one crate of each other. Crates may be reordered. Return zero-based indices so two crates with the same label remain distinguishable.

[Python solution](inspection_batches.py) · [Tests](test_inspection_batches.py)

Run `python inspection_batches.py` for labels `[8, 2, 8, 5, 2, 8, 7]`. Label 8 appears three times, so even the best plan needs at least three batches.

| Batch | Crate indices | Labels |
| --- | --- | --- |
| 1 | 0, 1, 6 | 8, 2, 7 |
| 2 | 2, 4 | 8, 2 |
| 3 | 5, 3 | 8, 5 |

### Why keep the cursor moving?

Group indices by label in order of first appearance. Create as many batches as the largest group has crates. Deal the indices around the batches in a circle, finishing one group before starting the next.

No group lasts longer than one lap, so no batch receives the same label twice. This reaches the lower bound. After dealing the two crates labeled 2 to batches 1 and 2, continue with batch 3 for label 5. Restarting at batch 1 for every new label would pile the singletons into that batch. With continuous rotation, each full lap adds one crate to every batch and the final partial lap adds at most one more.

Empty input gives `[]`. All distinct labels fit in one batch. Identical labels need a batch per crate. Grouping and dealing n indices take O(n) average time with dictionary lookups and O(n) extra space.

## Nearest loading dock

A warehouse worker can move one square up, down, left or right per step. Given a rectangular map with docks (`D`), open aisles (`.`) and walls (`#`), find the fewest steps from every aisle to any dock.

[Python solution](dock_distances.py) · [Tests](test_dock_distances.py)

Run `python dock_distances.py` to see the distance map.

| Warehouse row | Distances |
| --- | --- |
| `D#..` | `[0, None, 3, 4]` |
| `.#.#` | `[1, None, 2, None]` |
| `...D` | `[2, 2, 1, 0]` |

The top-right aisle is directly above a dock, but a wall blocks the way. Walk left, down twice and right to reach that dock in four steps.

### Why start from every dock?

Moving through an aisle works in either direction. Put every dock in one queue at distance zero. Breadth-first search processes all cells at distance one before distance two, and so on. The first visit therefore gives the shortest distance from any dock. Mark each cell when it enters the queue so equally close docks cannot enqueue it twice.

Walls and unreachable aisles both return `None`. Without docks, every entry is `None`. An empty map returns `[]`. Uneven rows and unknown symbols raise `ValueError`.

For R rows and C columns of positive width, scanning the grid and checking at most four neighbors per visited cell takes O(R × C) time. The queue can hold O(R × C) cells. The tests compare all 729 possible two-by-three maps against an independent method that repeatedly improves distances along neighboring pairs.

## Minimum truck capacity

A truck collects crates in queue order. Each trip takes a consecutive group of whole crates. What is the smallest capacity that clears the queue in at most the allowed number of trips?

[Python solution](truck_capacity.py) · [Tests](test_truck_capacity.py)

Run `python truck_capacity.py` for weights `[4, 3, 5, 2, 2]` and two trips. The total is 16, so the truck must carry at least 8. The order forces a slightly higher capacity.

| Capacity | Greedy loads | Trips |
| --- | --- | --- |
| 8 | `[4, 3]` then `[5, 2]` then `[2]` | 3 |
| 9 | `[4, 3]` then `[5, 2, 2]` | 2 |

### Why search capacities?

At a fixed capacity, fill each trip until the next crate would overflow. This takes the longest possible first group. Moving extra crates from later trips into that group can only lighten those later trips. Repeating the argument on the remaining queue shows that greedy packing uses the fewest trips.

Every plan that works at 9 also works at any larger capacity. Binary search keeps the smallest feasible capacity between two bounds. Start at the larger of the heaviest crate and the rounded-up average load, with the total weight as the upper bound. A failed trial rules out every smaller capacity too. A successful trial remains a candidate.

For n crates with total weight S, each trial takes O(n) time and the search takes O(n log(S + 1)) time overall with O(1) extra space. An empty queue needs zero capacity. One trip needs the entire total. With at least one trip per crate, the heaviest crate sets the answer. Nonpositive weights or trip limits raise `ValueError`.

## Longest balanced shipment

A warehouse records incoming crates as positive numbers and outgoing crates as negative numbers. Find the longest consecutive stretch that leaves stock unchanged. Return its start and exclusive stop so the caller can slice the log. Break ties by choosing the earliest start. Return `None` if no nonempty stretch balances.

[Python solution](balanced_shipment.py) · [Tests](test_balanced_shipment.py)

Run `python balanced_shipment.py` for the log `[4, 2, -2, 3, -3, 1]`.

| Entries processed | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Running total | 0 | 4 | 6 | 4 | 7 | 4 | 5 |

The total is 4 after one, three and five entries. From the first occurrence to the last, the net change is 4 − 4 = 0. The answer is `(1, 5)`, covering `[2, -2, 3, -3]`.

### Why keep the first occurrence?

For any stop, subtract the running total at the start to get the net change. Equal totals give zero. The earliest matching start gives the longest stretch ending at that stop. Overwriting position 1 with position 3 would lose the four-entry answer. Start with total zero at position zero to cover stretches beginning at the first entry.

The scan visits stops in increasing order. Updating only for a strictly longer stretch preserves the earliest start on ties. An empty log returns `None`, while `[0]` returns `(0, 1)`. The dictionary stores at most n + 1 totals, giving O(n) extra space and O(n) average time.

## Sort arriving crates

Crates with distinct integer labels arrive in a known order. Each new crate can go at either end of any lane, like a double-ended queue (deque). Crates stay put once placed. How few lanes can you use if joining the finished lanes end to end must produce increasing labels?

[Python solution](crate_lanes.py) · [Tests](test_crate_lanes.py)

Run `python crate_lanes.py`. For arrivals `[40, 10, 60, 30, 20, 50]`, the answer is **3**.

| Label in sorted order | 10 | 20 | 30 | 40 | 50 | 60 |
| --- | --- | --- | --- | --- | --- | --- |
| Arrival index | 1 | 4 | 3 | 0 | 5 | 2 |

Each lane must contain a contiguous slice of the sorted labels. Look at the first three labels. Crate 20 arrives after both 10 and 30, so it would need to slide between them. That is impossible in one lane. Cut before 30. The remaining indices `3, 0, 5, 2` also contain a peak, so cut again before 60. One arrangement is `[10, 20]`, `[30, 40, 50]`, `[60]`.

### Why the greedy cut works

In a single lane, the earliest arrival anchors the middle. Smaller labels must arrive in descending order and go to the front. Larger labels must arrive in ascending order and go to the back. So when read by increasing label, arrival indices can fall and then rise, but can never rise and then fall. Either side may be empty.

At the first rise followed by a fall, close the lane just before the falling entry. This takes the longest valid prefix. Any shorter first lane can be extended to this point by trimming or removing later lanes. A slice of a valid lane remains valid, so this cannot increase the number of lanes. Repeat on the remainder.

Sorting indices takes O(n log n) time and O(n) space. The scan takes O(n) time. Empty input needs zero lanes. A single crate or an already sorted row needs one. Duplicate labels raise `ValueError`.

## Tallest tower in each window

A camera sees **k consecutive towers** and moves one position right at a time. Return the zero-based position of the tallest tower in each view. If several tie, choose the leftmost one. Positions refer to the original row.

[Python solution](window_peaks.py) · [Tests](test_window_peaks.py)

Run `python window_peaks.py` with heights `[4, 7, 7, 3, 6, 8]` and `k = 3`.

| Visible positions | Heights | Winning position |
| --- | --- | --- |
| 0–2 | 4, 7, 7 | 1 |
| 1–3 | 7, 7, 3 | 1 |
| 2–4 | 7, 3, 6 | 2 |
| 3–5 | 3, 6, 8 | 5 |

### Why use a deque?

A deque lets us remove candidates at either end. Keep indices in increasing order with their heights in non-increasing order.

1. Remove expired positions from the front.
2. Remove strictly shorter towers from the back. The new tower is taller and stays in view longer, so those positions can never win again.
3. Append the new position. Once the view is full, the front holds the answer.

The two 7s show why the comparison is strict. Position 1 wins while both are visible. Position 2 takes over when position 1 expires. Using `<=` instead of `<` would discard the earlier tie.

Each position enters once and leaves at most once, giving O(n) time and O(k) working space, excluding the output. A width of 1 returns every position. A width equal to the row length returns one winner. Empty rows and widths outside 1 through n raise `ValueError`.

## Next taller tower

For each tower, how many positions to the right is the first **strictly taller** tower? Return zero if none exists. Keep the original order because distance matters.

[Python solution](next_taller.py) · [Tests](test_next_taller.py)

Run `python next_taller.py` with the built-in example.

| Position | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- |
| Height | 6 | 3 | 3 | 5 | 8 | 2 |
| Distance | 4 | 2 | 1 | 1 | 0 | 0 |

Keep a stack of positions still waiting for a taller tower. At position 2, the second 3 leaves the first 3 waiting. At position 3, height 5 answers both of them. The distances are 3 − 2 = 1 and 3 − 1 = 2. Height 6 stays on the stack until height 8 arrives.

The stack heights never increase from bottom to top. When a new tower arrives, every shorter waiting tower is therefore at the top of the stack or directly beneath another shorter one. Pop them all. Each popped position gets its first taller neighbor because an earlier taller tower would already have removed it.

Each position enters the stack once and leaves at most once. That bounds the total work by O(n), even with a nested loop. A descending input keeps all n positions on the stack, so extra space is O(n). Empty input returns an empty list. Equal or descending heights give only zeros.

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
