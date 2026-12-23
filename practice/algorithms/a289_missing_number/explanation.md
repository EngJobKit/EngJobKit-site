## Understand the problem

The list has `n` distinct numbers from the range 0 to `n`, which holds `n + 1` numbers, so exactly
one is absent. Its length tells us the range. Edge cases worth saying out loud:

- **0 is missing**: `[1, 2]` → 0.
- **`n` itself is missing**: `[1, 0]` → 2. Sorted, this list shows no gap at all, so anything that
  looks for a gap inside the list must also check the end.
- **One number**: `[0]` → 1 and `[1]` → 0.

## Brute force: check each candidate

Try 0, 1, 2, ... and return the first one that isn't in the list:

```python
def missing_number(nums: list[int]) -> int:
    for i in range(len(nums) + 1):
        if i not in nums:
            return i
```

`i not in nums` scans the list, so this is **O(n²)**: about 10^8 comparisons for 15,000 numbers
when the missing one is near the end. The time-limited tests reject it.

## Better: a set, or sort

Two standard fixes:

- **A set.** Put the numbers in a set, then check 0 to `n` against it: O(n) time, O(n) space.
- **Sort.** After sorting, `nums[i] == i` until the gap. The first index where they differ is the
  answer, and if there is none, the answer is `n`. O(n log n) time.

```array
label: sorted
values: 0 1 3 4
pointers: i=2
highlight: 2
caption: nums[2] is 3, not 2: everything from here on is shifted by one, so 2 is missing
```

The tests can't measure memory, so both pass. The follow-up asks for O(n) time **and** O(1) extra
space, which needs an idea instead of a data structure.

## The key insight: we know what the total should be

We know exactly which numbers belong: all of 0 to `n`. So compute one number that sums up the whole
range, compute the same thing for the list, and the difference is the missing number. The sum
works, and its total has a closed form, found by pairing the first number with the last:

> 0 + 1 + ... + n = n(n + 1) / 2

```grid
collabels: 0 1 2 3 4
rowlabels: "0..4" nums
0 1 2 3 4
0 1 _ 3 4
highlight: 0,2
caption: the range sums to 4 · 5 / 2 = 10, the list to 8: the missing number is 10 - 8 = 2
```

One pass for the sum, one integer of memory. Keeping a single running value instead of a
collection is the [running state](#/algo/learn/patterns/running-state-in-one-pass) idea.

**XOR works too.** Instead of adding, XOR together every number from 0 to `n` and every number in
the list. Each number that is present appears twice, and `x ^ x == 0`, so they cancel, leaving the
missing number (see [bit manipulation](#/algo/learn/data-structures/bit-manipulation)). Pairing the
range with the list's indices does it in one loop:

```python
def missing_number(nums: list[int]) -> int:
    missing = len(nums)  # n has no index of its own, so start with it
    for i, x in enumerate(nums):
        missing ^= i ^ x  # each of 0..n-1 as an index, and each value
    return missing
```

```grid
collabels: 2 1 0
rowlabels: 0 1 2 3 4 "list 4" "list 0" "list 3" "list 1" XOR
0 0 0
0 0 1
0 1 0
0 1 1
1 0 0
1 0 0
0 0 0
0 1 1
0 0 1
0 1 0
highlight: 9,1
caption: 0 to 4, then the list: every column cancels except the 2s bit, leaving 010 = 2
```

## The solution

```solution
```

**Why it works.** The list is the range with one number removed, so its sum is the range's sum
minus that number: `sum(nums) = n(n + 1)/2 - missing`. Rearranged, `missing = n(n + 1)/2 -
sum(nums)`. Use `//`, since `/` gives a float in Python; `n(n + 1)` is always even, so the division
is exact.

**Overflow.** Python's integers can't overflow. In Java and C++, `n * (n + 1)` fits in an `int`
for these sizes (about 4 × 10^8), but past about 46,000 it doesn't. Use a 64-bit type then, or
XOR, which never produces a bigger number than its inputs.

## Complexity

- **Time: O(n)**: one pass to add up the list.
- **Space: O(1)**: two integers (see
  [space complexity](#/algo/learn/complexity/space-complexity)).

| Approach | Time | Extra space |
|---|---|---|
| Check each candidate with `in` | O(n²) | O(1) |
| Sort, find the first `nums[i] != i` | O(n log n) | O(1) to O(n), and sorting in place changes the input |
| Set | O(n) | O(n) |
| Sum or XOR | O(n) | O(1) |

## Pitfalls and variations

- **Forgetting `n`.** The range is 0 to `n` inclusive: `range(n + 1)`. Missing `n` is a common
  hidden test, and the sorted approach must return `n` when no index differs.
- **Float division.** `n * (n + 1) / 2` is a float in Python; for very large `n` it loses
  precision.
- **The list is sorted.** Then `nums[i] == i` holds up to the gap and fails after it: binary search
  for the first `i` where `nums[i] != i`, in O(log n).
- **Two numbers missing.** The sum gives `a + b`. The sum of squares gives `a² + b²`, which pins
  them down; or XOR everything to get `a ^ b` and split by one of its set bits, as in
  [Single Number](#/algo/problem/a286_single_number)'s variations.
- **One number missing and one duplicated** (Set Mismatch). The same two equations, or mark the
  numbers you've seen by negating `nums[x - 1]`.
- **First Missing Positive.** Any values, positive or not, duplicates allowed, and the answer is
  the smallest positive integer absent. Place each value `v` in `1..n` at index `v - 1` by
  swapping, then scan for the first index that holds the wrong value: O(n) time, O(1) space.
