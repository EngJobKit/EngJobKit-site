You are given an integer array `nums` and start at index 0. `nums[i]` is the **maximum** length of
a jump from index `i`: from `i` you may jump to any index from `i + 1` up to `i + nums[i]`.

Return the fewest jumps that take you to the last index. The input always allows it: the last
index is reachable.

**Example 1**

```
Input:  nums = [3, 1, 4, 1, 1, 2, 1]
Output: 2
```

Jump 2 steps from index 0 to index 2, then 4 steps to the last index, 6. No single jump from
index 0 goes further than index 3.

```array
label: nums
values: 3 1 4 1 1 2 1
highlight: 0 2 6
caption: 0 → 2 → 6
```

**Example 2**

```
Input:  nums = [1, 1, 1, 1]
Output: 3
```

Every jump is one step long, so it takes three of them.

**Example 3**

```
Input:  nums = [3, 4, 1, 1, 1, 1]
Output: 2
```

Jumping the full 3 steps lands on a 1, and from there the end is still two jumps away. Jumping
just 1 step lands on the 4, which reaches the last index in one more jump.

**Constraints**

- `1 <= len(nums) <= 2 * 10^4`
- `0 <= nums[i] <= 10^5`
- The last index can be reached from index 0.
