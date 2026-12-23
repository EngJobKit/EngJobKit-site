In the list `nums`, every value appears exactly twice, except one value, which appears only once.
Return that value.

**Example 1**

```
Input:  nums = [7, 3, 5, 3, 7]
Output: 5
```

7 and 3 appear twice each; 5 appears once.

```array
label: nums
values: 7 3 5 3 7
highlight: 2
caption: the pairs can be anywhere in the list, not side by side
```

**Example 2**

```
Input:  nums = [-4, 9, 9]
Output: -4
```

**Example 3**

```
Input:  nums = [12]
Output: 12
```

**Constraints**

- `1 <= len(nums) <= 3 * 10^4`
- `-3 * 10^4 <= nums[i] <= 3 * 10^4`
- Every value appears exactly twice, except one value, which appears once.

**Follow-up:** can you do it in O(n) time with only O(1) extra space?
