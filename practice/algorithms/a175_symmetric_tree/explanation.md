## Understand the problem

Hold the tree up to a mirror placed on a vertical line through the root. The root stays where it
is; everything on the left swaps with what is on the right, at every level. The tree is
symmetric when the reflection is the same tree, values and shape.

So the question is about **pairs** of nodes: each node on the left side must face a node with
the same value on the right side, at the mirrored position. Mirroring reverses left and right at
every step down, so the left child's left child faces the right child's right child, and the
left child's right child faces the right child's left child.

```tree
values: 7 4 4 9 6 6 9
highlight: 4
caption: the root's children face each other: 4 and 4
---
values: 7 4 4 9 6 6 9
highlight: 9
caption: the outer pair: left's left (9) faces right's right (9)
---
values: 7 4 4 9 6 6 9
highlight: 6
caption: the inner pair: left's right (6) faces right's left (6)
```

Edge cases: the empty tree and a single node are symmetric. A root with one child is not. And
gaps count as much as values: in Example 2 the values on each level read the same both ways, but
the two 4s are both right children, so the shape isn't symmetric.

## Brute force

Two ways that work but do more than they need to:

- **Mirror a copy and compare.** Build the mirror image of the tree (the same recursion as
  [Invert Binary Tree](#/algo/problem/a24_invert_binary_tree), but on a copy), then check it is
  the [same tree](#/algo/problem/a23_same_tree) as the original. O(n) time, but O(n) extra
  memory for the copy, and the whole copy is built even when the root's two children already
  differ.
- **Compare level lists with gaps.** Walk the tree level by level, writing `None` for each
  missing child of a real node, and check that every level reads the same backwards. Correct,
  and O(n), but it stores whole levels, and it is easy to get wrong by leaving out the `None`s.

Neither is slow. What the interviewer is after is the direct comparison below: O(n) time, no
copy, and it stops at the first mismatch.

## The key insight: compare the two halves crosswise

The tree is symmetric exactly when its left subtree is the mirror image of its right subtree.
"Is tree `a` the mirror of tree `b`?" has a recursive answer with four cases:

```mermaid
flowchart TD
  S["is_mirror(a, b)"] --> A{"both None?"}
  A -- yes --> T["True"]:::good
  A -- no --> B{"exactly one None?"}
  B -- yes --> F1["False: the shapes differ"]:::bad
  B -- no --> C{"a.val == b.val?"}
  C -- no --> F2["False: the values differ"]:::bad
  C -- yes --> R["is_mirror(a.left, b.right)<br/>and is_mirror(a.right, b.left)"]:::accent
```

This is [Same Tree](#/algo/problem/a23_same_tree) with the children crossed: the outer pair
`(a.left, b.right)` and the inner pair `(a.right, b.left)`.

On Example 3, `[6, 2, 2, 1, 3, 1, 3]`:

| Call | Case | Result |
|---|---|---|
| `is_mirror(2, 2)` | values match | check the outer pair first |
| `is_mirror(1, 3)` | values differ | `False` |

`False` travels straight back up, and because `and` short-circuits, the inner pair (3 and 1) is
never compared.

```tree
values: 6 2 2 1 3 1 3
dim: 6 2
caption: the bottom row reads 1 3 1 3: its outer pair is 1 and 3, a mismatch
```

## The solution

```solution
```

Why it is correct, by induction on the size of the two trees: two empty trees mirror each other,
and an empty tree doesn't mirror a non-empty one. Two non-empty trees are mirror images exactly
when their roots are equal, `a`'s left subtree mirrors `b`'s right subtree, and `a`'s right
mirrors `b`'s left, which the smaller calls decide.

The two `None` checks must come before reading `a.val`: when one tree runs out before the other,
the missing node has no value to read.

### Without recursion

The same pairs can go through a queue (or a stack: the order doesn't matter, only that every pair
gets checked):

```python
from collections import deque


class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        if root is None:
            return True
        pairs = deque([(root.left, root.right)])
        while pairs:
            a, b = pairs.popleft()
            if a is None and b is None:
                continue
            if a is None or b is None or a.val != b.val:
                return False
            pairs.append((a.left, b.right))  # the outer pair
            pairs.append((a.right, b.left))  # the inner pair
        return True
```

## Complexity

- **Time: O(n).** Each node is in at most one pair, and each pair is O(1) work. A mismatch can end
  the walk much earlier.
- **Space: O(h)** for the recursion, h being the height: O(log n) for a balanced tree, O(n) for a
  tall thin one. The queue version holds up to a level's worth of pairs, O(w) for width w. See
  [the call stack](#/algo/learn/complexity/the-call-stack).

## Pitfalls and variations

- **Not crossing the children.** `is_mirror(a.left, b.left)` checks that the two halves are equal
  copies, not mirror images: `[1, 2, 2, 3, 4, 3, 4]` would pass.
- **Level values without the gaps** pass Example 2, which isn't symmetric.
- **An in-order list that reads the same backwards** isn't enough either: `[1, 2, 2, 2, None, 2]`
  gives `2, 2, 1, 2, 2` but isn't symmetric.
- **`if not a.val`** treats a node holding 0 as missing. Test `is None`.
- **Two trees mirror each other?** That is the helper on its own: `is_mirror(p, q)`. And a tree is
  symmetric exactly when it equals its own
  [inversion](#/algo/problem/a24_invert_binary_tree).
- **Flip Equivalent Binary Trees** asks whether some set of child swaps turns one tree into the
  other. At each pair of nodes, either the children match straight or crossed:
  `(f(a.left, b.left) and f(a.right, b.right)) or (f(a.left, b.right) and f(a.right, b.left))`.
- The [tree traversals](#/algo/learn/data-structures/tree-traversals) page covers the visiting
  orders, and [Maximum Depth of Binary Tree](#/algo/problem/a22_maximum_depth_of_binary_tree)
  the basic recursive shape.
