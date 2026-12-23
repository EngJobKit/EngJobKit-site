Given an integer array `nums` of length `n`, return its majority element: the value that appears
**more than** `n / 2` times. The input always has one.

**Example 1**

```
Input:  nums = [5, 1, 5]
Output: 5
```

5 appears twice out of three.

**Example 2**

```
Input:  nums = [3, 8, 8, 3, 8, 3, 8]
Output: 8
```

8 appears four times out of seven, and 3 three times. The majority doesn't have to come first or
appear in a block.

```array
label: nums
values: 3 8 8 3 8 3 8
highlight: 1 2 4 6
caption: 4 of the 7 elements are 8: more than half
```

**Example 3**

```
Input:  nums = [-4]
Output: -4
```

One element out of one is more than half.

**Constraints**

- `1 <= n <= 5 * 10^4`
- `-10^9 <= nums[i] <= 10^9`
- A value appearing more than `n / 2` times always exists.

**Follow-up:** a hash map of counts is O(n) time and O(n) space. Can you solve it in O(n) time and
O(1) extra space?
