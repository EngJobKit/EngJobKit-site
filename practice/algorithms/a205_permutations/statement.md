You are given a list `nums` of distinct integers. Return every permutation of it: every way to
arrange all of its elements in a row.

Order matters inside a permutation, so `[0, 7]` and `[7, 0]` are two different permutations and
both belong in the answer. Return the permutations themselves in any order.

**Example 1**

```
Input:  nums = [5, -2, 8]
Output: [[5, -2, 8], [5, 8, -2], [-2, 5, 8], [-2, 8, 5], [8, 5, -2], [8, -2, 5]]
```

Any of the three numbers can go first, either of the other two second, and the last one is what
is left: 3 × 2 × 1 = 6 permutations.

```grid
collabels: 1st 2nd 3rd
5 -2 8
5 8 -2
-2 5 8
-2 8 5
8 5 -2
8 -2 5
caption: the 6 arrangements of [5, -2, 8], one per row
```

**Example 2**

```
Input:  nums = [0, 7]
Output: [[0, 7], [7, 0]]
```

**Example 3**

```
Input:  nums = [4]
Output: [[4]]
```

A single number has one arrangement.

**Constraints**

- `1 <= len(nums) <= 6`
- `-10 <= nums[i] <= 10`
- The integers in `nums` are all different.
