## Understand the problem

A subtree is a node **together with everything below it**. `subRoot` must match one of those
exactly: same values, same shape, and nothing extra hanging off the bottom. Finding `subRoot`'s
nodes as the top part of something bigger is not enough, which is why Example 2 is `False`:

```tree
values: 6 4 9 2 5 null 11 null null 3
highlight: 4 2 5
dim: 3
caption: 4, 2 and 5 look right, but the subtree at 4 also contains 3
```

Edge cases to say out loud: `subRoot` equal to the whole of `root` is `True`; `subRoot` with more
nodes than `root` is `False`; and a one-node `subRoot` matches only a leaf with that value, never
an inner node.

## Brute force: copy out every subtree

The most literal approach writes out every subtree of `root` (say as a level-order list with
`None` markers, which pins down the shape) and compares each with `subRoot`'s list. It is
correct, but writing out a node's subtree costs its full size, even when the very first value
already differs. Summed over all nodes that is O(n · h) time, and O(n) memory per copy: O(n²) for
a tall, thin tree.

## The key insight: compare in place, stop at the first difference

Instead of copying, walk `subRoot` and the candidate subtree side by side, the lockstep walk of
[Same Tree](#/algo/problem/a23_same_tree), and give up at the first mismatch. Most attempts end
after one comparison, because the values differ. On Example 2:

```tree
values: 6 4 9 2 5 null 11 null null 3
highlight: 6
caption: at 6: 6 is not 4, so this attempt ends at once
---
values: 6 4 9 2 5 null 11 null null 3
highlight: 4 2 5 3
caption: at 4: 4, 2 and 5 match, then 5 has a child where subRoot's 5 has none
---
values: 6 4 9 2 5 null 11 null null 3
highlight: 2 5 3 9 11
dim: 6 4
caption: every other node differs from 4 straight away: False
```

A match can start at any node, so the search must not stop at the first node whose value is
right. Example 3 has three nodes holding 3:

| Attempt at | What the lockstep walk finds | Result |
|---|---|---|
| the root | 3 = 3, then left children 3 and 1 differ | no |
| its left child | 3 = 3, then it has no left child where `subRoot` has 1 | no |
| its right child | 3 = 3, 1 = 1, 2 = 2, and below them both trees end | match |

## The solution

```solution
```

`isSubtree` visits the nodes of `root` in pre-order and asks `same` at each. Each attempt does at
most min(m, size of that subtree) comparisons, so the total is O(m · n) for trees of m and n
nodes. The worst case is equal values everywhere: with a chain of 1,000 zeros for `root` and a
chain of 500 zeros for `subRoot` whose last value is 1, every attempt runs to the last node of
`subRoot`, about 375,000 comparisons in all. At these sizes that is fast, and this is the answer
interviewers expect first.

## Faster: give equal subtrees equal names

The follow-up is "can you do it in O(m + n)?" The idea is to describe every subtree by a
canonical name, so that two subtrees are equal exactly when their names are equal. Then the
question becomes whether `subRoot`'s name appears among the names of `root`'s subtrees.

**Names from a hash map.** Name the empty tree 0. Bottom-up, a node's subtree is fully described
by `(value, left name, right name)`; look that triple up in a
[hash map](#/algo/learn/patterns/hashing) and give it a new number the first time it is seen. On
Example 1:

| Node | Key | Name |
|---|---|---|
| 2 (leaf) | (2, 0, 0) | 1 |
| 5 (leaf) | (5, 0, 0) | 2 |
| 4 | (4, 1, 2) | 3 |
| 11 (leaf) | (11, 0, 0) | 4 |
| 9 | (9, 0, 4) | 5 |
| 6 | (6, 3, 5) | 6 |

`subRoot`'s nodes produce the keys (2, 0, 0), (5, 0, 0) and (4, 1, 2), so its name is 3, which is
the name of `root`'s subtree at 4.

```python
class Solution:
    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:
        names = {}  # (value, left name, right name) -> a number for that exact subtree
        in_root = set()

        def name(node, record):
            if node is None:
                return 0
            key = (node.val, name(node.left, record), name(node.right, record))
            number = names.setdefault(key, len(names) + 1)
            if record:
                in_root.add(number)
            return number

        name(root, True)
        return name(subRoot, False) in in_root
```

Each node does one dictionary lookup on a key of three numbers, so this is O(m + n) expected time
and memory, and it is exact: equal names mean equal subtrees, with no collisions to double-check.

**Names as strings.** Serialize both trees in pre-order, writing a marker such as `#` for every
missing child and a separator before every value, so `[4, 2, 5]` becomes `,4,2,#,#,5,#,#`. Then
search for `subRoot`'s string inside `root`'s with a linear-time string search such as KMP
(Python's `in` is fine in practice). Both details matter: without the markers, `[1, 2, None, 3]`
contains `[2, None, 3]` (both read `2, 3`), and without the leading separator, the tree
`[12, 3]` would contain `[2, 3]`.

## Complexity

- **Lockstep at every node: O(m · n) time** in the worst case, much less when values vary, and
  **O(h) space** for the recursion: `same`'s calls run below `isSubtree`'s, so the stack never
  gets deeper than `root`'s height.
- **Names: O(m + n) time and space**, for the hash map or the two strings.

## Pitfalls and variations

- **Stopping at the first matching value.** Example 3 needs the third 3.
- **Ignoring what hangs below.** A `same` that returns `True` as soon as `subRoot` runs out checks
  whether `subRoot` is a top part of some subtree, a different question; Example 2 tells them
  apart.
- **Serializing without markers or separators**, as above. The hidden tests include both traps.
- **Hashing strings or tuples into one big number** can collide: two different subtrees with
  the same hash. Either compare the trees for real when hashes match, or use the exact names
  from the hash map.
- **Find Duplicate Subtrees** is the same naming idea: report every name that appears twice.
- **Merkle trees** use it at scale: file-sync and version-control systems hash each folder from
  its children's hashes, so two copies can find what differs by comparing a few hashes from the
  top down.
- See [tree traversals](#/algo/learn/data-structures/tree-traversals) for the pre-order walk
  both approaches rely on.
