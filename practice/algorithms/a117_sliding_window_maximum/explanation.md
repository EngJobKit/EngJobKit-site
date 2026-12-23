## Understand the problem

A window of `k` elements slides over `nums` one position at a time, and we report the largest
element of each window. With `n = len(nums)` there are `n - k + 1` windows, so the output has that
many numbers.

| `nums` | `k` | Output | Note |
|---|---|---|---|
| `[4, 2, 12, 3, 8, 6, 1]` | 3 | `[12, 12, 12, 8, 8]` | the 12 rules three windows, then leaves |
| `[9, 7, 5, 3]` | 2 | `[9, 7, 5]` | falling values: the maximum leaves at every step |
| `[-3, -1, -7]` | 3 | `[-1]` | `k = n`: one window |
| `[3, -2, 7]` | 1 | `[3, -2, 7]` | `k = 1`: each element is its own window |

Edge cases to say out loud: `k = 1` (the output is the input), `k = n` (a single maximum), negative
values (don't start a running maximum at 0), and repeated values, especially a repeated maximum.

## Brute force

Take the maximum of every window:

```python
return [max(nums[i : i + k]) for i in range(len(nums) - k + 1)]
```

That's **O((n - k + 1) · k)**, at worst about n²/4 when `k` is near `n / 2`: with `n = 100,000`
and `k = 50,000`, 2.5 billion comparisons.

A sum could be updated in O(1) as the window slides (add the new element, subtract the old one),
but a maximum can't: when the maximum leaves, the window has no record of the runner-up. Keeping
the current maximum and rescanning only when it leaves doesn't help in the worst case. On falling
values like `[9, 7, 5, 3]`, the maximum leaves at every step, so every step rescans.

## A first improvement: a heap

A max-heap of the window's elements always knows the largest. Removing the element that leaves
the window is the awkward part, since a heap can't delete from the middle. The trick is to delete
**lazily**: store `(value, index)` pairs, leave old entries in the heap, and discard the top only
when you look at it and its index is outside the window.

```python
heap = []  # (-value, index): heapq is a min-heap, so negate for the maximum
result = []
for i, x in enumerate(nums):
    heapq.heappush(heap, (-x, i))
    if i >= k - 1:
        while heap[0][1] <= i - k:  # the top has left the window: discard it now
            heapq.heappop(heap)
        result.append(-heap[0][0])
```

This is **O(n log n)** time and O(n) space (old entries can pile up under a large top), and it's a
fine thing to say first in an interview. The [heaps foundations](#/algo/learn/patterns/heaps-and-top-k)
cover `heapq`. But we can drop the log.

## The key insight: a newer, larger element retires older ones

Take two indices `i < j` with `nums[i] <= nums[j]`. In every window that contains both, `nums[j]`
is at least as large. And `j` leaves the window *after* `i`. So from the moment `j` arrives,
`nums[i]` can never be the maximum of any window again, and we can forget it.

Forget every such element and look at what's left among the window's elements, from oldest to
newest: each one is **strictly larger** than everything after it, or it would have been forgotten.
The values decrease from oldest to newest, so the oldest survivor is the maximum. This is the
queue cousin of the [monotonic stack](#/algo/learn/patterns/stacks-and-monotonic-stacks).

We need to drop elements at both ends: old ones from the front as they leave the window, and
beaten ones from the back as larger values arrive. A double-ended queue (a
[deque](#/algo/learn/data-structures/stacks-and-queues)) does both in O(1). It holds **indices**,
so we can tell when the front has slid out.

For each new index `i`:

1. **Pop from the back** every index whose value is `<= nums[i]`: they can never win again.
2. **Push `i`** at the back.
3. **Pop from the front** if that index is `i - k`, the one that just left the window.
4. Once the first window is complete (`i >= k - 1`), **record** `nums[front]`.

```mermaid
flowchart TD
  A["nums[i] arrives"] --> B{"value at back<br/>at most nums[i]?"}
  B -- yes --> C["pop back"] --> B
  B -- no --> D["push i"]
  D --> E{"front index<br/>== i - k?"}
  E -- yes --> F["pop front"]
  E -- no --> G{"i >= k - 1?"}
  F --> G
  G -- yes --> H["record nums[front]"]:::good
```

Example 1, `nums = [4, 2, 12, 3, 8, 6, 1]` and `k = 3`, with each deque entry written as
index:value:

| `i` | `nums[i]` | Popped from back | Popped from front | Deque | Window | Max |
|---|---|---|---|---|---|---|
| 0 | 4 | | | 0:4 | | |
| 1 | 2 | | | 0:4, 1:2 | | |
| 2 | 12 | 1:2, 0:4 | | 2:12 | 0..2 | 12 |
| 3 | 3 | | | 2:12, 3:3 | 1..3 | 12 |
| 4 | 8 | 3:3 | | 2:12, 4:8 | 2..4 | 12 |
| 5 | 6 | | 2:12 | 4:8, 5:6 | 3..5 | 8 |
| 6 | 1 | | | 4:8, 5:6, 6:1 | 4..6 | 8 |

The deque at the two busiest steps:

```array
label: deque
values: 2:12 3:3
pointers: front=0 back=1
caption: i = 4: 8 arrives. 3 is older and smaller, so it can never win again
---
label: deque
values: 2:12 4:8
pointers: front=0 back=1
highlight: 1
caption: pop 3:3 from the back, push 4:8. The front, 12, is the maximum
---
label: deque
values: 2:12 4:8 5:6
pointers: front=0 back=2
highlight: 2
caption: i = 5: push 5:6 behind 8. It waits: 8 will leave first
---
label: deque
values: 4:8 5:6
pointers: front=0 back=1
caption: index 2 has left the window 3..5: pop it from the front. Max 8
```

Notice that 6 was kept although 8 is larger: 6 is *newer*, so it may outlive 8 and become the
maximum later.

## The solution

```solution
```

**Why the front is the maximum.** Every step removes the one index that left the window (it can
only be at the front, since the deque is in index order), so everything in the deque is inside
the window. Let `j` be the last position of the window's maximum value. Nothing after `j` in the
window is as large, so `j` was never popped from the back: it's in the deque. The deque's values
decrease from front to back, so the front's value is at least `nums[j]`. It's in the window, so it
can't be more: it is the maximum.

What to watch for:

- **Pop from the back before pushing**, or the new index is compared with itself.
- **One front pop per step is enough.** The window's left edge moves by one, so at most one index
  leaves. A `while` there is also correct, just never needed.
- **Record only from `i = k - 1`**, when the first window is complete.

## Complexity

- **Time: O(n).** The `while` loop looks like it could make this O(n·k), but each index is pushed
  once and popped at most once, so all the pops over the whole run add up to at most n. That's an
  [amortized](#/algo/learn/complexity/amortized-analysis) bound: one step can pop many entries,
  but only entries that earlier steps pushed.
- **Space: O(k)** for the deque, which only holds indices inside the window, plus the
  `n - k + 1` results.

## Pitfalls and variations

- **Storing values instead of indices.** The front check becomes "is the front equal to the value
  leaving?", which is right only if equal values are all kept (pop the back with `<`). With `<=`
  it pops a newer copy too early. Indices avoid the question.
- **`<` or `<=` when popping the back.** Both are correct. With `<=`, an equal newer value retires
  the older one and the deque stays smaller. With `<`, equal values queue up, and the index check
  at the front still removes each at the right time.
- **`list.pop(0)` in Python** shifts the whole list: O(k) per pop, O(n·k) in the worst case. Use
  `collections.deque`, or a list and a head index.
- **Sliding window minimum.** Flip the comparison: keep values increasing from front to back.
- **Both at once.** "The longest subarray whose max minus min is at most `limit`" keeps a
  decreasing deque and an increasing one inside a variable-size
  [sliding window](#/algo/learn/patterns/sliding-window).
- **DP with a window.** When `dp[i] = nums[i] + max(dp[i - k .. i - 1])` (jump at most `k` steps
  and maximize the score), the same deque over `dp` values turns O(n·k) into O(n).
- **No deque at all.** Cut `nums` into blocks of `k`. Precompute, for each index, the maximum from
  its block's start up to it, and from it to its block's end. A window spans at most two blocks,
  so its maximum is `max(to_block_end[i], from_block_start[i + k - 1])`: O(n) with two arrays.
