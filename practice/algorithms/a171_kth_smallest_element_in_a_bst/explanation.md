## Understand the problem

We want the value that would sit at position `k` (counting from 1) if all the values were
sorted. A BST keeps its values in sorted order already, just spread across a tree: everything
left of a node is smaller, everything right of it is larger. Reading the tree left to right, an
**in-order** walk (left subtree, node, right subtree), gives the values in increasing order. For
Example 1:

| In-order position | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Value | 3 | 4 | 6 | 9 | 12 | 15 | 18 |

So `k = 3` gives 6, `k = 5` gives the root 12, and `k = 7` the largest value, 18.

Edge cases: `k = 1` is the leftmost node, which in a chain of left children (Example 3) is at the
very bottom; `k = n` is the rightmost node; and a tree of one node has `k = 1`. `k` is 1-based,
so the answer is at index `k - 1` of a sorted list.

## Brute force: collect and sort

Collect every value with any traversal, sort, and return `values[k - 1]`: O(n log n) time and
O(n) memory. Collecting in order instead makes the sort unnecessary, O(n). Both read all n values
even when `k = 1` and the answer is a few steps from the root.

The tests can't time the difference between reading all n values and stopping after k: a full
walk of 10^4 nodes takes a few milliseconds. The interviewer still expects the walk to stop at
the `k`-th value, and usually follows up with the question at the end of this page.

## The key insight: an in-order walk can stop early

Write the in-order walk with an explicit [stack](#/algo/learn/data-structures/stacks-and-queues)
so that it can stop at any moment. The smallest value not yet visited is always at the end of a
leftward path, so:

**Step 1.** From the current node, go left as far as possible, pushing every node on the way.

**Step 2.** Pop the top node. Nothing smaller is left unvisited, so it is the next value in
sorted order. Count it, and return it if it is the `k`-th.

**Step 3.** Move to the popped node's right child (the next larger values are in there) and
repeat from Step 1.

On Example 1 with `k = 3` (the top of the stack is drawn at the top):

```array
label: stack
direction: vertical
values: 12 6 3
highlight: 2
caption: go left from the root, pushing 12, 6, 3. Pop 3: count 1
---
label: stack
direction: vertical
values: 12 6 4
highlight: 2
caption: 3's right child is 4, with no left child: push it. Pop 4: count 2
---
label: stack
direction: vertical
values: 12 6
highlight: 1
caption: 4 has no right child. Pop 6: count 3 = k, so return 6
```

```tree
values: 12 6 18 3 9 15 null null 4
highlight: 3 4 6
dim: 9 15 18
caption: visited 3, 4, 6, then stopped: 9, 15 and 18 are never reached
```

## The solution

```solution
```

Why it works: the stack always holds the nodes whose left subtree is being visited and that have
not been visited themselves, with the deepest on top. Popping takes the smallest of them, and
since its left subtree is finished, it is the smallest unvisited value overall. Its right
subtree holds exactly the values between it and the next node on the stack, so walking that next
keeps the order. The pops therefore come out in increasing order, and the `k`-th pop is the
answer.

A recursive in-order walk with a counter works too, but stopping early takes some plumbing: each
call must pass a found value back up and the callers must stop when they see one. Test for it
with `is not None`, since 0 is a valid value.

```python
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        def walk(node):
            nonlocal k
            if node is None:
                return None
            found = walk(node.left)
            if found is not None:
                return found
            k -= 1
            if k == 0:
                return node.val
            return walk(node.right)

        return walk(root)
```

## Complexity

- **Time: O(h + k)**, where h is the height. Every node pushed is either popped (k pops) or still
  on the stack when we return (at most h of them), so there are at most h + k pushes. That is
  O(log n + k) for a balanced tree and O(n) in the worst case.
- **Space: O(h)** for the stack.

## Follow-up: many queries on a changing tree

"What if the tree is modified often and you are asked for the k-th smallest again and again?"
Store in every node the **size** of its subtree. Then a query is a single walk down: with
`left = size(node.left)`, the answer is in the left subtree if `k <= left`, is the node itself if
`k == left + 1`, and otherwise is the `(k - left - 1)`-th smallest of the right subtree. For
Example 1 the sizes are 12: 7, 6: 4, 3: 2, 18: 2, and 1 for the leaves. Asking for `k = 3`:

| At | Left subtree size | Decision |
|---|---|---|
| 12 | 4 | 3 <= 4: go left |
| 6 | 2 | 3 == 2 + 1: the answer is 6 |

Each query is O(h), and an insert or delete adds or subtracts 1 along its path, also O(h). On a
[self-balancing tree](#/algo/learn/data-structures/balanced-trees) that makes everything
O(log n). This structure is called an order-statistic tree.

## Pitfalls and variations

- **Off by one.** `k` counts from 1: the answer is the `k`-th pop, or `values[k - 1]`.
- **Not stopping.** Recording the answer in a variable but letting the walk finish is correct
  but O(n); the interviewer will ask you to stop early.
- **`if found:`** in the recursive version treats a found value of 0 as "not found".
- **Kth largest:** walk in reverse order (right subtree, node, left subtree), or ask for the
  `(n - k + 1)`-th smallest.
- **A BST iterator** (`next()` returns the next smallest) is this same stack, kept between
  calls: amortized O(1) per call and O(h) memory.
- **Morris traversal** visits in order with O(1) extra memory by temporarily pointing each
  node's in-order predecessor back at it, then restoring the links.
- The in-order order also checks a BST, in
  [Validate Binary Search Tree](#/algo/problem/a170_validate_binary_search_tree); see
  [tree traversals](#/algo/learn/data-structures/tree-traversals) and
  [binary search trees](#/algo/learn/data-structures/binary-search-trees).
