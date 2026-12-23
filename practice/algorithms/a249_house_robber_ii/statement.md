The houses on a street form a ring: `nums[i]` is the money in house `i`, house `i` is next to
houses `i - 1` and `i + 1`, and the last house is next to the first. Each pair of neighbouring
houses shares an alarm, so robbing two neighbours calls the police.

Return the most money you can rob without robbing two neighbouring houses.

**Example 1**

```
Input:  nums = [3, 6, 4]
Output: 6
```

With three houses in a ring, every house is next to both others, so only one can be robbed.

**Example 2**

```
Input:  nums = [5, 1, 1, 5]
Output: 6
```

On a straight street the two 5s would give 10, but here the first and last houses are
neighbours. The best is one 5 and the 1 across from it.

**Example 3**

```
Input:  nums = [6, 1, 2, 7, 5, 3, 4]
Output: 16
```

Rob houses 0, 3 and 5: `6 + 7 + 3 = 16`. Houses 0, 2, 4 and 6 would give 17, but house 6 is next
to house 0.

```ring
nodes: 6@0 1@51 2@103 7@154 5@206 3@257 4@309
highlight: 6 7 3
caption: the houses clockwise from house 0 at the top; robbed ones highlighted
```

**Constraints**

- `1 <= len(nums) <= 100`
- `0 <= nums[i] <= 1000`
