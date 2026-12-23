You are given an integer array `nums` and a window size `k`. A window covering `k` consecutive
elements starts at the left end of `nums` and moves right one position at a time until it reaches
the right end.

Return a list with the largest element of each window, in order. There are `len(nums) - k + 1`
windows.

**Example 1**

```
Input:  nums = [4, 2, 12, 3, 8, 6, 1], k = 3
Output: [12, 12, 12, 8, 8]
```

The windows are `[4, 2, 12]`, `[2, 12, 3]`, `[12, 3, 8]`, `[3, 8, 6]` and `[8, 6, 1]`. The 12
stays the largest until the window moves past it.

```array
label: nums
values: 4 2 12 3 8 6 1
highlight: 2..4
caption: the third window, [12, 3, 8]: its maximum is 12
---
label: nums
values: 4 2 12 3 8 6 1
highlight: 3..5
caption: the fourth window has left the 12 behind: its maximum is 8
```

**Example 2**

```
Input:  nums = [9, 7, 5, 3], k = 2
Output: [9, 7, 5]
```

The values only fall, so each window's maximum is its first element.

**Example 3**

```
Input:  nums = [-3, -1, -7], k = 3
Output: [-1]
```

With `k = len(nums)` there is a single window, the whole array.

**Constraints**

- `1 <= k <= len(nums) <= 10^5`
- `-10^4 <= nums[i] <= 10^4`

**Follow-up:** taking the maximum of every window is O(n·k). Can you do it in O(n)?
