A flowerbed is a row of plots, written as a list `flowerbed` where `1` is a plot with a flower and
`0` an empty plot. Flowers planted in neighboring plots compete for water, so no two flowers may
ever sit side by side. The bed you are given already follows that rule.

Return `True` if you can plant `n` more flowers in empty plots without breaking the rule, and
`False` otherwise. The plots at the two ends have only one neighbor each.

**Example 1**

```
Input:  flowerbed = [0, 0, 1, 0, 0, 0, 1], n = 2
Output: True
```

Plot 0 is free on both sides (its left side is the edge of the bed), and so is plot 4.

```array
label: flowerbed
values: 0 0 1 0 0 0 1
highlight: 0 4
caption: new flowers fit in plots 0 and 4
```

**Example 2**

```
Input:  flowerbed = [1, 0, 0, 0, 0, 1], n = 2
Output: False
```

Four empty plots sit between the two flowers, but only one new flower fits among them: plot 2 or
plot 3, not both.

**Example 3**

```
Input:  flowerbed = [0, 0], n = 1
Output: True
```

Either plot works, because the edges of the bed count as empty.

**Constraints**

- `1 <= len(flowerbed) <= 2 × 10^4`
- Each `flowerbed[i]` is `0` or `1`, and no two `1`s are adjacent.
- `0 <= n <= len(flowerbed)`
