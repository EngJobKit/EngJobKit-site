"""Tests for Maximum Width of Binary Tree. Trees are written in level order with None for a
missing child; the runner builds the TreeNode tree before calling widthOfBinaryTree.

The slow approach (naive() below) runs a level-by-level BFS that keeps a None placeholder for
every missing node between the ends of a level, so a level costs its width rather than its number
of nodes. The time-limited test is two spines that part at the root and run 22 levels down: 45
nodes, but the placeholders add up to about 8 million (about 0.6 s), against 45 visits for the
solution (well under a millisecond), so the limit can be a tight 100 ms. Spines 31 levels deep
(the widest a 32-bit answer allows) would cost the placeholder version about 4 billion steps, so
that test needs no limit to fail it."""

import random
from collections import deque

# Test trees are built as nested [value, left, right] lists, then written in level order.


def level_order(root):
    """Nested [value, left, right] lists to level order, with None for a missing child and the
    trailing Nones removed: the notation the tests use."""
    out, queue = [], deque([root])
    while queue:
        node = queue.popleft()
        if node is None:
            out.append(None)
            continue
        out.append(node[0])
        queue.append(node[1])
        queue.append(node[2])
    while out and out[-1] is None:
        out.pop()
    return out


def parse(values):
    """Level order back to nested [value, left, right] lists (None for an empty tree)."""
    if not values or values[0] is None:
        return None
    root = [values[0], None, None]
    queue, i = deque([root]), 1
    while queue and i < len(values):
        node = queue.popleft()
        for side in (1, 2):
            if i < len(values) and values[i] is not None:
                node[side] = [values[i], None, None]
                queue.append(node[side])
            i += 1
    return root


def hang(node, turns, start=1):
    """Hang a path below node, one new node per letter of turns ('L' or 'R'); return its end."""
    for i, turn in enumerate(turns):
        child = [(start + i) % 100, None, None]
        node[1 if turn == "L" else 2] = child
        node = child
    return node


def stick(n, turns):
    """A path of n nodes; node i+1 hangs off node i on the side turns[i % len(turns)]."""
    root = [0, None, None]
    hang(root, [turns[i % len(turns)] for i in range(n - 1)])
    return level_order(root)


def two_spines(left_turns, right_turns):
    """A root with one path hanging down its left side and one down its right side."""
    root = [0, None, None]
    hang(root, left_turns, 1)
    hang(root, right_turns, 50)
    return level_order(root)


def fork_at_the_bottom(levels):
    """A path down the right side whose last node has two children: `levels` levels deep, the
    widest level has width 2, at positions near 2^levels."""
    root = [0, None, None]
    end = hang(root, "R" * (levels - 2))
    end[1], end[2] = [1, None, None], [2, None, None]
    return level_order(root)


def random_tree(rng, n, max_depth, low=-100, high=100):
    """n nodes in a random shape, no node deeper than max_depth (so no level is wider than
    2^max_depth): each new node takes a random free child slot."""
    root = [rng.randint(low, high), None, None]
    slots = [(root, 1, 1), (root, 2, 1)]
    for _ in range(n - 1):
        k = rng.randrange(len(slots))
        slots[k], slots[-1] = slots[-1], slots[k]
        parent, side, depth = slots.pop()
        child = [rng.randint(low, high), None, None]
        parent[side] = child
        if depth < max_depth:
            slots += [(child, 1, depth + 1), (child, 2, depth + 1)]
    return level_order(root)


SHOWN = [
    {"name": "Example 1", "args": ([1, 2, 3, 4, None, None, 5],), "expect": 4},
    {"name": "Example 2", "args": ([1, 2, 3, None, 4, 5],), "expect": 2},
    {"name": "Example 3", "args": ([1, 2, 3, 4, None, None, 5, 6, None, None, 7],), "expect": 8},
]

HIDDEN = [
    {"name": "one node", "args": ([-3],), "expect": 1},
    {"name": "only left children", "args": (stick(6, "L"),), "expect": 1},
    {"name": "only right children", "args": (stick(5, "R"),), "expect": 1},
    {"name": "zigzag", "args": (stick(7, "LR"),), "expect": 1},
    {"name": "perfect tree, 15 nodes", "args": (list(range(15)),), "expect": 8},
    {
        "name": "the widest level isn't the deepest",
        "args": ([1, 2, 3, 4, 5, 6, 7, None, None, 8],),
        "expect": 4,
    },
    {
        "name": "the ends of a level come from different subtrees",
        "args": ([1, 2, 3, None, 4, 5, None, 6, None, None, 7],),
        "expect": 4,
    },
    {
        "name": "two branches 1,000 levels deep stay side by side",
        "args": (two_spines("L" + "R" * 998, "R" + "L" * 998),),
        "expect": 2,
    },
    {
        "name": "1,000 levels, two children at the bottom",
        "args": (fork_at_the_bottom(1000),),
        "expect": 2,
    },
    {
        "name": "width 2^31 - 1, the largest allowed",
        "args": (two_spines("L" * 30 + "R", "R" * 31),),
        "expect": 2**31 - 1,
    },
    {"name": "3,000 nodes, random shape", "args": (random_tree(random.Random(192), 3000, 24),)},
    {
        "name": "two spines 22 levels deep",
        "args": (two_spines("L" * 22, "R" * 22),),
        "expect": 2**22,
        "limit_ms": 100,
    },
]


def brute(values):
    """Depth-first with exact positions (Python integers don't overflow): record the smallest and
    largest position seen at each depth."""
    root = parse(values)
    lo, hi = {}, {}
    stack = [(root, 0, 0)] if root else []
    while stack:
        node, depth, pos = stack.pop()
        lo[depth] = min(lo.get(depth, pos), pos)
        hi[depth] = max(hi.get(depth, pos), pos)
        if node[1]:
            stack.append((node[1], depth + 1, 2 * pos))
        if node[2]:
            stack.append((node[2], depth + 1, 2 * pos + 1))
    return max((hi[d] - lo[d] + 1 for d in lo), default=0)


def naive(values):
    """Level by level, keeping a None placeholder for each missing node between a level's two
    ends: the width is the trimmed level's length. Correct, but a level costs its width."""
    root = parse(values)
    level, best = [root], 0
    while level:
        lo, hi = 0, len(level) - 1
        while lo <= hi and level[lo] is None:
            lo += 1
        while hi >= lo and level[hi] is None:
            hi -= 1
        if lo > hi:
            break
        level = level[lo : hi + 1]
        best = max(best, len(level))
        level = [c for node in level for c in ((node[1], node[2]) if node else (None, None))]
    return best


def random_cases(rng: random.Random):
    for n in range(1, 17):
        for _ in range(10):
            yield (random_tree(rng, n, 30, -9, 9),)
    for _ in range(40):
        turns = "".join(rng.choice("LR") for _ in range(rng.randint(1, 5)))
        yield (stick(rng.randint(1, 30), turns),)
    for _ in range(20):
        a = "".join(rng.choice("LR") for _ in range(rng.randint(0, 12)))
        b = "".join(rng.choice("LR") for _ in range(rng.randint(0, 12)))
        yield (two_spines(a, b),)
