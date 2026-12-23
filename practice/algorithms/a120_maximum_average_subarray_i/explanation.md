## Understand the problem

Every candidate subarray has exactly `k` elements, so dividing by `k` doesn't change which one
wins: **the largest average is the largest sum, divided by `k`**. The problem is really "the
largest sum of `k` consecutive numbers".

| `nums` | `k` | Window sums | Answer |
|---|---|---|---|
| `[2, 7, -1, 4, 9, -3]` | 2 | 9, 6, 3, 13, 6 | 13 / 2 = 6.5 |
| `[-4, -2, -8]` | 2 | -6, -10 | -6 / 2 = -3.0 |
| `[1, 2, 3, 4]` | 4 | 10 | 2.5 |

Edge cases: all negative numbers (the answer is negative, so a best that starts at 0 is wrong),
`k = 1` (the largest element) and `k = len(nums)` (the average of everything).

## Brute force

Sum every window:

```python
best = max(sum(nums[i : i + k]) for i in range(len(nums) - k + 1))
return best / k
```

There are `n - k + 1` windows of `k` numbers each, so this is **O((n - k + 1) · k)**, up to about
n²/4 when `k` is near `n / 2`: 2.5 billion additions for `n = 100,000`.

## The key insight: neighboring windows share k - 1 numbers

Moving the window one step to the right adds one number and drops one. So the next sum is the
current sum plus the number entering minus the number leaving: O(1) per step instead of O(k). This
is the [fixed-size sliding window](#/algo/learn/patterns/sliding-window), the simplest kind.

Example 1, `k = 2`:

```array
label: nums
values: 2 7 -1 4 9 -3
highlight: 0 1
caption: the first window: 2 + 7 = 9
---
label: nums
values: 2 7 -1 4 9 -3
highlight: 1 2
dim: 0
caption: -1 enters, 2 leaves: 9 - 1 - 2 = 6
---
label: nums
values: 2 7 -1 4 9 -3
highlight: 3 4
dim: 0..2
caption: two steps later: 3 + 9 - (-1) = 13, the best. Answer 13 / 2 = 6.5
```

## The solution

```solution
```

The loop keeps integer sums and divides once, at the end. Comparing averages at every step also
works, but it does a division per step and compares floating-point numbers for no reason.

## Complexity

- **Time: O(n).** O(k) for the first window, then O(1) for each of the other `n - k` windows.
- **Space: O(1).**

## Pitfalls and variations

- **Starting `best` at 0.** With `[-4, -2, -8]` it would return 0, an average no window has. Start
  from the first window's sum.
- **Integer division in Java and C++.** `best / k` with two ints truncates 6.5 to 6. Write
  `(double) best / k`.
- **Off by one in the slide.** The number leaving when `nums[right]` enters is `nums[right - k]`.
- **Comparing floats with `==`** in tests: averages like 13 / 3 aren't exact, which is why the
  answer is accepted within a tolerance.
- **Prefix sums** give the same answer: `prefix[i + k] - prefix[i]` is each window's sum
  ([prefix sums](#/algo/learn/patterns/prefix-sums-and-products)). O(n) time but O(n) space, so
  the window is the better answer here; prefix sums win when the window sizes vary.
- **Length at least `k`** (Maximum Average Subarray II) is much harder: the best window can have
  any length. The standard answer is [binary search on the answer](#/algo/learn/patterns/binary-search):
  guess an average `x`, subtract `x` from every number, and ask whether some subarray of length at
  least `k` has a non-negative sum.
- **Fixed windows with a condition**, such as counting the windows whose average reaches a
  threshold, or [the most vowels in any window](#/algo/problem/a121_maximum_number_of_vowels_in_a_substring_of_given_length),
  use the same add-one, drop-one loop.
