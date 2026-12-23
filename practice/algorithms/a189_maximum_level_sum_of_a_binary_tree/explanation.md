## Understand the problem

A level is every node at the same distance from the root: the root alone is level 1, its children
are level 2, their children level 3. We sum each level and report *which* level wins, not the sum.
On Example 1:

```tree
values: 4 -2 9 7 1 null -3
highlight: 4
caption: level 1: 4
---
values: 4 -2 9 7 1 null -3
highlight: -2 9
caption: level 2: -2 + 9 = 7, the largest
---
values: 4 -2 9 7 1 null -3
highlight: 7 1 -3
caption: level 3: 7 + 1 - 3 = 5
```

Three details decide the edge cases, so pin them down before coding:

- **Ties go to the smaller level number.** In Example 2, levels 2 and 3 both sum to 3: answer 2.
- **Values can be negative.** In Example 3 every level is negative, and the answer is the least
  negative one. A level with more nodes isn't necessarily bigger.
- **Levels count from 1.** A single node is level 1, and that is the answer for a one-node tree.

## Brute force: one walk per level

Find the height h, then for each depth walk down from the root, stopping at that depth, and add up
the nodes found there. It is correct, but every walk passes through all the shallower nodes again,
so it costs O(n · h): fine for a balanced tree, O(n²) for a tall one. A perfect tree of 8,191
nodes with a tail of about 1,000 nodes below it takes about 8.6 million node visits this way,
against about 9,000 for the solution below.

```tree
values: 4 -2 9 7 1 null -3
highlight: 4 -2 9
dim: 7 1 -3
caption: the walk for level 2 passes through the root again
---
values: 4 -2 9 7 1 null -3
highlight: 4 -2 9 7 1 -3
caption: the walk for level 3: the root a third time, level 2 a second time
```

## The key insight: BFS hands you one level at a time

Breadth-first search with a queue visits nodes in order of their distance from the root. Start
the queue with the root; then, in each round, read the queue's length (at that moment the queue
holds exactly one whole level), take out that many nodes while adding up their values, and queue
their children for the next round. This is the loop from
[BFS by levels](#/algo/learn/patterns/bfs-by-levels-and-shortest-paths), with a sum where
[Binary Tree Level Order Traversal](#/algo/problem/a25_binary_tree_level_order_traversal) keeps a
list.

On Example 1, the queue at the start of each round, and the best level so far:

```array
label: queue
values: 4
highlight: 0
caption: round 1 sums 4. Best so far: level 1, sum 4
---
label: queue
values: -2 9
highlight: 0 1
caption: round 2 sums -2 + 9 = 7 > 4. Best so far: level 2, sum 7
---
label: queue
values: 7 1 -3
highlight: 0 1 2
caption: round 3 sums 5, not more than 7. Best stays level 2
```

After round 3 the queue is empty, and the answer is 2.

```mermaid
flowchart LR
  A["level += 1<br/>size = len(queue)"] --> B["take size nodes:<br/>add up values,<br/>queue children"]
  B --> C{"sum > best?"}
  C -- yes --> D["best = sum,<br/>best_level = level"]:::good
  C -- no --> E{"queue empty?"}
  D --> E
  E -- no --> A
  E -- yes --> F["return best_level"]
```

## The solution

```solution
```

Why it works: each round processes exactly one level, so `level_sum` is that level's total, and
every level is compared with the best one before it. The strict `>` matters for ties: a later
level with an equal sum doesn't replace the earlier one, so the smallest level number wins.
Starting `best_sum` at minus infinity guarantees level 1 always becomes the first best, whatever
its sign.

### DFS works too

A depth-first walk that carries the depth can add each value to `sums[depth]`. Afterwards,
`sums.index(max(sums))` is the first (smallest) depth with the largest sum, and adding 1 turns the
0-based depth into a level number:

```python
class Solution:
    def maxLevelSum(self, root: TreeNode | None) -> int:
        sums = []
        stack = [(root, 0)]
        while stack:
            node, depth = stack.pop()
            if depth == len(sums):  # the first node seen at this depth
                sums.append(0)
            sums[depth] += node.val
            for child in (node.left, node.right):
                if child:
                    stack.append((child, depth + 1))
        return sums.index(max(sums)) + 1
```

The visiting order inside a level doesn't matter for a sum, so any order is fine. It is also
O(n), with O(h) for the stack instead of O(w) for the queue.

## Complexity

- **Time: O(n).** Each node is queued once and taken out once, with O(1) work in between.
- **Space: O(w)**, the widest level, for the queue: up to about n/2 for a perfect tree, 1 for a
  stick. The DFS version uses O(h) for the stack and the list of sums.

The sums fit easily: at most 10^4 values of at most 10^5 in size give at most 10^9, inside a
32-bit integer.

## Pitfalls and variations

- **`best_sum = 0`.** On Example 3 no level ever beats 0, and the method returns 0, which isn't a
  level at all. Start at minus infinity, or at level 1's sum.
- **`>=` instead of `>`** returns the *last* of the tied levels: 3 instead of 2 on Example 2.
- **Off by one on the level number.** Counting rounds from 0, or returning the index of the
  maximum without adding 1, reports one level too few.
- **Stopping when the sum drops.** The sums don't rise and then fall: in Example 3 they go -5,
  -14, -1. Every level must be checked.
- **`list.pop(0)`** shifts the whole list on every pop; use `collections.deque.popleft()` (see
  [stacks and queues](#/algo/learn/data-structures/stacks-and-queues)).
- **Variations** that are the same loop with a different summary per level: the average of each
  level, the largest value in each row, the right side view (the last node of each level), and
  [Maximum Depth of Binary Tree](#/algo/problem/a22_maximum_depth_of_binary_tree) (count the
  rounds). Asked for the *smallest* sum instead, flip the comparison and start at plus infinity.
