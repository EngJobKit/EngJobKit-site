## Understand the problem

Every node's ancestors are the nodes on its path up to the root, itself included. The common
ancestors of `p` and `q` are the nodes on both paths, which always share at least the root, and we
want the lowest of them: the node where the two paths from the root part ways.

```tree
values: 7 3 9 5 1 4 8 null null 2 6
highlight: 7 3 5 1 6
caption: Example 1: root to 5 is 7, 3, 5. Root to 6 is 7, 3, 1, 6. They part at 3
```

Two details decide the edge cases:

- **A node is its own ancestor.** If `q` is in `p`'s subtree, the answer is `p` (Example 2). That
  includes the root being one of the two.
- **Both values are in the tree.** The method never has to report "not found", and the solution
  below relies on it (see the variations for when that is not promised).

Values are distinct, so the tests pass `p` and `q` as values and expect a value back. The usual
version passes nodes and compares them by identity; the algorithm is the same.

## Brute force: search top-down

The natural first idea is to steer from the root: if `p` and `q` are both in the left subtree, the
answer is in there, so go left; if both are in the right, go right; if they are on different
sides, or the current node is one of them, stop here.

The trouble is how you learn which side they are on: by searching the subtree. Each step down
searches a whole subtree again, so a node deep in the tree is visited once for every ancestor
above it. That is O(n · h) time for a tree of height h, which is O(n²) on a stick-shaped tree. On
the large test here (a 990-node stick above a perfect tree of 8,191 nodes) it is about 17 million
visits against about 9,000.

A better, still simple approach records the path from the root to `p` and the path to `q` (one
depth-first search each, keeping the current path on a stack), then walks both from the start
while they agree. The last shared node is the answer. That is O(n) time with O(h) extra space, and
it is a fine answer in an interview. One pass can do it without the paths, though.

## The key insight: let each subtree report what it found

Work bottom-up instead. Let `find(node)` search the subtree under `node` and return:

| The subtree contains | `find(node)` returns |
|---|---|
| neither `p` nor `q` | `None` |
| one of them | the node holding it |
| both | their lowest common ancestor |

A node then decides from its children's two reports alone. If **both** report something, one
value is on each side, so the paths split right here: return this node. If only one side reports
something, pass that report up unchanged (it is either `p`, `q` or the answer found deeper). And
a node whose value is `p` or `q` returns itself straight away: if the other value is below it,
it is the answer, and if the other value is elsewhere, its parent needs to hear "found one".

This is a post-order walk, children before the parent. On Example 1, `p = 5` and `q = 6`:

```tree
values: 7 3 9 5 1 4 8 null null 2 6
highlight: 5
dim: 7 3 9 1 4 8 2 6
caption: find(5): 5 is p, so it returns itself without looking below
---
values: 7 3 9 5 1 4 8 null null 2 6
highlight: 2
dim: 7 3 9 4 8
caption: find(2): both children report None, so 2 reports None
---
values: 7 3 9 5 1 4 8 null null 2 6
highlight: 6 1
dim: 7 3 9 4 8
caption: find(6) returns 6 (it is q). 1 hears None and 6: it passes 6 up
---
values: 7 3 9 5 1 4 8 null null 2 6
highlight: 3
dim: 7 9 4 8
caption: find(3) hears 5 from the left and 6 from the right: it returns 3
---
values: 7 3 9 5 1 4 8 null null 2 6
highlight: 3
dim: 9 4 8
caption: 9's subtree holds neither. The root hears 3 and None: it passes 3 up
```

The same walk as a tree of calls, each labelled with what it returns:

```mermaid
flowchart TD
  A["find(7) → 3"]:::accent --> B["find(3) → 3<br/>both sides found one"]:::good
  A --> C["find(9) → None"]:::muted
  B --> D["find(5) → 5<br/>it is p"]
  B --> E["find(1) → 6"]
  E --> F["find(2) → None"]:::muted
  E --> G["find(6) → 6<br/>it is q"]
  C --> H["find(4) → None"]:::muted
  C --> I["find(8) → None"]:::muted
```

## The solution

```solution
```

Why it is correct. Call L the lowest common ancestor. Below L, `p` and `q` are in different
subtrees of L (or L is one of them), so no node below L has both under it, and the reports that
reach L are exactly "found `p`" from one side and "found `q`" from the other (or L returns itself
on the spot because it is `p` or `q`). Either way `find(L)` returns L. Every ancestor above L has
nothing on its other side, because both values are under L, so it passes L up unchanged to the
root.

What to watch for:

- **Stopping at `p` or `q` is safe only because both are in the tree.** If `p` is there and `q` is
  not, the function still returns `p`, which would be wrong if "not found" were possible.
- **Compare against `None`, not truthiness,** if your version returns values rather than nodes: a
  node whose value is 0 would be lost. The tests include an ancestor with value 0.
- **Recursion depth is the tree's height.** The tests go 1,000 levels deep, which is fine for
  recursion in this app. An iterative version needs a stack of nodes and a record of what each
  child reported, so the parent-map approach below is the easier way to avoid recursion.

## Another way: parent pointers and a set

Walk the tree once (any order, with an explicit stack) and record each node's parent in a hash
map. Then put `p` and all its ancestors in a set, and climb from `q` until you reach a node in the
set. It is O(n) time and O(n) extra space, needs no recursion at all, and is easy to get right. The
recursive version is the one interviewers usually expect, because it shows that you can make a
recursive function return exactly the information the parent needs.

## Complexity

- **Time: O(n).** Each node is visited at most once, with O(1) work per visit. The search can
  skip subtrees: it never looks below `p` or `q`.
- **Space: O(h)** for the recursion, where h is the height: O(log n) for a balanced tree, O(n)
  for a stick.

## Pitfalls and variations

- **When `p` or `q` may be missing:** search the whole tree without the early return, count how
  many of the two you found, and return the candidate only if the count is 2.
- **Binary search tree (the easier cousin):** the values say which way to go. If both are smaller
  than the node, go left; if both are larger, go right; otherwise this node is the answer. That is
  O(h) with no searching at all; see
  [binary search trees](#/algo/learn/data-structures/binary-search-trees).
- **Nodes with parent pointers and no root:** climb from both nodes as in finding where two linked
  lists meet. Lift the deeper one until both are at the same depth, then climb together until
  they meet.
- **Many queries on one tree:** precompute each node's depth and its ancestors at distances 1, 2,
  4, 8, and so on ("binary lifting"). Each query then takes O(log n) instead of O(n).
- **The same report-upward pattern** gives the diameter of a tree, whether a tree is balanced, and
  [Maximum Depth of Binary Tree](#/algo/problem/a22_maximum_depth_of_binary_tree): each call returns
  what its parent needs, and the parent combines two reports. More in
  [tree traversals](#/algo/learn/data-structures/tree-traversals).
