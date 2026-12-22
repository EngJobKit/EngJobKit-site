The numbers in `nums` are arranged in a circle: after the last element comes the first one again.

For each position `i`, walk forwards from `i`, carrying on past the end of the list to the start,
until you meet a number **strictly greater** than `nums[i]`. That is the next greater element of
`i`. If you get all the way round without meeting one, the answer for `i` is `-1`.

Return a list with the answer for every position.

**Example 1**

```
Input:  nums = [3, 8, 4, 1, 6]
Output: [8, -1, 6, 6, 8]
```

3 meets 8 straight away. 4 and 1 both meet 6. For the 6 at the end, the walk goes round to the
start: 3 is too small, then comes 8. Nothing is greater than 8.

```array
label: nums
values: 3 8 4 1 6
pointers: i=4
highlight: 1
caption: from the 6, go round to the start: past 3, then 8 is greater
```

**Example 2**

```
Input:  nums = [9, 7, 5, 2]
Output: [-1, 9, 9, 9]
```

Nothing to the right helps anyone here. Every answer is found after going round.

**Example 3**

```
Input:  nums = [4, 4, 4]
Output: [-1, -1, -1]
```

An equal number isn't greater.

**Constraints**

- `1 <= len(nums) <= 10^5`
- `0 <= nums[i] <= 10^9`
