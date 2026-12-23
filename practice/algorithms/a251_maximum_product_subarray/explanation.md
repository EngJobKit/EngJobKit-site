## Understand the problem

Pick a contiguous, non-empty run of `nums` and multiply its elements; return the largest such
product. Three things make products harder than sums:

- **Negatives pair up.** One negative makes a product negative, two make it positive again, so a
  bad prefix can turn good later.
- **Zeros wipe everything.** Any subarray containing a 0 has product 0, so a 0 splits the array
  into independent pieces (and 0 itself is a candidate answer).
- **Magnitudes only grow.** Every nonzero integer has `|x| >= 1`, so extending a subarray never
  shrinks the absolute value of its product. Only the sign is in question.

| `nums` | Answer | Best subarray |
|---|---|---|
| `[-2, 3, -4]` | 24 | the whole array |
| `[5, -1, 2, 0, 3]` | 5 | `[5]` |
| `[-7]` | -7 | `[-7]`: it can't be empty |
| `[-3, 0, -5]` | 0 | `[0]` |
| `[2, -5, -2, -4, 3]` | 24 | `[-2, -4, 3]` |

## Brute force: every subarray

Fix a start `i`, and extend the end `j` one step at a time, keeping a running product so each
extension is one multiplication:

```python
best = nums[0]
for i in range(len(nums)):
    product = 1
    for j in range(i, len(nums)):
        product *= nums[j]
        best = max(best, product)
```

That's **O(n²)** time: 200 million multiplications for 20,000 numbers. In Python it takes many
seconds, and even building each start's running products in C with `itertools.accumulate` still
takes seconds, so the large tests reject it.

## Why plain Kadane fails

For the maximum *sum*, Kadane's algorithm keeps one number per index: the best sum of a subarray
ending there, which is either the element alone or the element added to the best sum ending just
before ([running state in one pass](#/algo/learn/patterns/running-state-in-one-pass)). Try the
same with products on `[-2, 3, -4]`:

```array
label: nums
values: -2 3 -4
pointers: i=1
highlight: 1
caption: best product ending at index 1: max(3, -2 × 3) = 3
---
label: nums
values: -2 3 -4
pointers: i=2
highlight: 2
caption: max(-4, 3 × -4) = -4. The real answer, -2 × 3 × -4 = 24, was thrown away
```

At index 1, `-2 × 3 = -6` looked like the worst choice and was dropped. But multiplied by `-4` it
becomes the best. The best product ending at an index isn't enough to describe the state.

## The key insight: keep the largest and the smallest

Multiplying by a negative number reverses order: the largest product becomes the smallest and the
smallest becomes the largest. So keep **two** values for each end position, the largest product
`hi` and the smallest product `lo` of a subarray ending there. In DP terms, the state for index
`i` is the pair (`hi`, `lo`), not a single number
([choosing the memo key](#/algo/learn/dynamic-programming/choosing-the-memo-key)). A subarray
ending at `x` is `x` alone or `x` appended to a subarray ending just before it, so:

```
hi = max(x, old_hi × x, old_lo × x)
lo = min(x, old_hi × x, old_lo × x)
```

For a positive `x` the new `hi` comes from the old `hi`; for a negative `x`, from the old `lo`;
and `x` alone covers starting fresh, which is what happens after a 0. On
`[2, -5, -2, -4, 3]` ([one-dimensional DP](#/algo/learn/dynamic-programming/one-dimensional-dp)):

```grid
collabels: 0 1 2 3 4
rowlabels: nums hi lo best
2 -5 -2 -4 3
2 -5 20 _ _
2 -10 -2 _ _
2 2 20 _ _
highlight: 1,2
path: 2,1 1,2
caption: index 2: lo × x = -10 × -2 = 20 becomes the new hi
---
collabels: 0 1 2 3 4
rowlabels: nums hi lo best
2 -5 -2 -4 3
2 -5 20 8 _
2 -10 -2 -80 _
2 2 20 20 _
highlight: 1,3 2,3
caption: index 3: hi × x = -80 is the new lo; lo × x = -2 × -4 = 8 the new hi
---
collabels: 0 1 2 3 4
rowlabels: nums hi lo best
2 -5 -2 -4 3
2 -5 20 8 24
2 -10 -2 -80 -240
2 2 20 20 24
highlight: 3,4
caption: index 4: hi = 8 × 3 = 24, the product of [-2, -4, 3]
```

The `lo` row is what plain Kadane is missing: the `-10` at index 1 is the worst product so far,
and one step later it is the best.

## The solution

```solution
```

**Why it's correct.** By induction on `i`: suppose `hi` and `lo` are the largest and smallest
products of subarrays ending at `i - 1`. A subarray ending at `i` is `[x]` or some subarray ending
at `i - 1` times `x`. Multiplying by `x` is monotonic: increasing for `x > 0`, decreasing for
`x < 0`, constant for `x = 0`. So the extremes of `product × x` over all those subarrays are
reached at the old extremes `hi` and `lo`, and the three candidates contain the true maximum and
minimum. `best` takes the maximum over all end positions.

Two details matter in the code. Both new values must come from the *old* `hi` and `lo`, which is
why they're computed together from one tuple of candidates; updating `hi` first and then using it
for `lo` gives wrong answers on negatives. And everything starts at `nums[0]`: starting `best` at
0 or 1 invents an empty subarray that can beat a real answer such as `[-7]`.

## Complexity

- **Time: O(n).** Three products and a min and max per element.
- **Space: O(1).** Three numbers.

## Pitfalls and variations

- **Only tracking the maximum** (plain Kadane): fails on `[-2, 3, -4]`, as shown.
- **Resetting at zero by hand.** It isn't needed: the `x` candidate restarts the subarray, and
  `hi = lo = 0` after a 0 makes the next element start fresh. If you do reset, make sure 0 itself
  still counts as an answer, as in `[-3, 0, -5]`.
- **Overflow.** Here every subarray product fits in 32 bits, so `int` is enough in Java and C++.
  Without that promise, use 64-bit integers, or doubles if the products can grow without bound
  (and compare logarithms if only the order matters).
- **Another O(n) solution: prefix and suffix products.** Between two zeros, the best subarray
  is a prefix or a suffix of that piece: with an even number of negatives the whole piece is
  positive, and with an odd number you drop everything up to the first negative or from the last
  negative on. So scan left to right and right to left with running products, restarting after
  each 0, and take the largest value seen. It's correct and short, but harder to justify on the
  spot than the `hi`/`lo` recurrence.
- **Return the subarray**: remember where the current `hi` and `lo` subarrays start (swapping the
  starts along with the values when `x < 0`), and record the range whenever `best` improves.
- **Maximum sum subarray**, the original Kadane problem, needs only `hi`; its circular version
  is [Maximum Sum Circular Subarray](#/algo/problem/a255_maximum_sum_circular_subarray).
