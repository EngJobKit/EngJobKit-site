Design a way to turn a binary tree into a string and back. Write two methods on `Solution`:

- `serialize(root)` returns a string that describes the tree.
- `deserialize(data)` takes a string made by `serialize` and builds the same tree again, with new
  nodes, and returns its root.

The format is yours to choose. The only requirement is that `deserialize(serialize(root))` gives
back a tree with the same shape and the same value in every position, for every tree.

**How this is tested.** A test can't look inside your string, so the tests call one more method,
which you also write:

```python
def roundTrip(self, root: TreeNode | None) -> TreeNode | None:
    return self.deserialize(self.serialize(root))
```

and check that the tree it returns is the tree they passed in. (Returning `root` itself would
pass, but it isn't an answer: in an interview, the two halves are what gets judged.)

Trees are written in level order: the root, then each level left to right, with `None` where a
child is missing.

**Example 1**

```
Input:  root = [6, -3, 10, None, 7, 9]
Output: [6, -3, 10, None, 7, 9]
```

One possible format writes the values in pre-order with `#` for each missing child:
`"6,-3,#,7,#,#,10,9,#,#,#"`. Reading it back in the same order rebuilds the tree.

```tree
values: 6 -3 10 null 7 9
caption: the tree must come back with the same shape and values
```

**Example 2**

```
Input:  root = []
Output: []
```

The empty tree needs a string too, and must come back empty.

**Example 3**

```
Input:  root = [5, 5, None, 5]
Output: [5, 5, None, 5]
```

The values repeat, so the shape must be recorded explicitly: here each 5 is the left child of the
one above.

**Constraints**

- The tree has between 0 and 10^4 nodes and is at most 1,000 levels deep.
- `-1000 <= Node.val <= 1000`
