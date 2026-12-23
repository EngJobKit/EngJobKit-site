## Understand the problem

We want the smallest gap between any two values in the tree. The tree is a
[binary search tree](#/algo/learn/data-structures/binary-search-trees), and that is the whole
point: it already knows the sorted order of its values.

Take Example 2. Written in sorted order, its values are 30, 45, 50, 60, 80, and the gaps between
neighbours are 15, 5, 10 and 20:

```array
label: sorted
values: 30 45 50 60 80
highlight: 1 2
caption: the smallest gap between neighbours is 50 - 45 = 5
```

In the tree, 45 and 50 are not parent and child. 45 is the largest value in the root's left
subtree, so it sits at the bottom of that subtree, as far right as it can go:

```tree
values: 50 30 80 null 45 60
highlight: 50 45
caption: the closest pair is spread across two levels, not joined by an edge
```

Edge cases: two nodes (one pair), a stick-shaped tree (every node has one child, as when values are
inserted in sorted order), and a value of 0, which trips up code that treats 0 as "nothing yet".

## Brute force

Collect every value and compare every pair: O(n²) time. On the 8,191-node test here that is about
33 million pairs.

A big improvement needs no tree knowledge: collect the values, sort them, and take the smallest gap
between neighbours. That is O(n log n) time and O(n) extra space, and it would work on any binary
tree. It passes the tests, but it ignores that a binary search tree hands you the sorted order for
free.

## The key insight: in-order is sorted order

Two facts together give an O(n) walk with no list at all:

- **An in-order traversal of a BST visits the values in increasing order:** everything in the left
  subtree is smaller than the node and everything in the right subtree larger, so "left, node,
  right" lists them smallest first. See [tree traversals](#/algo/learn/data-structures/tree-traversals).
- **In sorted order the closest pair is always two neighbours.** If a < b < c, then c - a is larger
  than b - a, so a pair that skips over a value can never beat the pair of neighbours inside it.

So walk the tree in order and remember only the previous value. Each new value is compared with
the one before it, which keeps a single piece of
[running state](#/algo/learn/patterns/running-state-in-one-pass). On Example 2:

```tree
values: 50 30 80 null 45 60
highlight: 30
dim: 50 80 45 60
caption: in-order starts at 30, the smallest value: prev = 30, no gap yet
---
values: 50 30 80 null 45 60
highlight: 45
dim: 50 80 60
caption: then 45, the right child of 30: gap 45 - 30 = 15, best = 15
---
values: 50 30 80 null 45 60
highlight: 50
dim: 30 45 80 60
caption: the left subtree is done, so the root: gap 50 - 45 = 5, best = 5
---
values: 50 30 80 null 45 60
highlight: 60
dim: 30 45 50 80
caption: then 60, the leftmost node on the right: gap 10, best stays 5
---
values: 50 30 80 null 45 60
highlight: 80
dim: 30 45 50 60
caption: last, 80: gap 20. The answer is 5
```

## The solution

```solution
```

Why it is correct: the walk visits the values in sorted order, and it compares every pair of
neighbours in that order, which is where the closest pair must be.

What to watch for:

- **`prev` must start as "nothing".** `None` in Python, a null `Integer` in Java, or -1 in C++
  (the values are never negative). Testing `if prev:` skips a real previous value of 0; the tests
  include one.
- **No `abs` is needed.** The values come in increasing order, so `node.val - prev` is always
  positive.
- **Reset the state on every call.** The Java version keeps `best` and `prev` in fields and sets
  them at the start of `getMinimumDifference`, so a second call on the same object starts clean.
- **Recursion depth is the height.** The tests have a 1,000-level stick, which is fine here. Without
  recursion, use the explicit-stack in-order walk from the foundations page: push left children,
  pop, compare, go right.

## Complexity

- **Time: O(n).** Each node is visited once, with O(1) work.
- **Space: O(h)** for the recursion, where h is the height: O(log n) for a balanced tree, O(n) for
  a stick. Nothing else is stored, unlike the sort-based version's O(n) list.

## Pitfalls and variations

- **Comparing only parents with children** misses the answer in Example 2, where the closest pair
  is a node and its in-order predecessor, two levels apart.
- **A plain binary tree** has no useful order: there you collect and sort, O(n log n).
- **Minimum Distance Between BST Nodes** is the same problem under another name.
- **The same in-order walk** solves Validate Binary Search Tree (each value must be larger than
  `prev`), the k-th smallest value (stop after k visits), and Recover Binary Search Tree (two
  swapped nodes show up as the places where a value is smaller than `prev`).
- **Closest value to a target** in a BST goes the other way: walk down from the root, steering
  left or right as in a binary search, in O(h).
- Building a balanced BST from sorted values is the reverse of this walk; see
  [Convert Sorted Array to Binary Search Tree](#/algo/problem/a185_convert_sorted_array_to_binary_search_tree).
