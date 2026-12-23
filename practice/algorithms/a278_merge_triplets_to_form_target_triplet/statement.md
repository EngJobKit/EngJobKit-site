You are given a list `triplets`, where each `triplets[i] = [a_i, b_i, c_i]` is a list of three
integers, and a `target = [x, y, z]`.

You may repeat this merge as many times as you like, including not at all: pick two different
indices `i` and `j`, and replace `triplets[j]` with

```
[max(a_i, a_j), max(b_i, b_j), max(c_i, c_j)]
```

Return `True` if some sequence of merges can make `target` appear as one of the triplets, and
`False` otherwise.

**Example 1**

```
Input:  triplets = [[1, 4, 2], [3, 1, 2], [2, 2, 6], [3, 2, 1]], target = [3, 4, 2]
Output: True
```

Merge `[1, 4, 2]` into `[3, 1, 2]`: the second triplet becomes `[3, 4, 2]`.

```grid
collabels: a b c
rowlabels: "[1,4,2]" "[3,1,2]" "[2,2,6]" "[3,2,1]" target
1 4 2
3 1 2
2 2 6
3 2 1
3 4 2
highlight: 0,1 0,2 1,0
dim: 2,0 2,1 2,2
caption: [2,2,6] can't help: its 6 is above the target's 2
```

**Example 2**

```
Input:  triplets = [[2, 5, 1], [4, 1, 3]], target = [4, 5, 2]
Output: False
```

The only triplet with a 4 in front also has a 3 at the end, and merging it in anywhere would
leave a value of at least 3 there for good.

**Example 3**

```
Input:  triplets = [[6, 1, 1], [1, 6, 1], [1, 1, 6], [7, 6, 6]], target = [6, 6, 6]
Output: True
```

Merge the first triplet into the second, giving `[6, 6, 1]`, then that into the third, giving
`[6, 6, 6]`. It takes three of the original triplets; `[7, 6, 6]` can't be used.

**Constraints**

- `1 <= len(triplets) <= 10^5`
- `len(triplets[i]) == len(target) == 3`
- `1 <= a_i, b_i, c_i, x, y, z <= 1000`
