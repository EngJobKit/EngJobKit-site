## Understand the problem

A path here is any run of nodes going straight down: pick a start node, then repeatedly step to a
child. It can start and stop anywhere, and a single node counts. In Example 1, with
`targetSum = 6`, there are three:

```tree
values: 5 1 8 3 6 -2 4
highlight: 5 1
caption: 5 → 1 starts at the root and stops above the leaves
---
values: 5 1 8 3 6 -2 4
highlight: 6
caption: the single node 6
---
values: 5 1 8 3 6 -2 4
highlight: 8 -2
caption: 8 → -2 starts below the root
```

1 → 5 → 8 is not a path, even though the three nodes are connected: it would go up to 5 and back
down. Paths never bend.

Edge cases to ask about or test:

- **Negative values** mean a running sum can pass the target and come back, so you can't stop a
  walk early when the sum gets "too big".
- **Paths overlap and nest** (Examples 2 and 3), and each one counts separately.
- **Large values.** Up to 1,000 values of size 10^9 on one path add up to about 10^12, which
  overflows a 32-bit `int` in Java or C++.
- **The empty tree** has no paths: 0.

## Brute force: a walk from every node

For each node, walk every downward path that starts there, keeping a running total, and count the
times it equals the target:

```python
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> int:
        def from_here(node, need):
            if node is None:
                return 0
            need -= node.val
            return (need == 0) + from_here(node.left, need) + from_here(node.right, need)

        if root is None:
            return 0
        return (
            from_here(root, targetSum)
            + self.pathSum(root.left, targetSum)
            + self.pathSum(root.right, targetSum)
        )
```

Each node is visited once by the walk from each of its ancestors (and itself), so the cost is the
sum of all depths: O(n log n) for a balanced tree, but **O(n²)** for a chain. The large test here
has about 16,000 nodes sitting about 1,000 levels deep: some 17 million steps, against about
17,000 for the solution below.

## The key insight: prefix sums along the path

Fix the node being visited and look only at the path from the root down to it, as if it were an
array. The paths that **end** at this node are exactly the suffixes of that array. Counting
suffixes with a given sum is the array problem "count subarrays that sum to k", and it has a
standard trick: [prefix sums with a hash map](#/algo/learn/patterns/subarray-sums-with-a-hash-map).

Let `running(x)` be the sum of the values from the root down to x, with 0 for "nothing yet" above
the root. The values strictly below an ancestor `a`, down to the current node, add up to
`running(node) - running(a)`. So a path ending here hits the target exactly when an ancestor (or
the empty prefix) has `running(a) = running(node) - targetSum`. At -2 in Example 1:

```array
label: path
values: _ 5 8 -2
indices: false
caption: the root-to-node path, with an empty start
---
label: running
values: 0 5 13 11
indices: false
highlight: 1 3
caption: 11 - 5 = 6: the values after the 5 (8 and -2) sum to the target
```

So, walking the tree depth-first, keep a hash map from running sum to how many of the current
node's ancestors have it. At each node, add `map[running - targetSum]` to the count, then record
the node's own running sum for its descendants. Here is the whole walk on Example 1:

| Visit | Running sum | Looks for | Map of the sums above it | Paths found |
|---|---|---|---|---|
| 5 | 5 | -1 | {0} | 0 |
| 1 | 6 | 0 | {0, 5} | 1: 5 → 1 |
| 3 | 9 | 3 | {0, 5, 6} | 0 |
| 6 | 12 | 6 | {0, 5, 6} | 1: the 6 alone |
| 8 | 13 | 7 | {0, 5} | 0 |
| -2 | 11 | 5 | {0, 5, 13} | 1: 8 → -2 |
| 4 | 17 | 11 | {0, 5, 13} | 0 |

### Why sums must be removed on the way back

The map must hold the sums of the current node's **ancestors only**. When the walk finishes a
node's subtree and goes back up, it removes that node's sum. Look at the last row: -2's running sum
is 11, exactly what 4 looks for. If it were still in the map, 4 would count a "path" from below -2
to 4, which would have to cross from one subtree into the other:

```tree
values: 5 1 8 3 6 -2 4
highlight: -2 4
dim: 1 3 6
caption: 17 - 11 = 6, but -2 is 4's sibling, not its ancestor: no such path
```

This is the same add-before, remove-after discipline as [backtracking](#/algo/learn/patterns/backtracking).

## The solution

```solution
```

Why it is correct: every downward path has one bottom node, and when the walk is at that node, the
map holds exactly the running sums of the nodes above it (plus the empty prefix), one entry per
possible start. Each start whose sum is `running - targetSum` gives one path with the target sum,
so each path is counted once, at its bottom node.

What to watch for:

- **Start the map with `{0: 1}`.** Without the empty prefix, paths that start at the root are
  missed (5 → 1 in Example 1).
- **Look up before you add.** Adding the node's own sum first would, when `targetSum` is 0, count
  an empty path at every node.
- **Remove the sum after both children,** not after the left one, and decrement its count, deleting
  the key only at zero: two ancestors can share a running sum (Example 2).
- **Use 64-bit sums in Java and C++.** An `int` wraps around, and a path whose real sum is
  `targetSum + 2^32` then looks like a match; two tests check exactly that.

## Complexity

- **Time: O(n)** on average: one visit per node, each with O(1) hash-map work.
- **Space: O(h)**: the recursion and the map both hold at most one entry per node on the current
  path. That is O(log n) for a balanced tree and O(n) for a chain.

## Pitfalls and variations

- **Counting bent paths** (left child, node, right child) answers a different question: here a path
  must go straight down.
- **Pruning when the sum passes the target** is wrong with negative values: the sum can come back.
- **A list instead of the map.** Keeping the running sums in a list and counting matches with
  `list.count` is still O(n · h). Its inner loop runs in C, so on these 1,000-level trees it is
  fast enough to pass, but it degrades to O(n²) on a deep chain. Say so, and use the map.
- **Path Sum** (is there a root-to-leaf path with the sum?) and **Path Sum II** (list those
  paths) are the root-to-leaf versions: a plain walk carrying the remaining sum.
- **Binary Tree Maximum Path Sum** allows bent paths and asks for the largest sum: each node
  returns the best downward path to its parent and considers bending at itself.
- **The array version**, counting subarrays with sum k, is this with the tree replaced by one
  path; see [prefix sums](#/algo/learn/patterns/prefix-sums-and-products).
