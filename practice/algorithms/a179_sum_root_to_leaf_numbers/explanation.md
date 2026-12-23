## Understand the problem

Each leaf ends exactly one root-to-leaf path, and each path spells one number, so the answer is a
sum with one term per leaf. On Example 2, the two leaves 3 and 8 give 203 and 248:

```tree
values: 2 0 4 3 null null 8
highlight: 2 0 3
caption: the path to the leaf 3 spells 203
---
values: 2 0 4 3 null null 8
highlight: 2 4 8
caption: the path to the leaf 8 spells 248: the answer is 203 + 248 = 451
```

Edge cases worth naming:

- **A single node** is its own leaf, so the answer is its digit.
- **Leading zeros** are harmless: `[0, 1]` spells 01, which is 1.
- **A node with one child is not a leaf.** In `[1, 2]` the only number is 12; 1 on its own is
  not a path to a leaf, so it is not added.
- **Size.** At most 10 levels means at most 10 digits per number, and the answer is promised to
  fit in 32 bits. Every path's number is at most the answer, so no intermediate value overflows
  either.

## Brute force: spell each path as a string

Walk the tree carrying the digits seen so far as a string, and convert it at each leaf:

```python
class Solution:
    def sumNumbers(self, root: TreeNode | None) -> int:
        total, stack = 0, [(root, "")]
        while stack:
            node, digits = stack.pop()
            digits += str(node.val)  # a new string, one digit longer
            if node.left is None and node.right is None:
                total += int(digits)
            for child in (node.left, node.right):
                if child:
                    stack.append((child, digits))
        return total
```

It is correct, but each step copies the whole string, so it costs O(n · h) time for height h,
plus converting at every leaf. With 10 levels that is fast enough here, but the interviewer is
listening for the observation below, which makes it O(n) with plain integers and works for any
base.

## The key insight: appending a digit is multiply and add

Writing digit `d` after the number `x` shifts every digit of `x` one place left and puts `d` in
the ones place: the new number is `x * 10 + d`. So the number spelled by the path down to a node
follows from its parent's:

```
number(root)  = root.val
number(child) = number(parent) * 10 + child.val
```

That is information flowing **down** the tree, so it travels as an argument. The sums then flow
back **up** as return values: a leaf returns its number, and any other node returns the total of
its children's results. Both directions are described in
[trees](#/algo/learn/data-structures/trees). On Example 2:

```tree
values: 2 0 4 3 null null 8
highlight: 2
dim: 0 4 3 8
caption: the root starts the number: 0 × 10 + 2 = 2
---
values: 2 0 4 3 null null 8
highlight: 0 4
dim: 2 3 8
caption: its children extend it: 2 × 10 + 0 = 20 and 2 × 10 + 4 = 24
---
values: 2 0 4 3 null null 8
highlight: 3 8
dim: 2 0 4
caption: the leaves: 20 × 10 + 3 = 203 and 24 × 10 + 8 = 248
```

| Call | Number passed in | Number here | Returns |
|---|---|---|---|
| 2 | 0 | 2 | 203 + 248 = 451 |
| 0 | 2 | 20 | 203 + 0 = 203 |
| 3 | 20 | 203 | 203, a leaf |
| missing right child of 0 | 20 | none | 0 |
| 4 | 2 | 24 | 0 + 248 = 248 |
| 8 | 24 | 248 | 248, a leaf |

## The solution

```solution
```

Why it is correct: `walk(node, number)` returns the sum, over the leaves below `node`, of the
numbers their paths spell. For `None` that sum is empty, 0. For a leaf it is the one number
`number * 10 + node.val`. For any other node, every leaf below it is below exactly one of its
children, and each child's path number starts with this node's, so the sum splits into the two
children's results.

What to watch for:

- **Return 0 for `None`, not `number`.** Returning the number so far makes a node with one child
  count as a leaf too: `[1, 2]` would give 12 + 1 = 13.
- **`number * 10 + node.val`**, not `node.val * 10 + number`: the new digit goes at the end.
- **Start at 0.** The root then becomes `0 * 10 + root.val`, its own digit.

### Without recursion

A stack of `(node, number)` pairs carries the same information:

```python
class Solution:
    def sumNumbers(self, root: TreeNode | None) -> int:
        total, stack = 0, [(root, 0)]
        while stack:
            node, number = stack.pop()
            number = number * 10 + node.val
            if node.left is None and node.right is None:
                total += number
            for child in (node.left, node.right):
                if child:
                    stack.append((child, number))
        return total
```

## Complexity

- **Time: O(n).** Each node is visited once and does one multiplication and one addition.
- **Space: O(h)** for the recursion or the stack, with h the height. Here h is at most 10, so
  the extra space is tiny; on a general tree it ranges from O(log n) to O(n). See
  [the call stack](#/algo/learn/complexity/the-call-stack).

## Pitfalls and variations

- **Counting the number at `None`** (see above): nodes with a single child get added twice.
- **Overflow** in Java and C++ when the limits grow. Ask how deep the tree can be: a single path
  of ten 9s is already past 2^31, and many 9-digit leaves add up past it too. Use a 64-bit type,
  or the problem may ask for the answer modulo some prime, in which case reduce after each step:
  `(number * 10 + digit) % m`.
- **Binary digits.** In Sum of Root To Leaf Binary Numbers each node holds 0 or 1 and the paths
  spell binary numbers. The same walk works with `number * 2 + bit` (or `number << 1 | bit`).
- **Return the paths themselves** (Binary Tree Paths: `"2->0->3"`). Then you do need a string or
  a list per path. Keep one list, append on the way down and pop on the way back up, and join it
  at each leaf.
- **O(1) extra space.** A Morris traversal threads temporary links through the tree instead of
  using a stack, at the cost of much trickier code. Mention it; don't lead with it.
- [Path Sum](#/algo/problem/a178_path_sum) is the same walk passing a remaining sum down instead
  of a number, and the [tree traversals](#/algo/learn/data-structures/tree-traversals) page
  covers pre-order, which is the order these walks visit nodes.
