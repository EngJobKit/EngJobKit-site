A hiker walks a trail with `n + 1` checkpoints, numbered `0` to `n`, and starts at checkpoint 0
at altitude 0. You are given `gain`, a list of `n` integers, where `gain[i]` is the change in
altitude from checkpoint `i` to checkpoint `i + 1` (negative means downhill).

Return the highest altitude the hiker reaches at any checkpoint, including the start.

**Example 1**

```
Input:  gain = [3, -1, 4, -6, 2]
Output: 6
```

The altitudes at the checkpoints are 0, 3, 2, 6, 0 and 2. The highest is 6, at checkpoint 3.

```grid
collabels: 0 1 2 3 4 5
rowlabels: gain altitude
_ 3 -1 4 -6 2
0 3 2 6 0 2
highlight: 1,3
caption: each altitude is the one before it plus the gain between them
```

**Example 2**

```
Input:  gain = [-2, -3, 1]
Output: 0
```

The altitudes are 0, -2, -5 and -4: the trail never climbs above the start.

**Example 3**

```
Input:  gain = [1, 1, -5, 2, 3, 1]
Output: 3
```

The altitudes are 0, 1, 2, -3, -1, 2 and 3. The highest point is the last checkpoint.

**Constraints**

- `1 <= len(gain) <= 2 × 10^4`
- `-100 <= gain[i] <= 100`
