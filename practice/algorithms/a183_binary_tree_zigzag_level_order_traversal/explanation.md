## Understand the problem

Group the nodes by level, as in
[Binary Tree Level Order Traversal](#/algo/problem/a25_binary_tree_level_order_traversal), then
read the levels in alternating directions: level 0 (the root) left to right, level 1 right to
left, level 2 left to right, and so on.

```tree
values: 8 3 10 1 6 null 14 null null 4 7 13
highlight: 3 10
caption: level 1 reads right to left: [10, 3]
---
values: 8 3 10 1 6 null 14 null null 4 7 13
highlight: 1 6 14
caption: level 2 reads left to right: [1, 6, 14]
---
values: 8 3 10 1 6 null 14 null null 4 7 13
highlight: 4 7 13
caption: level 3 reads right to left: [13, 7, 4]
```

The direction depends only on the level's number, never on where a node hangs: 4 and 7 are
children of 6 and 13 is a child of 14, but all three are on level 3 and are read as one row.

Edge cases: an empty tree returns `[]`; a level with one node reads the same both ways; a
stick-shaped tree gives one single-value list per level.

## Brute force: one walk per level

Find the height h, then for each depth d walk down from the root collecting the nodes at depth d
(left before right), and reverse the list when d is odd. It is correct, but each walk passes
through all the shallower nodes again: O(n · h) time, which is O(n²) for a tall tree. On the large
test here (a perfect tree of 8,191 nodes with a 987-node tail) that is about 8.6 million visits
against about 9,000.

## The key insight: zigzag is about reading, not visiting

Which nodes make up a level doesn't change with the direction; only the order we write them down
does. So run the ordinary
[BFS by levels](#/algo/learn/patterns/bfs-by-levels-and-shortest-paths), which hands out each
level left to right, and reverse the list of every odd level before appending it.

Start a queue with the root. In each round, read the queue's length (exactly one level), take
that many nodes out, record their values, and queue their children, always left before right. On
Example 1:

```array
label: queue
values: 8
highlight: 0
caption: round 0 takes [8]. Even level: append [8]
---
label: queue
values: 3 10
highlight: 0 1
caption: round 1 takes [3, 10]. Odd level: append it reversed, [10, 3]
---
label: queue
values: 1 6 14
highlight: 0 1 2
caption: round 2 takes [1, 6, 14]. Even level: append [1, 6, 14]
---
label: queue
values: 4 7 13
highlight: 0 1 2
caption: round 3 takes [4, 7, 13]. Odd level: append [13, 7, 4]
```

The queue itself never zigzags: it always holds a level in left-to-right order, and that is what
keeps the next level right.

### The trap: flipping the order children are queued in

A tempting shortcut is to skip the reversal and instead queue each node's children right first on
alternate levels. It gets level 1 right and then goes wrong, because a queue keeps the order the
parents were taken out in, and on level 1 the parents were taken out backwards:

```array
label: queue
values: 10 3
highlight: 0 1
caption: 8 queued its right child first: level 1 = [10, 3], correct so far
---
label: queue
values: 14 1 6
highlight: 0
caption: 10 is taken first, so its child 14 comes before 3's: [14, 1, 6], wrong
```

The fix needs a stack, not a queue (see the two-stack version below), or the plain reversal.

## The solution

```solution
```

`len(levels)` is the number of the level about to be added, so `len(levels) % 2 == 1` picks out
levels 1, 3, 5 and so on. Reversing a list of k values costs O(k), and the levels' sizes add up to
n, so all the reversals together cost O(n), the same as the traversal.

Instead of reversing, you can build each odd level with a `deque` and `appendleft`, or write the
values into a list of the level's size from the back (`level[size - 1 - i] = node.val`). All three
do the same O(n) work.

## Another way: two stacks

A stack gives things back in reverse order, which is exactly the zigzag. Keep the current level on
a stack. Pop each node, record it, and push its children onto the next level's stack: left then
right on even levels, right then left on odd ones. The pushing order and the stack's reversal
cancel out in just the right way:

```python
class Solution:
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:
        levels = []
        current = [root] if root else []
        left_to_right = True
        while current:
            level, nxt = [], []
            while current:
                node = current.pop()
                level.append(node.val)
                first, second = (
                    (node.left, node.right) if left_to_right else (node.right, node.left)
                )
                for child in (first, second):
                    if child:
                        nxt.append(child)
            levels.append(level)
            current, left_to_right = nxt, not left_to_right
        return levels
```

On Example 1: popping 10 then 3 from `[3, 10]` gives level 1 as [10, 3], and pushing right-then-left
leaves `[14, 6, 1]`, which pops as 1, 6, 14 for level 2. It is a classic answer, but it is easier to
get wrong than "BFS, then reverse the odd levels", and no faster.

## Complexity

- **Time: O(n).** Each node is queued and dequeued once, and each value is reversed at most once.
- **Space: O(w)** for the queue, where w is the widest level (up to about n/2), plus the output,
  which holds all n values.

## Pitfalls and variations

- **Flipping the child order in a single queue** gives wrong levels from level 2 on whenever a
  level has more than one parent. The tests include such levels.
- **Deciding the direction by parity of the node count** or by anything other than the level number
  breaks on ragged trees. Count levels.
- **`list.insert(0, x)`** to build a reversed level costs O(k) per insert, O(k²) per level. A
  deque's `appendleft` or one `reverse()` at the end is O(k).
- **Empty tree:** return `[]`, not `[[]]`.
- **Variations:** bottom-up level order (reverse the list of levels), the right side view (the last
  value of each level), and
  [averages per level](#/algo/problem/a182_average_of_levels_in_binary_tree). All are the same
  BFS with a different thing done to each finished level.
