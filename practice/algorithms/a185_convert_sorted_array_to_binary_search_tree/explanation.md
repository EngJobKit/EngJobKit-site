## Understand the problem

The tree must satisfy two rules at once. As a
[binary search tree](#/algo/learn/data-structures/binary-search-trees), its in-order walk (left
subtree, node, right subtree) must list exactly the values of `nums`, in order. And it must be
**height-balanced**: at every node, the two subtrees' heights differ by at most one, which keeps
the whole tree about log₂ n levels tall.

The order alone is easy to get and useless. Inserting the values one by one, in the order given,
puts each new (larger) value to the right of everything before it:

```tree
values: -6 null -2 null 0 null 5 null 11
caption: inserting sorted values one by one: a valid BST, but a chain of height 5
```

Usually many trees satisfy both rules, and any of them is accepted. With two values either one can
be the root; with five, 0 can be the root with either -6 or -2 heading the left side.

Edge cases: one value (a single node), two values (two right answers), and lengths that are one
more or one less than a power of two minus one (7 values fill three levels exactly, 8 need a
fourth level for one node).

## Brute force

The chain above shows that the insertion order is what matters. A fix that still uses plain BST
insertion: insert the middle value first, then the middles of the two halves, and so on, so the
tree fills level by level. That is n insertions of O(log n) each, O(n log n) in all, plus the
bookkeeping of which range to take the middle of next.

But once you are choosing middles anyway, you can attach each middle in the right place directly
and skip the searching.

## The key insight: the middle value is the root

Make the middle value the root. Everything before it in `nums` is smaller, so it forms the left
subtree; everything after it is larger and forms the right subtree. Each side is again a sorted
array, so build each one the same way. This is
[divide and conquer](#/algo/learn/complexity/divide-and-conquer), and the ranges halve exactly as in
[binary search](#/algo/learn/patterns/binary-search). On Example 1:

```array
label: nums
values: -6 -2 0 5 11
pointers: lo=0 mid=2 hi=4
highlight: 2
caption: build(0, 4): the middle value, 0, is the root
---
label: nums
values: -6 -2 0 5 11
pointers: lo=0 mid=0 hi=1
highlight: 0
dim: 2 3 4
caption: build(0, 1): mid = (0 + 1) // 2 = 0, so -6 roots the left subtree
---
label: nums
values: -6 -2 0 5 11
pointers: lo=1 mid=1 hi=1
highlight: 1
dim: 0 2 3 4
caption: build(1, 1): -2 alone is -6's right child; -6's left range is empty
---
label: nums
values: -6 -2 0 5 11
pointers: lo=3 mid=3 hi=4
highlight: 3
dim: 0 1 2
caption: build(3, 4): 5 roots the right subtree, and 11 becomes its right child
```

The tree grows as the calls return:

```tree
values: 0
caption: the root, from the middle of the whole range
---
values: 0 -6 null null -2
caption: the left half [-6, -2] becomes the left subtree
---
values: 0 -6 5 null -2 null 11
caption: the right half [5, 11] becomes the right subtree
```

**Why it is balanced.** Splitting a range of m values around its middle leaves halves of sizes that
differ by at most one. The height this method gives a range depends only on its size, and never
decreases as the size grows, so two halves whose sizes differ by one get heights that differ by at
most one. That holds at every node.

## The solution

```solution
```

`(lo + hi) // 2` takes the lower middle when the range has an even length; `(lo + hi + 1) // 2`
(the upper middle) works just as well and gives a different, equally valid tree. The tests accept
either.

The recursion depth is the tree's height, about log₂ n, so it is about 14 levels for 10^4 values:
no stack concerns here, in any language.

## Complexity

- **Time: O(n).** Each value becomes exactly one node, with O(1) work per call. (There are also
  n + 1 calls on empty ranges, each O(1).)
- **Space: O(log n)** for the recursion, plus the O(n) nodes of the answer itself.

> **Interview tip.** The tests check correctness only. The common slicing version,
> `build(nums[:mid])` and `build(nums[mid + 1:])`, copies every value once per level, O(n log n)
> in all, and for 10^4 values that is still only a few milliseconds, so no time limit can tell it
> apart. Interviewers do notice, though: pass index bounds and say why.

## Pitfalls and variations

- **Slicing** costs O(n log n) time and O(n) extra memory at any moment, as above.
- **Overflow in `(lo + hi) / 2`** is a classic Java and C++ bug for huge arrays. It can't happen with
  10^4 values, but `lo + (hi - lo) / 2` is the habit to show.
- **Forgetting the empty range** (`lo > hi` returns `None`) recurses forever or reads out of
  bounds. Note it is `>`, not `>=`: a range of one value still makes a node.
- **Convert Sorted List to BST:** with a linked list you can't jump to the middle. Either find it
  with [fast and slow pointers](#/algo/learn/patterns/fast-and-slow-pointers) at every level
  (O(n log n)), or build the tree in in-order: count the nodes, recurse on sizes, and take the next
  list node each time a node is created (O(n)).
- **Balance a BST:** walk it in order into a sorted list, then run this. To check the result, an
  in-order walk must give back the input, which is the idea behind
  [Minimum Absolute Difference in BST](#/algo/problem/a184_minimum_absolute_difference_in_bst).
