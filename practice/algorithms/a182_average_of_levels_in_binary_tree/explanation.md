## Understand the problem

A node's level is its distance from the root. For each level, top to bottom, we return the mean of
its values: their sum divided by how many there are. Nodes on one level can come from different
parents, as 1 (under 7) and 6 and 9 (under 2) do in Example 1:

```tree
values: 4 7 2 1 null 6 9
highlight: 4
caption: level 0: 4 / 1 = 4.0
---
values: 4 7 2 1 null 6 9
highlight: 7 2
caption: level 1: (7 + 2) / 2 = 4.5
---
values: 4 7 2 1 null 6 9
highlight: 1 6 9
caption: level 2: (1 + 6 + 9) / 3 = 5.333...
```

Things to settle before coding:

- **The answer is a float.** 9 / 2 must give 4.5, not 4. The tests accept anything within 10^-5,
  so the usual floating-point rounding is fine.
- **The sums can be large.** Values go up to 2^31 - 1 and a level can hold thousands of them.
  Python's integers grow as needed, but in Java or C++ an `int` sum overflows as soon as two such
  values are added (Example 3).
- **Edge cases:** a single node (one level), a stick where every level holds one node (the
  averages are just the values), and negative values.

## Brute force: one walk per level

Find the height h, then for each depth d walk the tree from the root, stopping at depth d, and
average the values found there. Each walk passes through every shallower node again, so the cost
is O(n · h): fine for a balanced tree, O(n²) for a tall one. On the large test here (a perfect tree
of 8,191 nodes with a 987-node tail below it) that is about 8.6 million visits instead of 9,000.

## The key insight: a queue hands out one level at a time

This is [BFS by levels](#/algo/learn/patterns/bfs-by-levels-and-shortest-paths), exactly as in
[Binary Tree Level Order Traversal](#/algo/problem/a25_binary_tree_level_order_traversal), but
instead of keeping each level's values we keep only their sum and count.

Start a queue with the root. In each round, read the queue's length: that many nodes are exactly
the current level. Take them out one by one, add each value to the round's sum, and queue each
node's children for the next round. When the round ends, append `sum / count`.

```array
label: queue
values: 4
highlight: 0
caption: round 1: 1 node, sum 4. Average 4.0
---
label: queue
values: 7 2
highlight: 0 1
caption: 4 queued 7 and 2. Round 2: 2 nodes, sum 9. Average 4.5
---
label: queue
values: 1 6 9
highlight: 0 1 2
caption: 7 queued 1, 2 queued 6 and 9. Round 3: 3 nodes, sum 16. Average 5.333...
```

After round 3 the queue is empty, and the answer is `[4.0, 4.5, 5.333...]`.

## The solution

```solution
```

The count for the round is read once, before the inner loop, so the children appended during the
round wait for the next one. Python's `/` always divides as floats, and its integers can't
overflow, so the Python version needs no special care. The Java and C++ versions add into a
64-bit `long` and cast to `double` before dividing.

## Another way: depth-first with a sum per depth

The order of visits doesn't matter for a sum, so any traversal works as long as it knows each
node's depth. Keep two lists indexed by depth and divide at the end:

```python
class Solution:
    def averageOfLevels(self, root: TreeNode | None) -> list[float]:
        sums, counts = [], []

        def visit(node, depth):
            if node is None:
                return
            if depth == len(sums):  # the first node seen on a new level
                sums.append(0)
                counts.append(0)
            sums[depth] += node.val
            counts[depth] += 1
            visit(node.left, depth + 1)
            visit(node.right, depth + 1)

        visit(root, 0)
        return [s / c for s, c in zip(sums, counts, strict=True)]
```

It uses O(h) stack instead of the queue's O(w), which helps on wide trees and hurts on tall ones.

## Complexity

- **Time: O(n).** Each node enters and leaves the queue once, with O(1) work in between.
- **Space: O(w)** for the queue, where w is the widest level, about n/2 for a perfect tree. The
  answer holds one float per level.

## Pitfalls and variations

- **`int` overflow in Java and C++.** `int total` wraps around once two values near 2^31 are
  added; the tests put eight of them on one level. Use `long` (or `long long`) or `double`.
- **Integer division.** In Java and C++, `total / count` with two integers drops the fraction:
  cast one side to `double` first. In Python, `//` would do the same.
- **Averaging as you go** (`avg += (val - avg) / k`) avoids large sums but adds rounding at
  every step. With 64-bit sums it isn't needed here.
- **Not snapshotting the level size**, or queueing `None` children, breaks the levels exactly as in
  the level-order traversal.
- **Variations** that are the same loop with a different summary per level: the largest value in
  each level, the right side view (the last node of each level), the level with the largest sum,
  and [zigzag order](#/algo/problem/a183_binary_tree_zigzag_level_order_traversal).
