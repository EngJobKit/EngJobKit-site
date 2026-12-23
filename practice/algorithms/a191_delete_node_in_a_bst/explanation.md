## Understand the problem

Deleting from a BST has two parts: find the node (the BST rule says which way to go at every
step), then remove it without breaking the rule that everything on a node's left is smaller and
everything on its right is larger. How hard the removal is depends on how many children the node
has:

```tree
values: 50 30 70 20 40 60 80
highlight: 20
caption: no children: just remove it
---
values: 10 5 15 null 7 null 20
highlight: 15
caption: one child: the child (with its subtree) moves up into its place
---
values: 50 30 70 20 40 60 80
highlight: 30
caption: two children: some other value has to fill the hole
```

Points to settle with the interviewer:

- **The root can change.** Deleting the root, or the only node, leaves a different root (or an
  empty tree), which is why the method returns it.
- **`key` may be absent.** Then the tree comes back unchanged.
- **More than one answer.** For two children, either neighbour in sorted order can fill the hole:
  in Example 1, 40 (the next larger value) or 20 (the next smaller one).

## Brute force: rebuild the tree

Read the values in sorted order with an in-order walk, drop `key`, and build a new BST from the
sorted list: the middle value becomes the root, the left half builds the left subtree and the
right half the right one. The result is correct, and even balanced.

It costs O(n) time and O(n) memory, though, and throws away every node of the original tree to
remove one. The point of a BST is that a search, an insert or a delete touches one path from the
root, O(h). The tests can't tell the two apart (building the tree for the test is O(n) by
itself), but an interviewer expects the O(h) version.

## The key insight: only the deleted node's place needs repair

Everything outside the deleted node's subtree is untouched, so the work is local. Search down to
the node, then:

- **No children:** replace it with nothing.
- **One child:** replace it with that child. The child's whole subtree was already on the same side
  of every ancestor as the deleted node was, so the order still holds everywhere.
- **Two children:** the hole needs a value larger than everything in the left subtree and smaller
  than everything in the right subtree. The **in-order successor**, the smallest value in the right
  subtree, is exactly that: it is in the right subtree, so it beats the whole left side, and it is
  the smallest there. Find it by stepping right once, then left as far as possible. Copy its value
  into the node, then delete the successor from the right subtree. It has no left child (otherwise
  that child would be smaller), so this second deletion is one of the easy cases.

Deleting the root of a tree whose successor has a subtree of its own:

```tree
values: 50 30 80 null null 60 90 null 65 null null 62 70
highlight: 50
caption: delete 50: two children
---
values: 50 30 80 null null 60 90 null 65 null null 62 70
highlight: 80 60
caption: right once (80), then left while possible: the successor is 60
---
values: 60 30 80 null null 60 90 null 65 null null 62 70
highlight: 60
caption: copy 60 into the root; the old 60 must now go from the right subtree
---
values: 60 30 80 null null 65 90 62 70
highlight: 65
caption: the old 60 had one child, 65, which moves up into its place
```

The whole decision, at each node the recursion visits:

```mermaid
flowchart TD
  A{"node is None?"} -->|yes| B["key absent:<br/>return None"]:::muted
  A -->|no| C{"compare key<br/>with node.val"}
  C -->|smaller| D["node.left = delete(node.left)"]
  C -->|larger| E["node.right = delete(node.right)"]
  C -->|equal| F{"how many<br/>children?"}
  F -->|none or one| G["return the other child<br/>(None for a leaf)"]:::good
  F -->|two| H["copy the successor's value,<br/>delete it from node.right"]:::warn
```

## The solution

```solution
```

The pattern that makes this short is "return the new root of this subtree, and let the caller
hang it back". The caller writes `root.left = self.deleteNode(root.left, key)`, so when the node
below disappears or is replaced by its child, the parent's link changes with it, and nobody has
to keep track of a parent pointer. Testing `root.left is None` first covers both the leaf (return
`root.right`, which is `None`) and the node with only a right child.

### Moving the node instead of the value

Copying the successor's value into the node is the usual answer. If nodes carry more than a value,
or other code holds references to them, an interviewer may ask you to move the successor *node*
into the hole instead:

```python
def replace_with_successor(node):
    """node has two children; return the successor node, relinked to take node's place."""
    parent, successor = node, node.right
    while successor.left:
        parent, successor = successor, successor.left
    if parent is not node:
        parent.left = successor.right  # the successor's right subtree takes its old place
        successor.right = node.right
    successor.left = node.left
    return successor
```

When the successor is `node.right` itself, it already sits on the right and only needs `node`'s
left subtree.

## Complexity

- **Time: O(h)**, for a tree of height h. The search walks one path down, the successor search
  continues down the right subtree, and the second deletion retraces that part once more. That
  is O(log n) for a balanced tree and O(n) for a stick.
- **Space: O(h)** for the recursion. An iterative version that tracks the parent needs O(1).

## Pitfalls and variations

- **Calling without assigning.** `self.deleteNode(root.left, key)` on its own line deletes nothing
  when the node is a leaf or has one child: the replacement is returned and dropped.
- **Deleting the successor from the wrong place.** After copying, `root` holds the successor's
  value too. `self.deleteNode(root, successor.val)` finds `root` again, copies again and recurses
  forever. Delete from `root.right`.
- **Hanging the left subtree under the right one.** Another valid fix for two children is to attach
  the whole left subtree below the smallest node of the right subtree and return the right child.
  It keeps the order, but it can make the tree much taller, and every later operation slower.
- **The predecessor works too:** the largest value in the left subtree (left once, then right as
  far as possible). Alternating between the two keeps a tree that sees many deletions from
  leaning to one side.
- **Balanced trees.** In an AVL or red-black tree the deletion is the same, followed by rotations
  on the way back up to restore the balance; see
  [balanced trees](#/algo/learn/data-structures/balanced-trees).
- **Related:** [Search in a Binary Search Tree](#/algo/problem/a190_search_in_a_binary_search_tree)
  is the first half of this problem; Insert into a BST walks down to an empty slot; Trim a BST
  (keep only the values in a range) uses the same "return the new subtree root" recursion.
