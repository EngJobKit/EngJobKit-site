## Understand the problem

Values come out of a BST in increasing order when it is walked **in order**: the left subtree,
then the node, then the right subtree. Every value in the left subtree is smaller than the node,
and every value in the right subtree larger, so this order is sorted. The iterator must produce
that walk one value per call, and only when asked.

```tree
values: 8 3 12 1 5 null 15
highlight: 1 3 5
caption: in order: 1 3 5 (the left subtree), then 8, then 12 15
```

Cases to keep in mind:

- **An empty tree**: `hasNext()` is `False` from the start.
- **`hasNext()` only looks.** Calling it three times in a row must not skip values.
- **A path of left children** (values added in decreasing order): the smallest value is at the
  bottom, `h` levels down, and the height equals the number of nodes.
- **Stopping early.** A caller may want only the first few values of a huge tree.

## Brute force: flatten the tree first

Do the whole in-order walk in the constructor, keep the values, and hand them out by index:

```python
class BSTIterator:
    def __init__(self, root: TreeNode | None) -> None:
        self.values: list[int] = []
        self._collect(root)
        self.i = 0

    def _collect(self, node: TreeNode | None) -> None:
        if node:
            self._collect(node.left)
            self.values.append(node.val)
            self._collect(node.right)

    def next(self) -> int:
        self.i += 1
        return self.values[self.i - 1]

    def hasNext(self) -> bool:
        return self.i < len(self.values)
```

It is correct, and `next()` and `hasNext()` are O(1). The cost is elsewhere: **O(n) memory** for a
copy of every value, and O(n) time in the constructor even if the caller wants only the first
value of a tree with ten million nodes. The question asks for O(h) memory, which for a balanced
tree is O(log n).

The tests can't tell the two designs apart: in Python the flattened list is, if anything, faster.
Memory is what the interviewer will ask about.

A second idea uses even less memory: remember the last value returned, and for each `next()` walk
down from the root to the smallest value larger than it. That is O(1) extra memory, but O(h) time
for every call, which is O(n) per call on a tree shaped like a path.

## The key insight: pause the in-order walk

A recursive in-order walk remembers where it is on the call stack: the chain of nodes whose left
subtree it is inside, each waiting to be visited when that subtree is finished. Keep that chain in
an explicit stack, and the walk can stop after any value and carry on later.

Two moves are enough:

- **Push the left edge.** From a node, go left as far as possible, pushing every node passed. The
  last one pushed is the smallest value of that subtree.
- **`next()`** pops the top node, which is the smallest value not yet returned, and pushes the
  left edge of its right subtree, the values that come right after it. If there is no right
  subtree, the next value is already on top: the nearest ancestor whose left subtree the popped
  node was in.

Here is Example 1. The stack is drawn with its bottom at index 0, and the top is highlighted:

```array
label: stack
direction: vertical
values: 8 3 1
highlight: 2
caption: constructor: the left edge from the root, 8 3 1
---
label: stack
direction: vertical
values: 8 3
highlight: 1
caption: next() pops 1, which has no right child: returns 1
---
label: stack
direction: vertical
values: 8 5
highlight: 1
caption: next() pops 3 and pushes the left edge of its right child, 5: returns 3
---
label: stack
direction: vertical
values: 8
highlight: 0
caption: next() pops 5: returns 5
---
label: stack
direction: vertical
values: 12
highlight: 0
caption: next() pops 8 and pushes the left edge of 12: returns 8
---
label: stack
direction: vertical
values: 15
highlight: 0
caption: next() pops 12 and pushes 15: returns 12. Then 15, and the stack is empty
```

At any moment the stack is part of a single path down from the root. After `next()` has returned
3, it holds 5 and 8:

```tree
values: 8 3 12 1 5 null 15
highlight: 8 5
dim: 1 3
caption: on the stack: 5 (next) and 8 (after 5's subtree); 1 and 3 are done
```

## The solution

```solution
```

**Why it's correct.** Between calls, the stack holds the next value's node on top, and below it
each ancestor whose left subtree contains that node, nearest first. Every value not yet returned
is one of those nodes or lies in the right subtree of one of them. When `next()` pops a node, the
values that come right after it are exactly its right subtree's, in order, and they are all
smaller than the ancestors still on the stack. Pushing that subtree's left edge puts its smallest
value on top and restores the picture.

**Why it's O(1) on average.** One `next()` can push many nodes: popping a node whose right child
has a long chain of left children pushes the whole chain. But every node is pushed exactly once
and popped exactly once over the whole walk, so `n` calls to `next()` do `n` pushes in total, an
average of one per call. This is [amortized analysis](#/algo/learn/complexity/amortized-analysis),
the same argument as for a dynamic array's appends.

What to watch for:

- **Push the left edge of the right child, not just the right child.** If 5 had a left child 4,
  pushing only 5 would return 5 before 4.
- **`hasNext()` must not touch the stack.** Designs that pre-fetch the next value in `hasNext()`
  must remember it, or repeated calls skip values.
- **The constructor costs O(h)**, the first left edge, not O(n).

## Complexity

With `h` the height of the tree and `n` its number of nodes:

| Method | Time | Memory |
|---|---|---|
| `BSTIterator(root)` | O(h) | the stack: at most `h` nodes |
| `next()` | O(1) amortized, O(h) for one call at worst | no more |
| `hasNext()` | O(1) | none |

Compared with flattening the tree first (O(n) constructor, O(n) memory) and with walking from the
root every time (O(1) memory, O(h) per call), the stack keeps the best of both. For a balanced
tree of a million nodes it holds about 20 nodes instead of a million values.

## Pitfalls and variations

- **A recursive generator.** In Python, `yield from` inside a recursive in-order function also
  uses O(h) memory, but every value is passed up through each generator on the path, so a
  `next()` costs O(h). A generator with an explicit stack, written like the class above, is O(1)
  amortized.
- **Deep trees and recursion.** Flattening with a recursive helper goes as deep as the tree. Java
  and C++ in the browser run out of stack after a few thousand calls; the explicit stack never
  does.
- **Follow-up: largest first.** Mirror everything: push right edges and continue from the left
  child.
- **Follow-up: `peek()`.** Return the top node's value without popping it.
- **Follow-up: two values that add up to a target.** Run one ascending iterator and one
  descending iterator and move them toward each other, like
  [two pointers](#/algo/learn/patterns/two-pointers) on a sorted array, with O(h) memory instead
  of a sorted copy.
- **Follow-up: the k-th smallest value.** Call `next()` k times: O(h + k).
- **Follow-up: O(1) memory.** Morris traversal threads each node's in-order predecessor to it
  through an unused right pointer, walks, and removes the threads again. It changes the tree while
  it runs, which an interviewer will want you to point out.
