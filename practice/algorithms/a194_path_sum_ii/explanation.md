## Understand the problem

A path must start at the root and end at a **leaf**, a node with no children. Example 1 has four
such paths, one per leaf:

| Path | Sum | Answer? |
|---|---|---|
| 4 → 2 → 3 | 9 | yes |
| 4 → 2 → 1 → 2 | 9 | yes |
| 4 → 7 → −2 | 9 | yes |
| 4 → 7 → 5 | 16 | no |

The details that trip people up:

- **Only leaves end a path.** In Example 2, 5 + 1 reaches 6 at a node that still has a child, so
  it doesn't count. A node with one child is not a leaf either.
- **Values can be negative**, so a running sum that passes the target can still come back to it.
  There is no early exit.
- **Two paths can hold the same values** (a root 1 with two children both 2, target 3): they are
  different paths, and both go in the answer.
- **An empty tree has no paths**, even for a target of 0.

## Brute force: copy the path at every node

The direct version builds a fresh list at every node and passes it down:

```python
def walk(node, path, out, target):
    path = path + [node.val]  # a brand-new list, copying the whole path so far
    if node.left is None and node.right is None:
        if sum(path) == target:
            out.append(path)
    for child in (node.left, node.right):
        if child:
            walk(child, path, out, target)
```

It is correct, but every node copies its whole path from the root, and every leaf sums it again:
O(n · h) time and memory for a tree of n nodes and height h, most of it spent on paths that never
match. A stick of 1,000 nodes with a few thousand more below it copies millions of values.

## The key insight: one shared path, and a running remainder

Two changes remove the waste:

- **Carry the remainder, not the sum.** Pass down `remaining`, what the rest of the path still has
  to add up to, and subtract each node's value. A leaf matches when `remaining` is 0, in O(1).
- **Share one path list.** Append the node's value before visiting its children and pop it
  afterwards. When the walk comes back up to a node, the list again holds exactly the path to that
  node, ready for its other child. This choose, explore, undo rhythm is
  [backtracking](#/algo/learn/patterns/backtracking), here on a tree instead of on a list of
  choices.

The remainders on Example 1, target 9:

```mermaid
flowchart TD
  A["node 4: 9 − 4 = 5"] --> B["node 2: 5 − 2 = 3"]
  A --> C["node 7: 5 − 7 = −2"]
  B --> D["node 3: 3 − 3 = 0<br/>leaf: match"]:::good
  B --> E["node 1: 3 − 1 = 2"]
  E --> F["node 2: 2 − 2 = 0<br/>leaf: match"]:::good
  C --> G["node −2: −2 + 2 = 0<br/>leaf: match"]:::good
  C --> H["node 5: −2 − 5 = −7<br/>leaf: no"]:::bad
```

And the shared `path` list as the walk goes down the left side and back:

```array
label: path
values: 4 2 3
highlight: 2
caption: at leaf 3, remaining is 0: save a copy of [4, 2, 3]
---
label: path
values: 4 2 1 2
highlight: 3
caption: 3 was popped on the way back, then 1 and 2 pushed: save [4, 2, 1, 2]
---
label: path
values: 4 7 -2
highlight: 2
caption: everything below 4 on the left was popped; down the right: save [4, 7, -2]
---
label: path
values: 4 7 5
highlight: 2
caption: at leaf 5, remaining is -7: nothing to save
```

## The solution

```solution
```

Why it works: whenever `walk` is running on a node, `path` holds exactly the values from the root
to that node, because every call pops what it pushed before returning. And `remaining` is
`targetSum` minus the sum of `path`, so a leaf with `remaining == 0` ends a path that adds up to
the target. Every root-to-leaf path is visited exactly once, so each is found once.

What to watch for:

- **Save a copy.** `paths.append(path)` would store the shared list itself, which the walk keeps
  changing; by the end it is empty, and so is every saved "path".
- **Test for a leaf, not for `None`.** Checking `remaining == 0` when `node is None` fires twice
  per leaf (once for each missing child), and also at a node with one child, which isn't a leaf.

The tests can't tell the copying version from this one by time: the copies run at C speed, and
when many long paths match, the answer itself is as big as the copies. An interviewer will still
ask for the backtracking version, and what each one costs in memory.

## Complexity

- **Time: O(n) for the walk**, plus the cost of copying the answers: each matching path costs its
  length, up to h. In the worst case (many long matching paths) that is O(n · h), but it is spent
  only on paths that are part of the output.
- **Space: O(h)** for the shared path and the recursion, apart from the output itself. The copying
  version holds O(h) lists of up to h values on the recursion stack, O(h²).

## Pitfalls and variations

- **Stopping when the sum passes the target.** With negative values, 4 + 7 overshoots 9 and then
  −2 brings it back. Pruning on "too big" is only safe when every value is positive.
- **Forgetting the pop** leaves values from finished branches in the path, so later paths come out
  too long.
- **Path Sum** (the yes-or-no version) needs no path at all: return whether any leaf reaches a
  remainder of 0.
- **Path Sum III** counts paths that start and end anywhere, as long as they go downwards. Keep a
  hash map of the prefix sums on the current root-to-node path, as in
  [subarray sums with a hash map](#/algo/learn/patterns/subarray-sums-with-a-hash-map), adding
  and removing entries with the same choose and undo rhythm.
- **Binary Tree Paths** (every root-to-leaf path as a string) and **Sum Root to Leaf Numbers** are
  the same walk with a different thing carried down.
- For the order of the walk, see [tree traversals](#/algo/learn/data-structures/tree-traversals):
  this is a pre-order walk, the node before its children.
