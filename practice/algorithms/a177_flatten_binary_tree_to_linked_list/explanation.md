## Understand the problem

The result is a chain of right children in pre-order, built from the tree's own nodes. On Example
1 the pre-order is 4, 2, 1, 3, 7, and the chain reads the same:

```tree
values: 4 2 7 1 3
caption: pre-order: 4, then 2's subtree (2, 1, 3), then 7
```

```linkedlist
values: 4 2 1 3 7
caption: the same nodes, linked through right; every left is None
```

Things to settle before coding:

- **In place.** The tests read the tree from the same `root` after the call, so the nodes must be
  relinked, not copied. Returning a new tree does nothing.
- **Every `left` must end up `None`.** A left pointer left behind makes the old left child
  reachable twice (from its old parent's `left` and from the chain), and the tests reject that.
- Edge cases: the empty tree, a single node, a tree that is already a chain of right children
  (nothing changes), and a chain of left children (it swings over to the right). Values may
  repeat; only the structure matters.

## Brute force: list the nodes, then relink

Collect the nodes in pre-order, then link each to the next:

```python
class Solution:
    def flatten(self, root: TreeNode | None) -> None:
        nodes, stack = [], [root] if root else []
        while stack:  # pre-order: push right before left, so left comes out first
            node = stack.pop()
            nodes.append(node)
            stack += [c for c in (node.right, node.left) if c]
        for a, b in zip(nodes, nodes[1:]):
            a.left, a.right = None, b
        if nodes:
            nodes[-1].left = nodes[-1].right = None
```

This is O(n) time and perfectly correct, but it stores every node: O(n) extra space. The
follow-up asks for O(1), so the information must live in the tree itself.

A recursive version is also common, and it has a trap. Flatten the left and right subtrees, put
the flattened left one on the right, then **walk to its end** to attach the flattened right one.
That walk goes through the entire left subtree, and it happens again at every ancestor, so a node
is walked over once per ancestor: O(n · h). On a tall tree that is O(n²): the large test here, a
chain of 985 nodes above 8,000 more, takes about 8 million steps. (Returning the tail from each
call fixes it, see the variations.)

## The key insight: splice each left subtree in front of the right subtree

Take a node that has a left subtree. Its pre-order is: the node, then the left subtree, then the
right subtree. Now look at the left subtree's **rightmost** node, found by following `right` from
`node.left` until there is none. It has no right child, so anything hung on its `right` comes
after everything else in the left subtree, in pre-order (after its own left subtree, if it has
one). So this splice changes nothing about the order:

```python
last.right = node.right  # the right subtree still comes after the left subtree
node.right = node.left  # the left subtree moves over to the right
node.left = None
```

The node now has no left child, so its right child is the next node in pre-order. Move to it and
repeat. Each splice removes one left pointer and keeps the pre-order the same, so when we run off
the end of the chain there are no left pointers left, and the chain of right children **is** the
pre-order. On Example 1:

```tree
values: 4 2 7 1 3
highlight: 2 1 3
caption: at 4: its left subtree is 2, 1, 3, and its rightmost node is 3
---
values: 4 null 2 1 3 null null null 7
highlight: 3 7
caption: hang 7 on 3, move 2's subtree to 4's right. Pre-order is unchanged
---
values: 4 null 2 null 1 null 3 null 7
highlight: 1 3
dim: 4
caption: at 2: its left subtree is just 1, so hang 3 on 1 and move 1 over
---
values: 4 null 2 null 1 null 3 null 7
caption: 1, 3 and 7 have no left children: the walk ends. Done
```

The rightmost node may still have a left child of its own, as in `[6, 3, 9, None, 4, 8]`, where
the splice hangs 9 on 4. That's fine: the walk reaches 4 later and splices its left subtree then.

## The solution

```solution
```

Why it is correct: the invariant is "the tree's pre-order is the original pre-order, and every
node before `node` on the chain has no left child". Each splice keeps the pre-order (shown above)
and removes `node`'s left child, then `node` advances to its right child, which is the next node
in pre-order. The loop ends when the chain ends; every node is on the chain by then (the
pre-order still holds all n nodes, and the chain is the pre-order), so none has a left child.

What to watch for:

- **The order of the three assignments.** Write `node.right = node.left` first and the right
  subtree is lost before it is saved.
- **Clear `node.left`.** Otherwise the old left child has two parents.
- **Search from `node.left`**, not from `node`: from `node` you would walk down the right subtree.

## Complexity

- **Time: O(n).** The outer loop visits each node once. The inner searches look slow (a loop
  inside a loop), but they add up to O(n): a search walks the right spine of a left subtree, and
  right after the splice that spine is part of the chain. A later search only walks inside some
  node's left subtree, which is never part of the chain, so no node is walked over twice. This is
  [amortized analysis](#/algo/learn/complexity/amortized-analysis): one search can be long, but
  all of them together are bounded by n.
- **Space: O(1)** extra: two pointers. The list version needs O(n), and recursive versions
  O(h) for the call stack (see [space complexity](#/algo/learn/complexity/space-complexity)).

## Pitfalls and variations

- **The O(n · h) recursion** described above. It passes small tests and fails tall ones.
- **Building new nodes.** The caller holds the old root; a new chain is never seen.
- **Recursion that returns the tail** is O(n) with O(h) space: `flatten(node)` flattens the
  subtree and returns its last node, so the parent links the left tail to the right subtree
  without walking. Take care with a missing left or right subtree: the tail is the right
  subtree's tail if there is one, else the left's, else the node itself.
- **Reverse pre-order with a `prev` pointer** is the shortest recursive answer: visit right
  subtree, left subtree, then the node, and set `node.right = prev`, `node.left = None`,
  `prev = node`. The chain is built backwards, from the last node to the first.
- **Other orders.** Flattening a binary search tree in in-order gives its sorted values as a
  chain (Increasing Order Search Tree). Converting it to a circular doubly linked list uses `left`
  as `prev` and `right` as `next`.
- The splice is the same move as [Reorder List](#/algo/problem/a40_reorder_list) and other
  [linked list techniques](#/algo/learn/patterns/linked-list-techniques): save the pointer you
  are about to overwrite, then relink. The traversal orders are compared in
  [tree traversals](#/algo/learn/data-structures/tree-traversals).
