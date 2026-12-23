## Understand the problem

A zigzag path only goes down, alternating sides: left, right, left... or right, left, right...
It can start at any node, and its length is the number of steps (edges) it takes. Three things to
confirm before coding:

- **Edges, not nodes.** A single node scores 0, and one parent with one child scores 1.
- **Any starting node.** In Example 2 the best path starts at 2, one level below the root.
- **Two steps the same way break the path.** In Example 2, 1 → 2 and 2 → 3 both go right, so a
  zigzag can contain one of those steps but not both. That doesn't mean the path through 2 is
  lost: a new zigzag starts at 2 with the step 2 → 3.

```tree
values: 1 null 2 null 3 4 null null 5 6
highlight: 2 3 4 5 6
dim: 1
caption: right, left, right, left from 2: length 4
```

Edge cases: a single node (0); a stick that only goes left (1, because each step on its own is a
zigzag, but no two can be joined); a perfect tree of height h (h: start at the root and alternate
all the way down to a leaf).

```tree
values: 1 2 null 3 null 4
caption: a stick that only goes left: every zigzag has length 1
```

## Brute force

From every node, walk the zigzag that starts to the left and the one that starts to the right,
until the child you need is missing, and keep the longest walk:

```python
def walk_from(node, go_left: bool) -> int:
    steps = 0
    while True:
        node = node.left if go_left else node.right
        if node is None:
            return steps
        steps += 1
        go_left = not go_left  # the next step goes the other way
```

Each walk costs up to h steps on a tree of height h, so this is O(n · h): O(n log n) on a
balanced tree but O(n²) on a long zigzag, where the walk from every node runs to the bottom. The
walks repeat each other: on the chain below, the walk from 2 retraces everything the walk from 1
just did, minus one step.

```tree
values: 1 2 null null 3 4 null null 5
highlight: 1 2 3 4 5
caption: the walk from 1 takes 4 steps
---
values: 1 2 null null 3 4 null null 5
highlight: 2 3 4 5
dim: 1
caption: the walk from 2 repeats 3 of them, the walk from 3 repeats 2 more...
```

Ten chains of 1,000 nodes cost about 5 million steps this way, against 10,000 for the solution.

## The key insight: each node needs two numbers from its children

Give every node two values:

- `go_left(v)`: the length of the longest zigzag that starts at `v` with a step to the left.
- `go_right(v)`: the same, starting with a step to the right.

A zigzag that steps left from `v` arrives at `v.left`, and its next step must go right. What
follows is exactly a zigzag that starts at `v.left` going right, and the longest of those is
`go_right(v.left)`. So:

```
go_left(v)  = 1 + go_right(v.left)    if v has a left child, else 0
go_right(v) = 1 + go_left(v.right)    if v has a right child, else 0
answer      = the largest go_left or go_right over all nodes
```

Each node's values come from its children's values, the other way round from what the next step
needs. This is [dynamic programming](#/algo/learn/dynamic-programming/when-to-use-dp) on a tree:
every subproblem is solved once, children before parents, which is a post-order walk (see
[tree traversals](#/algo/learn/data-structures/tree-traversals)). On Example 2, from the bottom up:

```tree
values: 1 null 2 null 3 4 null null 5 6
highlight: 6 5
dim: 1 2 3 4
caption: 6 is a leaf: (0, 0). 5 steps left to 6: go_left(5) = 1 + go_right(6) = 1
---
values: 1 null 2 null 3 4 null null 5 6
highlight: 4 3
dim: 1 2
caption: go_right(4) = 1 + go_left(5) = 2, then go_left(3) = 1 + go_right(4) = 3
---
values: 1 null 2 null 3 4 null null 5 6
highlight: 2 1
caption: go_right(2) = 1 + go_left(3) = 4, but go_right(1) = 1 + go_left(2) = 1
```

The same computation with every node's pair `(go_left, go_right)`. Each arrow is a value handed
up to the parent: the parent always reads the child's *opposite* side.

```mermaid
flowchart TD
  N1["1: (0, 1)"] --> N2["2: (0, 4)"]:::good
  N2 --> N3["3: (3, 0)"]
  N3 --> N4["4: (0, 2)"]
  N4 --> N5["5: (1, 0)"]
  N5 --> N6["6: (0, 0)"]:::muted
```

The largest value is 4, at node 2. Node 1 scores only 1, because `go_left(2)` is 0: 2 has no left
child.

## The solution

```solution
```

Why it is correct: every zigzag path has a first node and a first direction, so it is counted in
that node's `go_left` or `go_right`. And `go_left(v)` really is the longest one starting left at
`v`, by induction from the leaves up: after the first step the rest of the path is any zigzag from
`v.left` that starts to the right, and the longest of those is `go_right(v.left)`, already
computed.

What to watch for:

- **Read the child's opposite value.** `1 + go_left(v.left)` would compute the longest path that
  keeps going left, a straight line.
- **Take the maximum at every node**, not just at the root: the root's two values only cover paths
  that start at the root.
- **A missing child gives 0, not 1.** The step to a missing child doesn't exist.

### Another way: carry the length down

Instead of asking the children, a top-down walk can tell each child how long a zigzag reaches it.
Call `walk(node, left_len, right_len)`, where `left_len` is the longest zigzag that arrives at
`node` with a step to the left (so `node` is a left child) and `right_len` the same arriving with
a step to the right:

```python
class Solution:
    def longestZigZag(self, root: TreeNode | None) -> int:
        best = 0

        def walk(node, left_len, right_len):
            nonlocal best
            if node is None:
                return
            best = max(best, left_len, right_len)
            # Stepping left continues a path that arrived from the right. A path that
            # arrived from the left can't continue that way: the step starts a new path of 1.
            walk(node.left, right_len + 1, 0)
            walk(node.right, 0, left_len + 1)

        walk(root, 0, 0)
        return best
```

The restart is hidden in `right_len + 1`: when `node` is itself a left child, `right_len` is 0, so
the step to `node.left` starts a new zigzag of length 1. A common bug resets it to 0, which
forgets that the step itself counts: Example 2 would then score 3.

## Complexity

- **Time: O(n).** Each node is visited once and does O(1) work with its children's pairs.
- **Space: O(h)** for the recursion, where h is the height: O(log n) for a balanced tree, O(n)
  for a stick. Nothing else is stored. See [recursion](#/algo/learn/complexity/recursion).

## Pitfalls and variations

- **Counting nodes.** Returning 1 for a single node, or 5 for Example 2, counts nodes instead of
  steps.
- **Starting only at the root.** Example 2's best path starts below the root. Any solution that
  only follows paths from the root misses it.
- **The step that breaks a zigzag starts a new one.** In the top-down version, resetting the length
  to 0 instead of 1 loses one step every time a zigzag restarts.
- **Recursion depth.** These trees are at most 1,000 levels deep, which the recursion handles.
  CPython's default limit is about 1,000 calls (this app raises it), and Java and C++ overflow the
  stack somewhere in the thousands, so for much taller trees use an explicit stack of
  `(node, left_len, right_len)` triples: the top-down version needs no answers from the children,
  so it converts directly.
- **The same shape** (each node returns a small summary of its subtree while a global maximum
  records the best answer) solves Diameter of Binary Tree, where the summary is a depth and the
  answer is the largest `depth(left) + depth(right)`, and Binary Tree Maximum Path Sum. It is the
  same post-order walk as
  [Maximum Depth of Binary Tree](#/algo/problem/a22_maximum_depth_of_binary_tree), with two
  numbers instead of one.
- **Follow-up: return the path itself.** Store, along with each value, which child it came from,
  then walk down from the best node following the alternating sides.
