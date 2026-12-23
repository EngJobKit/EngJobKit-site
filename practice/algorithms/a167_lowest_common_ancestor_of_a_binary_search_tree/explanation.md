## Understand the problem

A node is a common ancestor of `p` and `q` when both are in its subtree. The root always is one;
we want the deepest. In Example 1 the common ancestors of 10 and 15 are 17, 9 and 12:

```tree
values: 17 9 26 3 12 21 31 null null 10 15
highlight: 17 9 12
dim: 26 3 21 31
caption: 17, 9 and 12 all have 10 and 15 below them; 12 is the lowest
```

A node is in its own subtree, so when one value sits below the other, the upper one is the
answer (Example 3: 9 for `p = 9`, `q = 15`). Edge cases to say out loud: one of the values is the
root (the answer is the root), `p` can be larger than `q`, and the tree can be a long chain.

The tests pass values instead of nodes. That changes nothing in the algorithm: it compares
values with node values either way.

## Brute force: two paths from the root

This works for any binary tree, sorted or not. Find the path from the root to `p` and the path
to `q` with a depth-first search, then walk both from the root while they agree. The last node
they share is the answer:

| Step | Path to 10 | Path to 15 |
|---|---|---|
| 1 | 17 | 17 |
| 2 | 9 | 9 |
| 3 | **12** | **12** |
| 4 | 10 | 15 (the paths part here) |

Searching without the ordering can visit every node, so this is O(n) time, and the paths take
O(h) extra memory for a tree of height h. Using the BST rule to find each path is faster, O(h),
but still makes two passes and stores both paths.

The tests can't time the difference between O(n) and O(h) here: a full walk of 10^4 nodes takes
a few milliseconds. The interviewer still expects the O(h), O(1)-memory walk below, since using
the ordering is the whole point of the question.

## The key insight: follow both values down until they part

The two paths agree from the root down to the answer and then go separate ways. In a BST you can
tell which way each path goes at a node without searching: a smaller value is to the left, a
larger one to the right. So walk one path for both at once:

- **Both smaller** than the node: both are in the left subtree, and so is a lower common
  ancestor. Go left.
- **Both larger**: go right.
- **Anything else**: one is smaller and one larger, or one of them is this node. No child's
  subtree holds both, so this node is the lowest common ancestor.

```mermaid
flowchart TD
  S["node = root"] --> C{"p and q both<br/>smaller than node.val?"}
  C -- yes --> L["node = node.left"]
  L --> C
  C -- no --> D{"both larger?"}
  D -- yes --> R["node = node.right"]
  R --> C
  D -- no --> A["return node.val"]:::good
```

Example 1, `p = 10`, `q = 15`:

```tree
values: 17 9 26 3 12 21 31 null null 10 15
highlight: 17
caption: at 17: 10 and 15 are both smaller, so go left
---
values: 17 9 26 3 12 21 31 null null 10 15
highlight: 9
dim: 17 26 21 31
caption: at 9: both are larger, so go right
---
values: 17 9 26 3 12 21 31 null null 10 15
highlight: 12
dim: 17 9 26 3 21 31
caption: at 12: 10 is smaller and 15 larger, they part here: return 12
```

Example 3, `p = 9`, `q = 15`, stops one step earlier: at 9, `p` equals the node's value, so
neither "both smaller" nor "both larger" holds, and 9 is returned.

## The solution

```solution
```

Why it is correct: the loop keeps one invariant, **both values are in the subtree of `node`**.
It holds at the root, and moving to a child only happens when both values are on that child's
side, so it still holds after. When the loop stops, the values are on different sides or one is
`node` itself. The left subtree then lacks the larger value and the right subtree lacks the
smaller one, so no node below `node` has both: `node` is the lowest.

Notice that this is a plain loop: no recursion and nothing stored, which is what an interviewer
hopes to see. A recursive version (recurse left, recurse right, or return) is also correct but
uses O(h) stack.

## Complexity

- **Time: O(h)**, one step per level along a single path: O(log n) for a balanced tree, O(n) for
  a chain (the 1,000-level tests).
- **Space: O(1).** Two comparisons and one pointer.

## Pitfalls and variations

- **Assuming `p < q`.** Test both values on each side, as above, or swap them first so that
  `p < q`.
- **Missing the "own ancestor" case.** When `q` is in `p`'s subtree the answer is `p`, not `p`'s
  parent. The `else` branch handles it because equality is neither smaller nor larger.
- **The product trick overflows.** `(node.val - p) * (node.val - q) > 0` means "same side", but
  with values up to 10^9 the product reaches about 4 · 10^18, far beyond a 32-bit `int` in Java or
  C++. Use two comparisons, or `long`.
- **Ignoring the ordering.** A general-tree solution passes the tests but is O(n), and the
  interviewer will ask why you didn't use the BST property.
- **LCA in a general binary tree** (no ordering): a post-order walk where each call returns `p`
  or `q` if it finds one below. A node that gets a non-empty answer from both sides is the LCA;
  otherwise it passes up whichever side found something. O(n) time, O(h) stack.
- **With parent pointers**, it becomes the intersection of two linked lists: walk up from both
  nodes, and when one pointer reaches the top, restart it at the other node. They meet at the
  LCA in O(h) time and O(1) memory.
- **Many queries on one tree:** preprocess with binary lifting (each node stores its 2^k-th
  ancestors) to answer each in O(log n).
- The same ordering drives [Validate Binary Search Tree](#/algo/problem/a170_validate_binary_search_tree)
  and [Kth Smallest Element in a BST](#/algo/problem/a171_kth_smallest_element_in_a_bst); see
  [binary search trees](#/algo/learn/data-structures/binary-search-trees).
