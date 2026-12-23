Arrange the permutations of a list of integers in **lexicographic order**, the way a dictionary
orders words: compare two arrangements at the first position where they differ, and the one with
the smaller value there comes first. For the values 1, 2 and 3 the order is `[1, 2, 3]`,
`[1, 3, 2]`, `[2, 1, 3]`, `[2, 3, 1]`, `[3, 1, 2]`, `[3, 2, 1]`.

Given `nums`, rearrange it into the **next** permutation in that order: the smallest arrangement
of the same values that is larger than the current one. If `nums` is already the largest
arrangement, there is no next one: wrap round to the smallest, which is the values in
increasing order. Equal values count as identical, so `[1, 1, 2]` has only three arrangements.

Change `nums` in place, using O(1) extra memory. The method returns nothing; the tests read
`nums` after the call.

**Example 1**

```
Input:  nums = [2, 4, 3, 1]
Output: [3, 1, 2, 4]
```

No arrangement starting with 2 is larger than `[2, 4, 3, 1]`, because `4, 3, 1` is already the
largest order of those three values. So the first value must grow, by as little as possible, to
3, and the rest go in increasing order.

```array
label: nums
values: 2 4 3 1
highlight: 1..3
caption: 4 3 1 can't get any larger, so the 2 must change
---
label: next
values: 3 1 2 4
highlight: 0
caption: the 2 becomes the next larger value, 3; then 1 2 4, smallest first
```

**Example 2**

```
Input:  nums = [5, 4, 2, 1]
Output: [1, 2, 4, 5]
```

The values are in decreasing order, the largest arrangement, so the answer wraps round to the
smallest.

**Example 3**

```
Input:  nums = [1, 3, 3, 2]
Output: [2, 1, 3, 3]
```

The two 3s are interchangeable. `3, 3, 2` is the largest order of the last three values, so the
1 grows to the next larger value, 2, and the rest, `1, 3, 3`, go in increasing order.

**Constraints**

- `1 <= len(nums) <= 100`
- `0 <= nums[i] <= 100`
