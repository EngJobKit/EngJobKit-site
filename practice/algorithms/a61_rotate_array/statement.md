Given an integer array `nums` and a non-negative integer `k`, rotate the array to the right by
`k` steps. One step moves every element one position to the right, and the last element wraps
around to the front.

Change `nums` in place: the method returns nothing, and the test reads `nums` afterwards.

**Example 1**

```
Input:  nums = [10, 20, 30, 40, 50], k = 2
Output: [40, 50, 10, 20, 30]
```

After one step the array is `[50, 10, 20, 30, 40]`, after two `[40, 50, 10, 20, 30]`. The last
two elements have moved to the front.

```array
label: before
values: 10 20 30 40 50
highlight: 3 4
---
label: after
values: 40 50 10 20 30
highlight: 0 1
caption: every element moves k = 2 places right, wrapping around the end
```

**Example 2**

```
Input:  nums = [1, 2, 3], k = 4
Output: [3, 1, 2]
```

Three steps bring the array back to where it started, so four steps are the same as one.

**Example 3**

```
Input:  nums = [5, -1, 0, 9], k = 4
Output: [5, -1, 0, 9]
```

Rotating by the array's length changes nothing.

**Constraints**

- `1 <= len(nums) <= 10^5`
- `-10^9 <= nums[i] <= 10^9`
- `0 <= k <= 10^9`

**Follow-up:** copying into a second array is O(n) extra space. Can you rotate in place with
O(1) extra space?
