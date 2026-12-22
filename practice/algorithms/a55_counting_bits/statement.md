Write every whole number from 0 to `n` in binary, and count the 1s in each.

Return a list `counts` of length `n + 1`, where `counts[i]` is the number of 1s in the binary form
of `i`.

**Example 1**

```
Input:  n = 6
Output: [0, 1, 1, 2, 1, 2, 2]
```

```grid
collabels: 0 1 2 3 4 5 6
rowlabels: "bit 2" "bit 1" "bit 0" count
0 0 0 0 1 1 1
0 0 1 1 0 0 1
0 1 0 1 0 1 0
0 1 1 2 1 2 2
highlight: 0,5 2,5 3,5
caption: each column is a number: 5 is 101 in binary, which has two 1s
```

**Example 2**

```
Input:  n = 0
Output: [0]
```

The list always starts with 0 itself, which has no 1s.

**Example 3**

```
Input:  n = 9
Output: [0, 1, 1, 2, 1, 2, 2, 3, 1, 2]
```

7 is 111, with three 1s, and 8 is 1000, with only one.

**Constraints**

- `0 <= n <= 10^5`

**Follow-up:** counting each number's bits from scratch takes a step per bit. Can you fill the whole
list in O(n), with a constant amount of work per number and no built-in bit counter?
