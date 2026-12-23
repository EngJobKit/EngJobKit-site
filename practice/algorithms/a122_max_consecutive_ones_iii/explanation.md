## Understand the problem

Changing a 0 helps only if it ends up inside the final run of 1s, so the question is really:

> **What is the longest subarray with at most `k` zeros?**

Change every 0 inside it and it becomes a run of 1s; no longer run is possible, because a longer
one would contain more than `k` zeros. Rephrasing like this is half the problem, and it's worth
saying out loud ([clarify and work examples](#/algo/learn/approach/clarify-and-work-examples)).

| `nums` | `k` | Answer | Why |
|---|---|---|---|
| `[1, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1]` | 1 | 5 | indices 6..10 hold one zero |
| `[0, 0, 1, 1, 0, 1, 1, 1, 0]` | 0 | 3 | no changes: the longest existing run |
| `[0, 1, 0, 0, 1]` | 3 | 5 | `k` covers every zero |
| `[0, 0, 0]` | 0 | 0 | no 1s and no changes |

Edge cases: `k = 0` (the longest run of 1s, possibly 0), `k` at least the number of zeros (the
whole array), and an array of all 1s.

## Brute force

From each start, extend while the window holds at most `k` zeros:

```python
best = 0
for i in range(len(nums)):
    zeros = 0
    for j in range(i, len(nums)):
        zeros += nums[j] == 0
        if zeros > k:
            break  # every longer window from i has too many zeros too
        best = max(best, j - i + 1)
```

That's **O(n²)** when `k` is large: with 100,000 elements, half of them 0, and `k = 25,000`, each
start runs about 50,000 steps before breaking.

## The key insight: the longest valid window

Two facts about "at most `k` zeros":

- **Shrinking never breaks it.** Dropping an element can only lower the zero count.
- **Growing never fixes it.** If a window has more than `k` zeros, so does every window containing
  it.

So the best window ending at `right + 1` never starts before the best window ending at `right`, and
both ends only move forwards. This is the "longest valid window" form of the
[sliding window](#/algo/learn/patterns/sliding-window): grow by one on the right, shrink from the
left *until* the window is valid again, then record it. The only state is the number of zeros
inside.

Example 1, `k = 1`:

```array
label: nums
values: 1 0 1 1 0 0 1 1 1 0 1
pointers: left=0 right=3
highlight: 0..3
caption: one zero inside: valid, length 4. Best 4
---
label: nums
values: 1 0 1 1 0 0 1 1 1 0 1
pointers: left=2 right=4
highlight: 2..4
dim: 0 1
caption: a second zero arrives: shrink past the first zero, to left = 2
---
label: nums
values: 1 0 1 1 0 0 1 1 1 0 1
pointers: left=5 right=5
highlight: 5
dim: 0..4
caption: another zero: shrink past index 4. The window is just [0]
---
label: nums
values: 1 0 1 1 0 0 1 1 1 0 1
pointers: left=6 right=10
highlight: 6..10
dim: 0..5
caption: the zero at 9 pushed left past index 5. Length 5: the answer
```

The whole run:

| `right` | Value | Zeros after adding | Shrink to `left` | Window length | Best |
|---|---|---|---|---|---|
| 0 to 3 | 1, 0, 1, 1 | 1 | 0 | 4 | 4 |
| 4 | 0 | 2 | 2 | 3 | 4 |
| 5 | 0 | 2 | 5 | 1 | 4 |
| 6 to 8 | 1, 1, 1 | 1 | 5 | 4 | 4 |
| 9 | 0 | 2 | 6 | 4 | 4 |
| 10 | 1 | 1 | 6 | 5 | 5 |

## The solution

```solution
```

**Why it's correct.** After the `while` loop, `left` is the earliest start whose window ending at
`right` has at most `k` zeros: `left` only moves when the window is invalid, and every window
starting earlier contains an invalid one. So the longest valid window ending at each `right` is
recorded, and the best one overall ends at some `right`.

## Complexity

- **Time: O(n).** `right` moves n times and `left` at most n times in total. One step can move
  `left` far (index 5 above), but only over elements that entered earlier, so the inner loop adds
  up to at most n over the whole pass
  ([amortized analysis](#/algo/learn/complexity/amortized-analysis)).
- **Space: O(1).** A counter and two indices.

## Pitfalls and variations

- **Counting ones instead of zeros.** The limit is on the zeros inside the window; the ones are
  free.
- **`if` instead of `while`.** Here `if` happens to work too, for a subtle reason: it never lets
  the window shrink, only slide, so its length stays at the best so far, and it grows only when a
  longer valid window exists. That's the trick from
  [Longest Repeating Character Replacement](#/algo/problem/a32_longest_repeating_character_replacement),
  whose binary version this is. Then `best` is simply `n - left` at the end. Say which version you
  wrote and why it's correct.
- **Another O(n) view.** List the positions of the zeros, padded with -1 at the front and `n` at
  the back. Changing `k` consecutive zeros joins everything strictly between the zero just before
  them and the zero just after them, so the answer is the largest
  `zeros[i + k + 1] - zeros[i] - 1` over the padded list (or `n` if `k` covers every zero).
- **Exactly one deletion instead of `k` changes:**
  [Longest Subarray of 1's After Deleting One Element](#/algo/problem/a123_longest_subarray_of_1s_after_deleting_one_element)
  is this window with `k = 1`, minus the deleted element.
- **A stream too long to store.** With `k = 1` you can't move `left` element by element without the
  array. Remember the position of the last zero instead (for general `k`, a queue of the last `k`
  zero positions), and jump `left` past the oldest one.
- **The shortest window instead of the longest** flips the loop: shrink *while* valid, as in
  [Minimum Size Subarray Sum](#/algo/problem/a118_minimum_size_subarray_sum).
