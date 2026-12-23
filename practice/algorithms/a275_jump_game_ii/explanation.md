## Understand the problem

This is [Jump Game](#/algo/problem/a39_jump_game) with a different question. There, we asked
*whether* the last index can be reached; here it always can, and we want the **fewest** jumps.
`nums[i]` is still a maximum: from `i` any jump of 1 to `nums[i]` steps is allowed.

| `nums` | Answer | Why |
|---|---|---|
| `[3, 1, 4, 1, 1, 2, 1]` | 2 | 0 → 2 → 6 |
| `[1, 1, 1, 1]` | 3 | one step at a time |
| `[3, 4, 1, 1, 1, 1]` | 2 | 0 → 1 → 5; jumping the full 3 first costs an extra jump |
| `[0]` | 0 | we start on the last index |
| `[4, 0, 0, 0, 0]` | 1 | a jump can land exactly on the end |

Edge cases: a single element needs no jumps, a jump that would pass the end can always be
shortened to land on it, and a `0` on the last index doesn't matter.

## Brute force: a shortest path over every jump

Each index is a node with an edge to each of the next `nums[i]` indices, and the fewest jumps is
the length of the shortest path from index 0 to the last index. A BFS finds it, or a DP from the
end: the fewest jumps from `i` is one more than the fewest from the best index it can land on.

```python
def jump(self, nums: list[int]) -> int:
    n = len(nums)
    fewest = [n] * n  # n is more than any real answer
    fewest[-1] = 0
    for i in range(n - 2, -1, -1):
        if nums[i]:
            fewest[i] = 1 + min(fewest[i + 1 : i + nums[i] + 1])
    return fewest[0]
```

Both look at every possible jump, which is up to `n - 1 - i` from index `i`: **O(n²)** in the
worst case. On an input where every index can jump almost to the end, 13,000 elements mean 85
million candidate jumps. The BFS wastes most of that work: it checks indices that an earlier
index already reached.

## A greedy that fails: always jump as far as you can

Taking the longest jump each time sounds right, but where you land matters more than how far you
went:

```array
label: furthest
values: 3 4 1 1 1 1
highlight: 0 3 4 5
caption: 0 → 3 → 4 → 5: the longest first jump lands on a 1, 3 jumps
---
label: better
values: 3 4 1 1 1 1
highlight: 0 1 5
caption: 0 → 1 → 5: a short jump to the 4 reaches the end, 2 jumps
```

Jumping to the largest value fails too: in `[3, 2, 0, 1, 0]` the 2 at index 1 is the biggest
value in reach, but index 3's 1 gets further (3 + 1 = 4 against 1 + 2 = 3). What matters is
`i + nums[i]`, and even that can't be committed to blindly. The fix is not to commit to any one
landing spot.

## The key insight: BFS levels are windows

Jump Game showed that the reachable indices are always a prefix: if you can reach `j`, a shorter
jump on the same route reaches anything before it. The same argument works with a jump budget: if
`j` can be reached in at most `k` jumps, so can every index before `j`. So the indices reachable
in at most `k` jumps are exactly `0..end_k` for some `end_k`, and BFS's levels are **windows** of
neighboring indices:

- Level 0 is index 0 alone, so `end_0 = 0`.
- Level `k + 1` runs from `end_k + 1` to `end_{k+1} = max(i + nums[i])` over every `i <= end_k`.

The answer is the first `k` whose window contains the last index. No queue is needed, just the
end of the current window and the furthest reach seen while scanning it. This is
[BFS by levels](#/algo/learn/patterns/bfs-by-levels-and-shortest-paths) with the levels laid out
along the array.

On Example 1, the windows are `[0]`, `[1..3]` and `[4..6]`:

```array
label: nums
values: 3 1 4 1 1 2 1
pointers: end=0 farthest=3
highlight: 0
caption: window 0 is index 0: one jump reaches up to 0 + 3 = 3
---
label: nums
values: 3 1 4 1 1 2 1
pointers: end=3 farthest=6
highlight: 1..3
caption: window 1 is indices 1 to 3; index 2 reaches 2 + 4 = 6
---
label: nums
values: 3 1 4 1 1 2 1
pointers: end=6
highlight: 4..6
caption: window 2 holds the last index: 2 jumps
```

```mermaid
flowchart TD
  A["next index i, before the last one"] --> B["farthest = max(farthest, i + nums[i])"]
  B --> C{"is i the end of the window?"}
  C -->|no| A
  C -->|yes| D["jumps += 1<br/>end = farthest"]:::good
  D --> E{"end reaches the last index?"}
  E -->|no| A
  E -->|yes| F["return jumps"]:::good
```

### Why the greedy is safe: it stays ahead

The greedy never picks a landing spot; it only tracks how far `k` jumps can get. Compare it with
any route, say one that lands on `p_1, p_2, ...`:

- `p_1 <= end_1`, because the first jump starts at index 0.
- If `p_k <= end_k`, then `p_{k+1} <= p_k + nums[p_k] <= end_{k+1}`, since `end_{k+1}` is the
  maximum of `i + nums[i]` over all `i <= end_k`, and `p_k` is one of those `i`.

So after `k` jumps no route is further right than `end_k`. If `end_k` hasn't reached the last
index, no route of `k` jumps has either, and the greedy's count is a lower bound. It is also
achievable, because every index up to `end_k` really is reachable in `k` jumps. A lower bound
that is achieved is the answer. This "stays ahead" argument is the inductive cousin of the
[exchange argument](#/algo/learn/patterns/greedy).

## The solution

```solution
```

`farthest` is updated for every index in the current window, so by the time `i` reaches `end`,
it holds `end_{k+1}`, and the jump moves `end` there.

**What to watch for.**

- **Stop before the last index.** A loop that also visits the last index counts a jump out of
  it whenever a window ends exactly there: without the `break`, `[1, 0]` would return 2.
- **Update `farthest` before the `i == end` check**, so the index at the end of the window
  contributes its own jump to the next window.
- **The early `break`** isn't needed for correctness, since the loop stops before the last index
  anyway. It just ends the scan once the last index is in a window.

## Complexity

- **Time: O(n).** Each index is visited once, however long its jump.
- **Space: O(1).** Three integers instead of a DP table or a BFS queue.

## Pitfalls and variations

- **Unreachable inputs.** Without the guarantee, `farthest == i` at the end of a window means the
  next window would be empty: return -1 there. Otherwise `end` stops moving and the count comes
  out wrong.
- **Return the route.** Remember which index produced `farthest` in each window; those are the
  landing spots of one shortest route.
- **Committing to a landing spot** (the longest jump, the largest value) is the tempting wrong
  greedy. Two small counterexamples are above; find one before trusting a rule.
- **Video Stitching and Minimum Number of Taps to Open to Water a Garden** are this problem in
  disguise: each clip or tap covers an interval, and you count the fewest windows needed to
  cover the whole range.
- **Minimum Number of Refueling Stops** looks similar, but each station's fuel can be saved for
  later, so the greedy keeps a max-heap of stations passed and refuels from the biggest only when
  stuck.
- **Jump Game III** (jump exactly `nums[i]` left or right) loses the prefix property: use a plain
  [graph traversal](#/algo/learn/patterns/graph-traversal).

The [greedy pattern](#/algo/learn/patterns/greedy) and
[greedy or DP](#/algo/learn/dynamic-programming/greedy-or-dp) cover more problems where a DP's
state collapses to one running value.
