You are given a sorted array `nums` of distinct integers. Summarize it as the shortest list of
ranges that covers exactly the numbers in `nums`, in increasing order. A range from `a` to `b`
covers every integer `a, a + 1, ..., b`, and is written:

- `"a->b"` if `a != b`
- `"a"` if `a == b`

Return the list of range strings.

**Example 1**

```
Input:  nums = [1, 2, 3, 7, 9, 10]
Output: ["1->3", "7", "9->10"]
```

1, 2 and 3 are consecutive, 7 stands alone, and 9 and 10 are consecutive.

```array
label: nums
values: 1 2 3 7 9 10
highlight: 0..2 4..5
caption: runs of consecutive numbers: 1 to 3, then 7 alone, then 9 to 10
```

**Example 2**

```
Input:  nums = [-3, -2, 0, 2, 3, 4]
Output: ["-3->-2", "0", "2->4"]
```

Negative numbers keep their minus sign inside the range string.

**Example 3**

```
Input:  nums = []
Output: []
```

No numbers, no ranges.

**Constraints**

- `0 <= len(nums) <= 10^5`
- `-2^31 < nums[i] < 2^31`
- `nums` is sorted in increasing order, and its values are distinct.
