## Understand the problem

Every index splits the array into a left part, the element itself, and a right part. We want the
first index where the two parts have the same sum. The element at the split counts for neither
side, and an empty side sums to 0.

Laying out both sums for every index of Example 1 makes the answer visible:

```grid
collabels: 0 1 2 3 4
rowlabels: nums left right
2 4 1 3 3
0 2 6 7 10
11 7 6 3 0
highlight: 1,2 2,2
caption: left and right sums for each index: they meet at index 2
```

Edge cases worth saying out loud before coding (the
[clarify step](#/algo/learn/approach/clarify-and-work-examples)):

- `[7]` → `0`: both sides are empty, so both sums are 0.
- `[4, 0]` → `0`: the right side of index 0 is `[0]`, which sums to 0.
- `[0, 0, 0, 0]` → `0`: every index is a pivot, and we return the leftmost.
- `[1, -1]` → `-1`: the whole array sums to 0, yet no index balances.
- Negative numbers are allowed, so the left sum can shrink as well as grow. Nothing tells us
  which way to look; every index has to be checked.

## Brute force: add up both sides at every index

```python
for i in range(len(nums)):
    if sum(nums[:i]) == sum(nums[i + 1 :]):
        return i
return -1
```

Each index adds up n - 1 numbers, so this is **O(n²) time** and O(n) extra space for the slices.
For n = 2 × 10^4 that's 4 × 10^8 additions, and the slices copy just as many elements. The waste
is easy to see: moving one step right, the left sum gains one number and the right sum loses one,
yet the brute force adds everything again.

## The key insight: one running sum and the total

Keep `left`, the sum of everything before `i`, as a running total: after checking index `i`, add
`nums[i]` to it. That makes the left side O(1) per index.

The right side needs no running total of its own. Everything in the array is either on the left,
at `i`, or on the right, so

```
right = total - left - nums[i]
```

where `total` is the sum of the whole array, computed once up front. This is the
[prefix sums](#/algo/learn/patterns/prefix-sums-and-products) idea without storing the prefix
array: we only ever need the current prefix, so one variable carries it (the
[running state](#/algo/learn/patterns/running-state-in-one-pass) pattern).

Example 1 again, with `total = 13`:

```array
label: nums
values: 2 4 1 3 3
pointers: i=0
caption: left = 0, right = 13 - 0 - 2 = 11: no. Now left = 0 + 2 = 2
---
label: nums
values: 2 4 1 3 3
pointers: i=1
highlight: 0
caption: left = 2, right = 13 - 2 - 4 = 7: no. Now left = 2 + 4 = 6
---
label: nums
values: 2 4 1 3 3
pointers: i=2
highlight: 0 1
caption: left = 6, right = 13 - 6 - 1 = 6: equal, return 2
```

The loop never looks at indices 3 and 4: the first match is the leftmost pivot, so it can stop.

## The solution

```solution
```

Why it's correct: at the start of step `i`, `left` holds `nums[0] + ... + nums[i-1]`, because it
starts at 0 and each step adds exactly the element it just checked. The right side is then
`total - left - nums[i]` by definition. The loop checks indices in increasing order and returns
the first that balances, so it returns the leftmost pivot, or `-1` after checking all of them.

The order inside the loop is the one thing to get right: **check first, then add**. Adding
`nums[i]` before the check puts the pivot element on the left side.

## Complexity

- **Time: O(n).** One pass for the total (`sum` is that pass), one pass for the check, each O(1)
  per element.
- **Space: O(1).** Two integers. Building a full prefix array also works in O(n) time, but costs
  O(n) memory for no gain here.

## Pitfalls and variations

- **Updating `left` before the check**, which counts `nums[i]` on the left.
- **Forgetting the empty sides.** Index 0 with right sum 0, and the last index with left sum 0,
  are real pivots; special-casing them usually breaks them. The formula already handles both.
- **Returning the last pivot instead of the first.** A loop that records the answer and keeps
  going returns the rightmost one. Return as soon as one matches.
- **Comparing `2 * left + nums[i] == total`** is the same check with one subtraction fewer. It
  also shows why an odd `nums[i]` can't be a pivot when the total is even (the large hidden test
  with no pivot is built that way).
- **Overflow.** Here the sums stay below 2 × 10^7, so a 32-bit `int` is enough. With larger values
  or longer arrays, use 64-bit sums in Java and C++.
- **Many pivot queries on one array**, or "return every pivot": build the prefix array once
  (`prefix[i]` = sum of the first i elements), then index `i` is a pivot when
  `prefix[i] == prefix[n] - prefix[i + 1]`.
- **Split the array into two parts with equal sums** (no element left out) is a different
  question: look for a prefix equal to `total / 2`. Splitting a *set* into two equal halves,
  where any elements can go to either side, is the partition problem, solved with
  [dynamic programming](#/algo/learn/dynamic-programming/knapsack-and-coin-problems).
- The same "left part plus right part" view gives
  [Product of Array Except Self](#/algo/problem/a08_product_of_array_except_self), and the same
  running prefix, paired with a hash map, counts subarrays in
  [Subarray Sum Equals K](#/algo/problem/a103_subarray_sum_equals_k).
