## Understand the problem

There are two halves, and you choose the format that joins them. Any format works if it is:

- **Unambiguous:** two different trees never produce the same string, so `deserialize` can know
  which tree was meant.
- **Parseable:** `deserialize` can tell where one value ends and the next begins.

The tests here can only check the round trip: they pass a tree to `roundTrip`, which calls your
two methods, and compare what comes back with what went in. In an interview, though, the
interviewer reads both halves, so they should each be right on their own: `serialize` returns a
string, and `deserialize` builds new nodes from nothing but that string.

The edge cases are where formats break, so list them first:

- **The empty tree** must have a string of its own, and come back as `None`.
- **Negative and multi-digit values** (`-1000`, `1000`) need a clear boundary between tokens.
- **Repeated values** (Example 3) mean the shape can't be inferred from the values.
- **Zeros and negative ones** are real values, so neither can stand for "no node".
- **Deep trees** (a stick of 1,000 nodes) stress recursion and any format that grows with depth.

## Brute force: formats that don't work

There is no slow-but-correct algorithm to start from here; the first ideas fail in other ways.

**A traversal of the values alone is ambiguous.** `[1, 2]` and `[1, None, 2]` both have the
pre-order `1, 2`, and any single value-only traversal has a pair like that:

```tree
values: 1 2
caption: [1, 2]: pre-order 1, 2
---
values: 1 null 2
caption: [1, None, 2]: pre-order 1, 2 as well
```

**Two traversals** (pre-order and in-order) pin the tree down when the values are distinct (see
[Construct Binary Tree from Preorder and Inorder Traversal](#/algo/problem/a172_construct_binary_tree_from_preorder_and_inorder_traversal)),
but not with duplicates like Example 3's three 5s, and they store everything twice.

**Array positions, as in a heap** (the root at index 0, the children of index `i` at `2i + 1`
and `2i + 2`), work well for complete trees. But a chain of 1,000 right children puts its last
node at index 2^1000 - 2, so the array would have to be astronomically large.

## The key insight: write down the missing children too

Value-only traversals lose the shape because they say nothing about where children are missing.
So write that down: a marker such as `#` for every missing child. Pre-order with markers for
Example 1 reads:

```array
label: tokens
values: 6 -3 # 7 # # 10 9 # # #
caption: 6, then -3's subtree (-3 # 7 # #), then 10's subtree (10 9 # # #)
```

Now the string is unambiguous, and reading it back needs no lookahead: read the tokens in the
order they were written. One function `read()` takes the next token. A `#` means "no node here".
Anything else is a node, whose left subtree is whatever the next `read()` returns and whose right
subtree is the `read()` after that. A shared cursor walks the tokens once:

```array
label: tokens
values: 6 -3 # 7 # # 10 9 # # #
pointers: next=0
highlight: 0
caption: read() takes 6: the root. Its left child is the next read()
---
label: tokens
values: 6 -3 # 7 # # 10 9 # # #
pointers: next=1
highlight: 1 2
dim: 0
caption: -3 is 6's left child, and the # after it says -3 has no left child
---
label: tokens
values: 6 -3 # 7 # # 10 9 # # #
pointers: next=3
highlight: 3 4 5
dim: 0..2
caption: 7 is -3's right child, a leaf (# #). -3's subtree is complete
---
label: tokens
values: 6 -3 # 7 # # 10 9 # # #
pointers: next=6
highlight: 6..10
dim: 0..5
caption: so the next token, 10, is 6's right child, with 9 on its left
```

```tree
values: 6 -3 10 null 7 9
highlight: 6 -3 7
caption: built first: 6, then all of its left subtree (-3, 7)
---
values: 6 -3 10 null 7 9
highlight: 10 9
dim: 6 -3 7
caption: then its right subtree: 10 and 9, the same tree that went in
```

Why the reader always knows where a subtree ends: a subtree with k nodes has 2k child slots, k - 1
of them filled by its own nodes (every node except its root), so it is written as k values and
exactly k + 1 markers. The reader finishes a subtree at precisely the token where the writer did.
The same count bounds the size: n values and n + 1 markers, O(n) tokens.

## The solution

```solution
```

Why it is correct, by induction on the size of the tree: the empty tree is written as `#` and
read back as `None`. A non-empty tree is written as its root's value, then its left subtree's
encoding, then its right subtree's. Reading takes the root's value, then reads exactly the left
subtree's tokens (by induction, rebuilding the left subtree), then the right's.

What an interviewer looks for in **serialize**:

- a marker for every missing child, so the shape survives;
- a separator between tokens, so `-3` and `10` don't merge into `-310`;
- O(n) string building: collect tokens in a list and `join` once (a `StringBuilder` in Java),
  not `s = s + token` over and over, which can copy the whole string each time;
- the empty tree handled, and no value (0, -1) doubling as the marker.

And in **deserialize**:

- tokens consumed in exactly the order they were written, through one shared cursor (an
  iterator, or an index the calls share), so the right subtree starts where the left one ended;
- O(n) reading: no `pop(0)` from the front of a list, which shifts all the remaining tokens on
  every call;
- new nodes built from the string alone;
- awareness of recursion depth: both halves recurse as deep as the tree is tall. The tests stop
  at 1,000 levels; for deeper trees, offer an iterative version (an explicit stack, or the level
  order format below).

### Level order works too

The other standard answer writes the tree level by level, also with a marker for each missing
child, which is the notation these tests use. Reading it back takes a queue of the nodes still
waiting for children (see [stacks and queues](#/algo/learn/data-structures/stacks-and-queues)),
and needs no recursion at all:

```python
from collections import deque


def serialize(root):
    tokens, queue = [], deque([root])
    while queue:
        node = queue.popleft()
        if node is None:
            tokens.append("#")
            continue
        tokens.append(str(node.val))
        queue.append(node.left)
        queue.append(node.right)
    return ",".join(tokens)


def deserialize(data):
    tokens = data.split(",")
    if tokens[0] == "#":
        return None
    root = TreeNode(int(tokens[0]))
    queue, i = deque([root]), 1
    while queue:
        node = queue.popleft()
        for side in ("left", "right"):  # the next two tokens are this node's children
            if tokens[i] != "#":
                child = TreeNode(int(tokens[i]))
                setattr(node, side, child)
                queue.append(child)
            i += 1
    return root
```

Both are fine. Pre-order is shorter to write recursively; level order avoids deep recursion and
is easy for a person to read.

## Complexity

- **Time: O(n)** for each half. `serialize` visits each node once and writes 2n + 1 tokens;
  `deserialize` reads each token once and does O(1) work per token.
- **Space: O(n)** for the string and the token list, plus O(h) for the recursion, where h is the
  height (the level-order version uses a queue of up to one level instead).

## Pitfalls and variations

- **No separator.** Without commas, `1, 11` and `11, 1` both become `111`.
- **Using 0 or -1 for "no node".** Both are valid values here; use a token that can't be a number.
- **`tokens.pop(0)`** makes `deserialize` O(n²): for 10,000 nodes that is 20,001 tokens, each pop
  shifting all the rest. Use an iterator, an index, or `collections.deque`.
- **Shrinking the output.** Trailing markers can be dropped (the reader treats a missing token
  as `#`), and a binary format can store the shape in 2n + 1 bits plus the values at a fixed
  width. Worth mentioning if the interviewer asks about size on the wire.
- **Serialize and Deserialize a BST.** In a binary search tree, pre-order without any markers is
  enough: when reading back, a value belongs to the current subtree only if it fits between the
  bounds inherited from its ancestors. Fewer tokens, still O(n).
- **N-ary trees.** Write each node's value followed by its number of children, so the reader knows
  how many subtrees to read next.
- **Serialization as a key.** Find Duplicate Subtrees serializes every subtree (bottom-up) and
  counts equal strings in a hash map; [Same Tree](#/algo/problem/a23_same_tree) can be answered
  by comparing two serializations with markers.
- The building side is also practiced in
  [Construct Binary Tree from Inorder and Postorder Traversal](#/algo/problem/a176_construct_binary_tree_from_inorder_and_postorder_traversal),
  and the orders themselves in [tree traversals](#/algo/learn/data-structures/tree-traversals).
