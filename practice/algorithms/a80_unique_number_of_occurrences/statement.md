Given an integer array `arr`, count how many times each distinct value occurs. Return `True` if
no two different values occur the same number of times, and `False` otherwise.

**Example 1**

```
Input:  arr = [4, 4, 4, 9, 9, 2]
Output: True
```

4 occurs three times, 9 twice and 2 once: the counts 3, 2 and 1 are all different.

```grid
collabels: 4 9 2
rowlabels: count
3 2 1
caption: one count per distinct value, and no count repeats
```

**Example 2**

```
Input:  arr = [5, 7, 7, 5]
Output: False
```

5 and 7 both occur twice.

**Example 3**

```
Input:  arr = [1, 2, 3]
Output: False
```

Every value occurs once, so the count 1 is shared by three values.

**Constraints**

- `1 <= len(arr) <= 1000`
- `-1000 <= arr[i] <= 1000`
