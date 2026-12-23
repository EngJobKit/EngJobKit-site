## Understand the problem

Read each tree's leaves from left to right, and compare the two sequences. Nothing else about the
trees matters: their shapes, depths and inner values can all differ.

```tree
values: 5 2 9 4 7 null 1
highlight: 4 7 1
caption: root1 of Example 1: leaf sequence [4, 7, 1]
---
values: 8 4 3 null null 7 1
highlight: 4 7 1
caption: root2: also [4, 7, 1], though 4 is one level higher here
```

The details that decide the edge cases:

- **A leaf has no children at all.** A node with one child is not a leaf (Example 3), and a
  single-node tree is one leaf.
- **Order matters.** [1, 8, 6] and [8, 1, 6] hold the same values but are different (Example 2).
- **Length matters.** If one sequence is a prefix of the other, the answer is `False`.

## The direct approach: collect both lists

Any depth-first traversal that goes left before right meets the leaves in left-to-right order.
Collect each tree's leaves into a list and compare the lists:

```python
class Solution:
    def leafSimilar(self, root1: TreeNode | None, root2: TreeNode | None) -> bool:
        def collect(node, out):
            if node is None:
                return out
            if node.left is None and node.right is None:
                out.append(node.val)
            collect(node.left, out)
            collect(node.right, out)
            return out

        return collect(root1, []) == collect(root2, [])
```

That is O(n1 + n2) time, which can't be beaten in the worst case: two trees that match must have
every node visited to be sure. It also uses O(h) stack plus two lists of up to n/2 leaves each.
This is a perfectly good first answer, and the tests accept it.

## The key insight: walk both trees in step

The follow-up an interviewer usually asks is: what if the trees are huge and differ early? The
lists force you to walk both trees to the end and store every leaf before comparing the first
pair. Instead, produce the leaves **one at a time** from each tree, compare each pair as soon as
both exist, and stop at the first mismatch.

To pause a walk between leaves, keep its state in an explicit stack (the same one as an iterative
pre-order walk; see [tree traversals](#/algo/learn/data-structures/tree-traversals)). To get the
next leaf, pop nodes until one has no children, pushing each inner node's right child and then its
left, so the left side is walked first. Here is the walk of root1 in Example 1, shown as its
stack (top at the top) each time a leaf is about to be popped:

```array
label: stack
values: 9 2
direction: vertical
caption: pop 5: not a leaf. Push 9, then 2, so 2 is on top
---
label: stack
values: 9 7 4
direction: vertical
highlight: 2
caption: pop 2: push 7, then 4. 4 is a leaf: pop it, hand out 4 and pause
---
label: stack
values: 9 7
direction: vertical
highlight: 1
caption: next request: 7 on top is a leaf. Pop it and hand out 7
---
label: stack
values: 1
direction: vertical
highlight: 0
caption: next: pop 9, push its only child 1. Pop 1 and hand out 1
```

The walk of root2 runs alongside: 4 and 4 match, 7 and 7 match, 1 and 1 match, and both stacks
run out together, so the answer is `True`. In Example 2 the very first pair is 1 against 8, and
neither walk goes any further.

## The solution

```solution
```

In Python, a generator is the natural way to pause a walk: each `yield` hands out one leaf and
suspends `leaves()` right there, with its stack intact, until the next value is asked for.
`zip_longest` asks both generators for one value at a time, and `all` stops at the first unequal
pair. When one tree runs out first, `zip_longest` pairs the other's next leaf with `None`, which
never equals a value, so a prefix doesn't pass.

The Java and C++ versions do the same with a `nextLeaf` helper per stack, returning -1 when a tree
has no leaves left (values are never negative). The loop ends when the two results differ, or when
both are -1 at once.

## Complexity

- **Time: O(n1 + n2)** in the worst case (the trees match, or differ only at the end), and less
  when they differ early: the walks stop at the first mismatch.
- **Space: O(h1 + h2)** for the two stacks: each holds the nodes on one path plus a pending right
  child per level. The list version also stores every leaf.

> **Interview tip.** The tests check correctness only: collecting the lists is O(n) too, so no time
> limit separates the two. Offer the lists first, then the lazy walk when asked about memory or
> early exit.

## Pitfalls and variations

- **`if not node.left or not node.right`** treats a node with one child as a leaf. A leaf needs
  both children missing.
- **Plain `zip`** stops at the shorter sequence, so [2, 3] and [2, 3, 4] would compare equal. Use
  `zip_longest` or check that both walks end together.
- **Comparing sets or sorted lists** ignores order and repeated values.
- **Pushing the left child first** onto a stack walks the tree right to left. With a stack, push
  right, then left.
- **Recursion depth:** the tests include a tree 1,000 levels deep. The explicit stack never
  recurses, so depth doesn't matter.
- **Variations** that use the same paused walk: checking that two BSTs hold the same values (walk
  both in-order, one value at a time), a BST iterator with `next()` and `hasNext()`, and merging
  two BSTs into one sorted list. [Same Tree](#/algo/problem/a23_same_tree) compares the whole
  shape instead of only the leaves.
