Given an integer array `nums` and an integer `val`, remove every occurrence of `val` from `nums`
in place, and return `k`, the number of elements that are not equal to `val`.

After the call, the first `k` elements of `nums` must be exactly the elements that aren't `val`,
in any order. What the rest of the array holds doesn't matter. The tests check `nums` after the
call: they work out `k` themselves and compare the first `k` elements, ignoring their order.

**Example 1**

```
Input:  nums = [4, 1, 4, 2, 4], val = 4
Output: k = 2, nums = [1, 2, _, _, _]
```

Two elements aren't 4. `_` marks a slot whose value doesn't matter, and `[2, 1, _, _, _]` is
accepted too.

```array
label: nums
values: 4 1 4 2 4
dim: 0 2 4
caption: before: the three 4s are removed
---
label: nums
values: 1 2 _ _ _
highlight: 0 1
caption: after: the k = 2 kept values fill the front
```

**Example 2**

```
Input:  nums = [0, 3, 3, 7, 1, 3, 9], val = 3
Output: k = 4, nums = [0, 7, 1, 9, _, _, _]
```

Any order of `0, 7, 1, 9` in the first four slots is accepted.

**Example 3**

```
Input:  nums = [5, 6], val = 8
Output: k = 2, nums = [5, 6]
```

`val` doesn't appear, so nothing is removed.

**Constraints**

- `0 <= len(nums) <= 5 * 10^4`
- `0 <= nums[i] <= 100` and `0 <= val <= 100`
- Use O(1) extra memory: change `nums` itself rather than building a new list.
