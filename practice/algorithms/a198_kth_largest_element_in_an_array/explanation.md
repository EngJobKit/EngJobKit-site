## Understand the problem

Sorted from smallest to largest, the `k`-th largest value sits at index `n - k` (for n values). So
the task is "find the value that belongs at index `n - k` of the sorted array" without paying for a
full sort. Equal values each take their own position.

| `nums` | `k` | Answer | Why |
|---|---|---|---|
| `[7, 2, 9, 4, 1]` | 2 | 7 | sorted: 1 2 4 7 9; index 5 - 2 = 3 |
| `[5, 5, 3]` | 2 | 5 | duplicates count separately |
| `[8, 8, 8, 8]` | 3 | 8 | every position holds 8 |
| `[3, 1, 2]` | 3 | 1 | `k = n` asks for the minimum |
| `[-3]` | 1 | -3 | one value |

## Brute force

```python
def find_kth_largest(nums, k):
    return sorted(nums)[len(nums) - k]
```

**O(n log n)**. In Python this is hard to beat in practice, because `sorted` runs in C, and the
tests here accept it: no time limit can reject it without also rejecting correct Python heaps and
quickselects. Say it first, then say that sorting puts *every* value in order when only one
position matters, which is what the follow-up asks you to avoid.

A worse first answer is removing the maximum `k - 1` times:
`for _ in range(k - 1): nums.remove(max(nums))`. Each round scans the list, so it is **O(n·k)**, and
about O(n²) when `k` is near n/2. The large tests reject it.

## Better: a min-heap of size k

Walk through the values keeping the `k` largest seen so far in a **min**-heap. Its root is the
smallest of the kept values, so it is exactly the `k`-th largest so far, and it is the bar a new
value has to beat. After the last value, the root is the answer.

Example 1 with `k = 2`:

```tree
values: 7
caption: 7: fewer than k values, push
---
values: 2 7
highlight: 2
caption: 2: push. Full: the root 2 is the 2nd largest so far
---
values: 7 9
highlight: 7
caption: 9 beats 2: replace the root. The bar rises to 7
---
values: 7 9
highlight: 7
caption: 4 and 1 don't beat 7: ignored. The answer is the root, 7
```

```python
import heapq


def find_kth_largest(nums, k):
    heap = nums[:k]
    heapq.heapify(heap)  # the first k values, smallest on top
    for x in nums[k:]:
        if x > heap[0]:  # beats the k-th largest so far
            heapq.heapreplace(heap, x)
    return heap[0]
```

**O(n log k)** time and **O(k)** space. This is the answer most interviewers expect first, and the
only one that works on a stream. (`heapq.nlargest(k, nums)[-1]` does the same in one line.) See
[top k with a size-k heap](#/algo/learn/patterns/heaps-and-top-k).

## The key insight: quickselect

Quicksort's partition step picks a pivot and moves smaller values to its left and larger values to
its right. Afterwards the pivot sits at the index it would have in the sorted array. Quicksort then
sorts both sides; **quickselect** only continues on the side that contains index `n - k`, and stops
when the pivot lands on it.

Two details make it reliable:

- **A random pivot.** With a fixed pivot (say the last value), already-sorted input makes every
  split as lopsided as possible: n + (n - 1) + (n - 2) + ... = O(n²). A random pivot makes that
  vanishingly unlikely.
- **A three-way partition.** Split into *less than*, *equal to* and *greater than* the pivot (the
  "Dutch national flag" partition). The classic two-way partition puts all values equal to the
  pivot on one side, so an array of 20,000 equal values takes 20,000 passes. Three ways, the whole
  array is one equal block and the first pass finishes.

The partition keeps three pointers: everything left of `lt` is smaller than the pivot, `lt` up to
`i - 1` equals it, everything right of `gt` is larger, and `i` to `gt` is still unexamined. Here
is Example 2, `[4, 6, 6, 1, 6, 3, 2]` with `k = 4`, so the target index is 7 - 4 = 3. Suppose the
random pivot is 4:

```array
values: 4 6 6 1 6 3 2
pointers: lt=0 gt=6
caption: pivot 4: nothing examined yet (i starts at lt)
---
values: 2 4 3 1 6 6 6
pointers: lt=1 i=2 gt=4
highlight: 0 5 6
caption: smaller values were swapped behind lt, larger ones past gt
---
values: 2 3 1 4 6 6 6
pointers: lt=3 gt=3
highlight: 3
caption: done: the 4 block is index 3 to 3, and the target index 3 is in it
```

If the target had been left of `lt`, the search would continue on `lt - 1` and below; right of
`gt`, on `gt + 1` and above. The equal block is never examined again.

```mermaid
flowchart TD
  A["random pivot in a[lo..hi]"] --> B["three-way partition<br/>less | equal | greater"]
  B --> C{"where is index n - k?"}
  C -->|"left of lt"| D["hi = lt - 1"]
  C -->|"right of gt"| E["lo = gt + 1"]
  C -->|"between lt and gt"| F["return pivot"]:::good
  D --> A
  E --> A
```

## The solution

```solution
```

Why it works: after each partition, every value left of `lt` is smaller than every value from `lt`
onward, and every value right of `gt` is larger, so each value's sorted position stays on the same
side. Index `n - k` therefore keeps its value inside the range being searched, and when it falls in
the equal block, the pivot is the value that belongs there.

Things to watch:

- **The target index** is `n - k` in ascending order (or `k - 1` if you partition descending).
  Mixing the two returns the `k`-th smallest.
- **A copy.** The solution partitions a copy so the caller's list isn't scrambled. Ask whether
  modifying the input is allowed; if it is, skip the copy for O(1) extra space.
- **A loop, not recursion.** Only one side is ever followed, so the recursion is a tail call and
  becomes a `while` loop: no stack depth to worry about in Java or C++.

## Complexity

| Approach | Time | Extra space | Best when |
|---|---|---|---|
| Sort | O(n log n) | O(n) | simplest |
| Remove the max k - 1 times | O(n·k) | O(n) | never |
| Min-heap of size k | O(n log k) | O(k) | streams, or small `k` |
| Quickselect | O(n) average, O(n²) worst | O(1) beyond the copy | one array, fastest on average |

For quickselect: a random pivot lands in the middle half of the range half the time, so the range
shrinks by a constant factor every couple of passes. The passes cost n + 3n/4 + 9n/16 + ...,
a geometric series, so **O(n) expected**. The worst case, every pivot the smallest or largest
value, is O(n²) but has negligible probability with random pivots and a three-way partition.

## Pitfalls and variations

- **Lomuto partition with the last element as pivot.** It is the textbook version and it is
  quadratic on sorted input and on many equal values, both of which the tests include.
- **A max-heap of all n values, then `k` pops,** is O(n + k log n): fine, but it holds everything.
- **Guaranteed O(n):** the median-of-medians pivot rule makes quickselect linear in the worst case,
  with a large constant. Mention it; nobody expects you to code it. Library functions such as
  C++'s `nth_element` use introselect: quickselect that switches to a safe method if it goes badly.
- **The `k` largest values, not just the `k`-th:** after quickselect, everything from index `n - k`
  on is the answer, unordered. This is how [Top K Frequent Elements](#/algo/problem/a14_top_k_frequent_elements)
  can run in O(n) average time, and [K Closest Points to Origin](#/algo/problem/a197_k_closest_points_to_origin)
  uses the same idea on distances.
- **The median** is the `(n + 1) / 2`-th largest: quickselect again. A median of a *stream* needs two
  heaps instead.
- **Counting instead of comparing.** Values lie in `[-10^4, 10^4]`, so counting how often each
  value appears and walking down from the top finds the answer in O(n + range). Worth a mention
  when the range is small.
