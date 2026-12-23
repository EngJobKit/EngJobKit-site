Picture a binary tree drawn on a page, and yourself standing off its right-hand edge looking
left. On each level you see only the node furthest to the right; everything behind it is hidden.
Given the `root`, return the values you can see, from the top level to the bottom one.

Trees are written in level order: the root, then each level left to right, with `None` where a
child is missing. Children of missing nodes are not listed.

**Example 1**

```
Input:  root = [8, 3, 5, None, 6, None, 2]
Output: [8, 5, 2]
```

On the second level 5 hides 3, and on the third 2 hides 6.

```tree
values: 8 3 5 null 6 null 2
highlight: 8 5 2
caption: seen from the right: 8, 5, 2
```

**Example 2**

```
Input:  root = [1, 2, 3, 4, None, None, None, 7]
Output: [1, 3, 4, 7]
```

The right side stops after 3. Below that, nothing stands in front of 4 and 7, so they are seen
even though they are on the left.

```tree
values: 1 2 3 4 null null null 7
highlight: 1 3 4 7
caption: 4 and 7 are the rightmost nodes of their levels
```

**Example 3**

```
Input:  root = []
Output: []
```

**Constraints**

- The tree has between 0 and 10^4 nodes and is at most 1,000 levels deep.
- `-100 <= Node.val <= 100`
