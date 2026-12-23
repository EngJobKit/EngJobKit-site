## Understand the problem

A node is good when it is at least as large as everything above it on the path from the root.
Working through Example 1, `[5, 3, 8, 6, 4, None, 9]`:

| Node | Values above it | Largest above | Good? |
|---|---|---|---|
| 5 | none (the root) | none | yes |
| 3 | 5 | 5 | no |
| 8 | 5 | 5 | yes |
| 6 | 5, 3 | 5 | yes |
| 4 | 5, 3 | 5 | no |
| 9 | 5, 8 | 8 | yes |

Two things the table shows. A good node can sit below a bad one (6 under 3): what counts is the
whole path, not the parent. And of the whole path, only its **largest** value matters.

Edge cases to say out loud: a single node gives 1; equal values count as good, so a tree of
equal values is all good (Example 2); a chain whose values fall gives 1; and values can be
negative, which matters for the starting value (see the pitfalls).

## Brute force: compare each node with its whole path

Walk the tree depth-first, keep the list of values on the current path, and compare each node
with its maximum:

```python
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        path = []

        def count(node):
            if node is None:
                return 0
            good = 1 if not path or node.val >= max(path) else 0
            path.append(node.val)
            total = good + count(node.left) + count(node.right)
            path.pop()
            return total

        return count(root)
```

`max(path)` scans up to h values at every node, so this is O(n · h): O(n log n) for a balanced
tree and **O(n²)** for a tall one.

The tests don't time this. `max()` runs at C speed, so even on the worst shape allowed here (a
1,000-level tree with most nodes near the bottom) it is only a few dozen times slower than the
O(n) walk, too close for a reliable limit. The interviewer still expects the O(n) solution below.

## The key insight: carry the running maximum down

The largest value on the path to a child is the largest of two things: the largest value on the
path to its parent, and the parent's own value. That is one comparison, so instead of keeping
the path, pass that single number down as an argument. Every root-to-leaf path is then handled
like an array scanned with a
[running maximum](#/algo/learn/patterns/running-state-in-one-pass), and the depth-first walk
shares the work along the parts that paths have in common.

Each call below shows a node and the `best` it receives, the largest value above it:

```mermaid
flowchart TD
  A["5, best 5<br/>good, passes down 5"]:::good --> B["3, best 5<br/>not good, passes down 5"]:::bad
  A --> C["8, best 5<br/>good, passes down 8"]:::good
  B --> D["6, best 5<br/>good"]:::good
  B --> E["4, best 5<br/>not good"]:::bad
  C --> F["9, best 8<br/>good"]:::good
```

3 is not good, but it still passes `max(5, 3) = 5` to its children, which is why 6 is judged
against 5 and counted.

## The solution

```solution
```

Why it is correct: every call receives, as `best`, the largest value among the node's ancestors.
That holds for the root's children, which get `max(root.val, root.val)`, and each call hands its
children `max(best, node.val)`, the largest over one more ancestor. A node is counted exactly
when its value is at least that maximum, which is the definition of good.

Passing `best` as an argument has a quiet benefit: when a call returns, the parent's `best` is
untouched, so the left subtree's values never leak into the right subtree. The path-list version
needs its `path.pop()` for the same reason.

### Without recursion

The same walk with an explicit stack of `(node, best)` pairs, which avoids recursion limits on
very deep trees:

```python
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        good = 0
        stack = [(root, root.val)]
        while stack:
            node, best = stack.pop()
            if node.val >= best:
                good += 1
            best = max(best, node.val)
            for child in (node.left, node.right):
                if child:
                    stack.append((child, best))
        return good
```

A queue instead of a stack (breadth-first) works just as well: each pair carries its own
`best`, so the visiting order doesn't matter.

## Complexity

- **Time: O(n).** Each node is visited once, with one comparison and one `max`.
- **Space: O(h)** for the recursion or the stack, where h is the height: O(log n) when balanced,
  O(n) for a chain. See [recursion](#/algo/learn/complexity/recursion).

## Pitfalls and variations

- **`>` instead of `>=`.** Equal values are good: Example 2 would give 1 instead of 3.
- **Starting `best` at 0.** With negative values the root itself may be below 0, and Example 3
  would give 1. Start with `root.val`, or with negative infinity.
- **Comparing with the parent only.** In `[3, 1, 4, 5, 2]`, 2 is larger than its parent 1 but
  smaller than the root 3, so it is not good.
- **A shared variable for the maximum.** Updating one `best` for the whole walk without
  restoring it lets one subtree's values affect the other. Pass it down instead.
- **The same carry-it-down shape** solves many path questions: the largest difference between a
  node and an ancestor (carry both the minimum and the maximum), root-to-leaf path sums (carry the
  sum), numbers spelled by root-to-leaf digits (carry `number * 10 + digit`), and
  [Validate Binary Search Tree](#/algo/problem/a170_validate_binary_search_tree), which carries a
  lower and an upper bound.
- **The reverse direction**, information coming up from the children (a node larger than all of
  its descendants), needs a post-order walk that returns each subtree's maximum instead.
