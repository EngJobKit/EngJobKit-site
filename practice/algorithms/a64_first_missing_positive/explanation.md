## Understand the problem

We want the smallest positive integer that's absent. Order, zeros, negatives and duplicates all
make the input look messy, but only one question matters for each of 1, 2, 3, ...: is it there?

| `nums` | Answer | Why |
|---|---|---|
| `[2, 3, -1, 1]` | 4 | 1, 2, 3 present |
| `[5, 9, 6]` | 1 | 1 is missing |
| `[4, 1, 2, 7, 2]` | 3 | 1 and 2 present, 3 missing |
| `[1, 2, 3, 4, 5]` | 6 | every slot filled: the answer is `n + 1` |
| `[1, 1]` | 2 | duplicates don't fill extra values |
| `[-5]`, `[0]` | 1 | nothing positive at all |

**The fact everything rests on: the answer is between 1 and `n + 1`.** There are `n` numbers, so
at most `n` of the values 1, 2, ..., n + 1 can be present, and at least one is missing. The
answer is `n + 1` only when the array holds exactly 1 to `n`. So zeros, negatives and values above
`n` can be ignored entirely.

The constraint that makes this Hard is **O(n) time with O(1) extra space**. Each of the easy
answers breaks one of the two.

## Brute force

**Try 1, 2, 3, ... with a scan each:**

```python
x = 1
while x in nums:  # an O(n) scan
    x += 1
return x
```

The answer can be as large as `n + 1`, and each `in` is a scan, so this is **O(n²)**. The worst
case puts lots of junk first and the values 1 to k at the end, so every scan walks the junk.

**Sort first:** after sorting, walk the array and move `x` up each time you meet it. That's
**O(n log n)** time (and the sort itself can be in place).

**A hash set:** put every value in a set, then try 1, 2, 3, ...: **O(n) time**, but **O(n) extra
space** for the set. This is the natural answer and worth saying first. The follow-up is to drop
the set.

> **Interview tip.** These tests reject only the O(n²) scan: sorting runs in C and is fast, and
> memory isn't measured. An interviewer asking this question wants the O(1)-space answer below,
> and usually says so up front.

## The key insight: use the array as its own hash set

The set only ever needs to answer "is `v` present?" for `v` in 1 to `n` (everything else is
irrelevant). That's `n` yes-or-no answers, and the array has exactly `n` slots. So give every value
`v` a **home**, index `v - 1`, and move each value home. Afterwards, slot `i` holds `i + 1` exactly
when `i + 1` was present. This is often called a **cyclic sort**: it sorts only the values that
fit, in place, by sending each one directly to its slot. It's [hashing](#/algo/learn/patterns/hashing)
with the identity function, `v` goes to slot `v - 1`, so no collisions are possible.

The move: at index `i`, while `nums[i]` is a value in 1 to `n` that isn't home yet, swap it into
its home. The value that comes back from the home slot lands at `i` and gets the same treatment.
When `nums[i]` is out of range, or its home already holds an equal value, move on to `i + 1`.

`nums = [4, 1, 2, 7, 2]`, `n = 5`. Highlighted values are home:

```array
label: nums
values: 4 1 2 7 2
pointers: i=0
caption: nums[0] = 4 belongs at index 3: swap it with the 7 there
---
label: nums
values: 7 1 2 4 2
pointers: i=0
highlight: 3
caption: 4 is home. 7 > n has no home: move on
---
label: nums
values: 7 1 2 4 2
pointers: i=1
highlight: 3
caption: nums[1] = 1 belongs at index 0: swap it with the 7
---
label: nums
values: 1 7 2 4 2
pointers: i=1
highlight: 0 3
caption: 1 is home. The 7 has no home again: move on
---
label: nums
values: 1 7 2 4 2
pointers: i=2
highlight: 0 3
caption: nums[2] = 2 belongs at index 1, which holds the 7: swap
---
label: nums
values: 1 2 7 4 2
pointers: i=4
highlight: 0 1 3
caption: 4 at i = 3 is home. At i = 4, 2's home already holds a 2: skip it
```

The loop at each index, as a decision:

```mermaid
flowchart TD
  S["v = nums[i]"] --> R{"1 <= v <= n?"}
  R -- no --> N["leave it: move to i + 1"]:::muted
  R -- yes --> H{"nums[v - 1] == v?"}
  H -- "yes: home or duplicate" --> N
  H -- no --> W["swap nums[i] with nums[v - 1]"]:::accent
  W --> S
```

Now scan for the first slot that doesn't hold its own value:

```array
label: nums
values: 1 2 7 4 2
pointers: i=2
highlight: 0 1
caption: nums[2] = 7, not 3: the answer is 3
```

If every slot `i` holds `i + 1`, the array is exactly 1 to `n` and the answer is `n + 1`.

### Why the swapping is O(n)

A `while` loop inside a `for` loop looks like O(n²), but count swaps instead of loop levels. Every
swap puts one value into its home, and a value at home is never moved again (the condition skips
it, and no other value can claim that slot). There are only `n` homes, so there are at most `n`
swaps in the whole run, plus at most one failed check per index. That's O(n) in total: an
[amortized](#/algo/learn/complexity/amortized-analysis) bound, the same reasoning as a monotonic
stack's pushes and pops.

### Another O(1)-space way: marking with signs

Instead of moving values, record "v is present" by making `nums[v - 1]` negative. Negatives already
in the input would look like marks, so first replace every value outside 1 to `n` with `n + 1`
(harmless, since `n + 1` never marks anything). Then, for each `v = abs(nums[i])` in 1 to `n`, make
`nums[v - 1]` negative if it isn't already. The first index still positive is the answer.

```array
label: nums
values: 4 1 2 7 2
caption: n = 5. First, values outside 1..5 become 6
---
label: nums
values: 4 1 2 6 2
caption: then each value v makes nums[v - 1] negative
---
label: nums
values: -4 -1 2 -6 2
highlight: 0 1 3
caption: 4, 1 and 2 marked slots 3, 0 and 1. Slot 2 is unmarked: answer 3
```

Both run in O(n) time and O(1) space. The swap version is the one written out below; the marking
version needs `abs()` on every read, because a slot may already have been negated.

## The solution

```solution
```

**Why it's correct.** After the first loop, for every `v` in 1 to `n` that appears in the input,
`nums[v - 1] == v`: when we were at the index holding `v`, we either sent it home or found its home
already holding `v`. Swaps only exchange values, so no value in range is lost. Conversely,
`nums[v - 1] == v` can only be true if `v` was in the input. So the first index `i` with
`nums[i] != i + 1` marks the smallest missing value, `i + 1`.

## Complexity

- **Time: O(n).** At most `n` swaps (see above) and two passes.
- **Space: O(1).** The array is reused; a few integers besides.

It modifies the input. In an interview, ask whether that's allowed; here it is.

## Pitfalls and variations

- **Python's tuple swap with a computed index.** `nums[i], nums[nums[i] - 1] = nums[nums[i] - 1], nums[i]`
  evaluates the right side first, then assigns left to right: `nums[i]` changes before
  `nums[i] - 1` is computed for the second target, so the value goes to the wrong slot. Compute
  `home = nums[i] - 1` first.
- **Duplicates loop forever** if the condition is `nums[i] != i + 1`. With `[1, 1]`, index 1 holds
  a 1 that isn't at index 1, and swapping it with index 0 swaps a 1 for a 1, forever. Compare with
  the home slot: `nums[nums[i] - 1] != nums[i]`.
- **Indexing before range-checking.** `nums[nums[i] - 1]` with `nums[i] = 0`, a negative, or a
  value above `n` is out of bounds (or, in Python, quietly reads from the end). Check
  `1 <= nums[i] <= n` first.
- **Forgetting `n + 1`.** `[1, 2, 3]` has no gap; the answer is 4.
- **Marking with signs without the clean-up pass:** an original -3 looks like a mark, and
  negating a 0 leaves it unmarked. Replace out-of-range values first.
- **Related index tricks:** Missing Number (the values are 0 to `n` with one missing: compare the
  sum with n(n + 1)/2, or XOR), Find All Numbers Disappeared in an Array and Find All Duplicates
  in an Array (values in 1 to `n`: mark or cyclic-sort exactly as here).
