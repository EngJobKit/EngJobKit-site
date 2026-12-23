Given an integer array `nums`, return `True` if it contains three values that strictly increase
from left to right: indices `i < j < k` with `nums[i] < nums[j] < nums[k]`. The three don't have to
be next to each other. Return `False` if no such triple exists.

**Example 1**

```
Input:  nums = [5, 1, 6, 2, 7]
Output: True
```

For example 1 < 2 < 7, at indices 1, 3 and 4. (5 < 6 < 7 works too.)

```array
label: nums
values: 5 1 6 2 7
highlight: 1 3 4
caption: 1, 2, 7: increasing, in index order, with gaps allowed
```

**Example 2**

```
Input:  nums = [3, 4, 1, 2]
Output: False
```

There are increasing pairs, 3 < 4 and 1 < 2, but no value after either pair is larger than its
second value.

**Example 3**

```
Input:  nums = [4, 5, 1, 0, 6]
Output: True
```

4 < 5 < 6. The smaller values 1 and 0 in between don't break it.

**Constraints**

- `1 <= len(nums) <= 5 × 10^5`
- `-2^31 <= nums[i] <= 2^31 - 1`

**Follow-up:** can you do it in O(n) time and O(1) extra space?
