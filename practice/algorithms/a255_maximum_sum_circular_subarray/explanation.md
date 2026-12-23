## Understand the problem

On a circle, a run of consecutive elements either sits inside the array, like an ordinary
subarray, or wraps: it takes a suffix of the array and continues with a prefix. Either way it
uses each element at most once, and it can't be empty.

| `nums` | Answer | Best run |
|---|---|---|
| `[4, -1, -6, 2, 3]` | 9 | `2, 3, 4`: wraps |
| `[6, -2, 3, -10]` | 7 | `6, -2, 3`: doesn't wrap |
| `[-4, -1, -7]` | -1 | `-1` alone |
| `[1, 2, 3]` | 6 | the whole circle |
| `[8, -20, 1, -20, 8]` | 16 | `8, 8`: wraps |

The whole array is allowed (the run that starts anywhere and goes all the way round). The
all-negative row is the edge case that breaks the neat solution below, so keep it in mind.

## Brute force: every start, every length

Start at each index and walk around the circle, adding one element at a time, up to `n` of them:

```python
best = nums[0]
n = len(nums)
for start in range(n):
    s = 0
    for length in range(n):
        s += nums[(start + length) % n]
        best = max(best, s)
```

That's **O(n²)**: 900 million steps for 30,000 numbers. Moving the inner loop into C (prefix sums
over `nums + nums`, then `max` over a slice of them for each start) is still quadratic and still
takes seconds on the large tests.

## The usual circular trick doesn't fit

For circular problems, a common move is to double the array (`nums + nums`) and solve the linear
problem on that, as in [Next Greater Element](#/algo/problem/a53_next_greater_element_circular).
Here plain Kadane on the doubled array is wrong: on `[1, 2, 3]` it happily returns
`1 + 2 + 3 + 1 + 2 + 3 = 12`, using every element twice. Limiting the length to `n` is possible
with a sliding-window minimum over prefix sums, but there is a much simpler idea.

## The key insight: a wrapping run is the total minus a middle run

Take any run that wraps. The elements it leaves out form a run in the middle that does *not*
wrap:

```array
label: nums
values: 4 -1 -6 2 3
highlight: 3 4 0
dim: 1 2
caption: wrapping run 2, 3, 4 = 9; left out: the middle run -1, -6 = -7
```

So `wrapping sum = total - middle sum`. The total is fixed (here `4 - 1 - 6 + 2 + 3 = 2`), so the
best wrapping run is the one whose left-out middle run has the **smallest** sum:
`2 - (-7) = 9`. Both halves of the problem are now ordinary subarray problems:

- the best run that doesn't wrap: the maximum subarray sum, by Kadane's algorithm;
- the best run that wraps: `total` minus the minimum subarray sum, by the same algorithm with
  `min` in place of `max`.

Kadane's algorithm keeps one number per position, the best sum of a run ending there: either the
element alone or the element added to the best run ending just before it
([running state in one pass](#/algo/learn/patterns/running-state-in-one-pass)). That's a
one-dimensional DP whose state is "the run ends here"
([one-dimensional DP](#/algo/learn/dynamic-programming/one-dimensional-dp)). Running both
versions side by side on Example 1:

```grid
collabels: 0 1 2 3 4
rowlabels: nums curMax bestMax curMin bestMin
4 -1 -6 2 3
4 3 -3 2 5
4 4 4 4 5
4 -1 -7 -5 -2
4 -1 -7 -7 -7
highlight: 2,4 4,4
caption: bestMax = 5 (no wrap: 2 + 3); bestMin = -7 (the middle run -1, -6)
```

The answer is `max(5, total - bestMin) = max(5, 2 + 7) = 9`.

## The trap: all negative numbers

On `[-4, -1, -7]` the smallest run is the whole array (-12), and `total - bestMin = -12 + 12 = 0`.
That 0 is the sum of the *empty* wrapping run, which leaves out everything; the problem doesn't
allow it. The non-wrapping maximum, -1, is the right answer.

This happens exactly when every number is negative: then `bestMax < 0`. If any element is
zero or positive, `bestMax >= 0`, and the empty run's 0 can never beat it, so the formula is safe.
So the rule is: if `bestMax < 0`, return `bestMax`.

## The solution

```solution
```

`cur_max` and `cur_min` start at 0 so that the first step gives `max(0 + x, x) = x`, the run
made of the first element alone. `best_max` and `best_min` start at `nums[0]`, a real run, not 0.

**Why it's correct.** The best circular run either doesn't wrap, and then it's at most
`best_max`, which is achieved; or it wraps, and then it is `total` minus a non-empty middle run
that doesn't wrap, so it's at most `total - best_min`. Conversely, `total - best_min` is the sum
of the elements outside the minimum run, which form a real circular run, unless the minimum run is
the whole array and leaves nothing. Then the value is 0: harmless if any element is zero or
positive (`best_max >= 0` already), and caught by the `best_max < 0` check otherwise.

## Complexity

- **Time: O(n).** One pass, a handful of comparisons per element.
- **Space: O(1).** Five numbers. In Java and C++ every sum is at most 9 × 10^8 in size, so `int`
  is enough.

## Pitfalls and variations

- **All negative.** Without the `best_max < 0` check the answer comes out as 0.
- **Kadane on the doubled array** counts elements twice. If you go that way, you need prefix sums
  of `nums + nums` and, for each end `j`, the smallest prefix sum among the last `n` positions: a
  sliding-window minimum, kept in O(1) per step with a
  [monotonic queue](#/algo/learn/patterns/stacks-and-monotonic-stacks). That's O(n) too, but
  longer to write.
- **Another O(n) solution: best prefix plus suffix.** Precompute, for every `i`, the best prefix
  sum of `nums[0..i]`. A wrapping run is a suffix starting at `j` plus a prefix ending before
  `j`, so scan `j` from the right with a running suffix sum
  ([prefix sums](#/algo/learn/patterns/prefix-sums-and-products)). It's correct but needs an
  extra array.
- **Return the run**: track where `cur_max` and `cur_min` start, as in plain Kadane. For a
  wrapping answer, the run is everything outside the minimum run.
- **Maximum product instead of sum**: products need both the largest and smallest values for a
  different reason (negatives flip the order); see
  [Maximum Product Subarray](#/algo/problem/a251_maximum_product_subarray).
- **Circular constraint in other DPs**: in
  [House Robber II](#/algo/problem/a249_house_robber_ii) the first and last houses are
  neighbours, and the fix there is to solve two straight streets. Both problems remove the
  wrap-around by reasoning about what the answer must leave out.
