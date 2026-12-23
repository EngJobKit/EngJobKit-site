A row of bars stands side by side with no gaps between them. Bar `i` is 1 wide and `height[i]`
tall (a height of 0 is a gap in the row). Rain falls on the bars and collects wherever it is
held in on both sides by taller bars; anything that can run off either end of the row is lost.

Return the total amount of water the row holds, counting one unit for each 1 × 1 square of water.

**Example 1**

```
Input:  height = [3, 0, 1, 0, 4, 1, 2]
Output: 9
```

Between the 3 and the 4, the water rises to 3, the lower of the two: 3 + 2 + 3 = 8 units over
bars 1 to 3. Between the 4 and the last bar it rises to 2: 1 more unit over bar 5.

```grid
collabels: 0 1 2 3 4 5 6
rowlabels: 4 3 2 1
_ _ _ _ x _ _
x ~ ~ ~ x _ _
x ~ ~ ~ x ~ x
x ~ x ~ x x x
highlight: 1,1 1,2 1,3 2,1 2,2 2,3 2,5 3,1 3,3
caption: x is a bar, ~ is water: 9 squares of water
```

**Example 2**

```
Input:  height = [1, 2, 3, 2, 1]
Output: 0
```

A hill holds nothing: from every bar, the water can run downhill off one end.

**Example 3**

```
Input:  height = [4, 1, 3, 1, 5]
Output: 7
```

The 4 and the 5 hold water up to 4. It covers the middle bar too: 3 + 1 + 3 = 7.

**Constraints**

- `1 <= len(height) <= 2 * 10^4`
- `0 <= height[i] <= 10^5`
