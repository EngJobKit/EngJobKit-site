A histogram is drawn as a row of bars standing on the same line, side by side with no gaps. Bar `i`
is 1 wide and `heights[i]` tall; a height of 0 leaves an empty place.

Return the area of the largest rectangle that fits inside the bars. Its sides are horizontal and
vertical, and it may cover part of a bar's height, but no part of it may stick out above a bar it
passes through.

**Example 1**

```
Input:  heights = [3, 1, 4, 5, 4, 2]
Output: 12
```

The best rectangle is 4 tall and covers bars 2, 3 and 4: 4 × 3 = 12. It uses only 4 of bar 3's 5.

```grid
collabels: 0 1 2 3 4 5
rowlabels: 5 4 3 2 1
_ _ _ x _ _
_ _ x x x _
x _ x x x _
x _ x x x x
x x x x x x
highlight: 1,2 1,3 1,4 2,2 2,3 2,4 3,2 3,3 3,4 4,2 4,3 4,4
caption: heights = [3, 1, 4, 5, 4, 2]: the largest rectangle has area 12
```

**Example 2**

```
Input:  heights = [5, 2, 2, 2, 2]
Output: 10
```

Low and wide wins: 2 tall across all five bars is 10, while the tall bar alone is only 5.

**Example 3**

```
Input:  heights = [3, 3, 0, 5]
Output: 6
```

No rectangle can cross the empty place. The first two bars give 3 × 2 = 6, and the last gives 5.

**Constraints**

- `1 <= len(heights) <= 10^5`
- `0 <= heights[i] <= 10^4`
