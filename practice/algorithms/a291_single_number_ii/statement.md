Every value in `nums` appears exactly three times, except one value, which appears only once.
Return that value.

**Example 1**

```
Input:  nums = [6, 1, 6, 6]
Output: 1
```

6 appears three times and 1 once.

**Example 2**

```
Input:  nums = [-2, 5, 5, -2, -7, 5, -2]
Output: -7
```

```array
label: nums
values: -2 5 5 -2 -7 5 -2
highlight: 4
caption: -2 and 5 appear three times each, in any order; -7 appears once
```

The numbers can be negative, and the three copies of a value needn't be next to each other.

**Example 3**

```
Input:  nums = [42]
Output: 42
```

A list of one number: there are no triples at all.

**Constraints**

- `1 <= len(nums) <= 3 * 10^4`, and `len(nums)` is one more than a multiple of 3
- `-2^31 < nums[i] < 2^31`
- Exactly one value appears once; every other value appears exactly three times.

**Follow-up:** solve it in O(n) time with O(1) extra space: a few variables, no dict or set, and
no sorting. The tests can't measure space, so they accept a dict of counts too.
