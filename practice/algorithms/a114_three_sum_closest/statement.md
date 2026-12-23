Given an integer array `nums` and an integer `target`, choose three numbers at three different
positions of `nums` so that their sum is as close to `target` as possible. Return that **sum**.

The inputs are chosen so that exactly one sum is closest: no two different sums are equally far
from `target`. (Several triples may still add up to that one sum.)

**Example 1**

```
Input:  nums = [-3, 5, 1, 8, -6], target = 4
Output: 3
```

No three numbers add up to exactly 4. Two triples make 3, which is 1 away: `-6 + 1 + 8` and
`-3 + 1 + 5`. No triple makes 5, and every other sum is further away.

```array
label: nums
values: -3 5 1 8 -6
highlight: 2 3 4
caption: -6 + 1 + 8 = 3, one away from the target 4
```

**Example 2**

```
Input:  nums = [4, 0, 7, 2], target = 13
Output: 13
```

`4 + 7 + 2` hits the target exactly, and nothing is closer than that.

**Example 3**

```
Input:  nums = [1, 1, 1], target = -5
Output: 3
```

There is only one triple, so its sum is the answer however far it is from the target.

**Constraints**

- `3 <= len(nums) <= 500`
- `-1000 <= nums[i] <= 1000`
- `-10^4 <= target <= 10^4`
- Exactly one sum is closest to `target`.
