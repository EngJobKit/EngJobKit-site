## Understand the problem

We return a *node*, and with it everything below it: the tests read the answer as a whole
subtree. If `val` isn't in the tree, the answer is `None` (written `[]`).

The tree is a binary search tree, and the rule holds for whole subtrees, not just for a node's two
children: every value anywhere in the left subtree of 8 is less than 8. That is what makes a fast
search possible. Searching for 5 in Example 1 takes three comparisons:

```tree
values: 8 3 12 1 5 10 15
highlight: 8
caption: 5 < 8: 5 can only be in the left subtree
---
values: 8 3 12 1 5 10 15
highlight: 3
dim: 12 10 15
caption: 5 > 3: go right. The whole right half of the tree is already ruled out
---
values: 8 3 12 1 5 10 15
highlight: 5
dim: 12 10 15 1
caption: found: return the node holding 5 (a leaf, so the answer is [5])
```

Edge cases: `val` at the root returns the whole tree; a value smaller than everything walks down
the left edge and falls off; a single-node tree either matches or doesn't.

## Brute force: look everywhere

Ignore the ordering and visit every node until one holds `val`:

```python
def search_everywhere(node, val):
    if node is None or node.val == val:
        return node
    return search_everywhere(node.left, val) or search_everywhere(node.right, val)
```

It works on any binary tree, and that is the problem: it never uses the BST rule, so it costs
O(n), visiting up to every node when `val` is absent.

## The key insight: one comparison discards a subtree

At any node there are three cases. `val` equals the node's value: done. `val` is smaller: by the
BST rule nothing in the right subtree can match, so only the left subtree is left to search.
`val` is larger: only the right subtree. Each step goes down one level and discards everything on
the other side, just as [binary search](#/algo/learn/patterns/binary-search) halves a sorted array.

Example 2 searches for 6, which isn't there:

```tree
values: 8 3 12 1 5 10 15
highlight: 8 3 5
dim: 12 10 15 1
caption: 6 < 8 left, 6 > 3 right, 6 > 5 right: 5 has no right child, so 6 is absent
```

Three comparisons decide it, and the walk never touches 1, 10, 12 or 15. In general the walk
visits one node per level, so it costs the height h of the tree:

| Tree with n nodes | Height | Comparisons, worst case |
|---|---|---|
| Balanced | about log₂ n | about 13 for 5,000 nodes |
| Random insertion order | about 2 to 3 · log₂ n | a few dozen |
| A stick (values inserted in sorted order) | n − 1 | n |

## The solution

```solution
```

Why it is correct: the loop keeps one promise, "if `val` is in the tree, it is in the subtree
rooted at `node`". It holds at the start (`node` is the root), and each step keeps it, because
the BST rule says the discarded subtree can't contain `val`. The loop ends either at the node
holding `val`, or at `None`: an empty subtree, so `val` isn't in the tree.

The same thing recursively, which reads closer to the definition:

```python
class Solution:
    def searchBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        if root is None or root.val == val:
            return root
        if val < root.val:
            return self.searchBST(root.left, val)
        return self.searchBST(root.right, val)
```

Each call makes at most one more call, so this is the same walk; it just keeps one stack frame per
level. The loop needs no stack at all, which is why it is the version to write.

These tests can't tell the O(h) walk from the O(n) search everywhere: building the input tree and
writing out the answer already take O(n), and a full traversal of 5,000 nodes takes about a
millisecond. An interviewer will still expect the walk, and will ask its cost.

## Complexity

- **Time: O(h)**, one comparison per level: O(log n) for a balanced tree, O(n) for a stick. See
  the [binary search trees](#/algo/learn/data-structures/binary-search-trees) table.
- **Space: O(1)** for the loop. The recursive version uses O(h) for its call stack.

## Pitfalls and variations

- **Returning the value, or `True`.** The method returns the node, so the caller gets the subtree.
- **Searching both sides.** Recursing into both children "to be safe" turns the O(h) walk back
  into an O(n) traversal.
- **A missing `return`** in front of the recursive calls finds the node and then returns `None`.
- **Building a copy** of the subtree costs O(size of the subtree) for nothing; the original node
  already has its subtree attached.
- **Duplicates.** Here the values are distinct. If a tree allows equal values, ask which side they
  go on (often the right), since the search must follow the same rule.
- **Insert into a BST** is the same walk: go down until the child slot where `val` belongs is
  `None`, and hang a new node there.
- **[Delete Node in a BST](#/algo/problem/a191_delete_node_in_a_bst)** starts with this search,
  then repairs the tree around the node it removes.
- **Closest value, floor and ceiling** are the same walk, remembering the best candidate seen on
  the way down. **Validate a BST** passes an allowed range down instead of comparing each node
  only with its children.
