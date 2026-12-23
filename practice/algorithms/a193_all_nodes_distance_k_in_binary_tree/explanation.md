## Understand the problem

Distance here ignores which way the links point: one edge up to a parent counts the same as one
edge down to a child. So the nodes `k` edges from the target come in two kinds:

- **Below it:** the nodes `k` levels down in the target's own subtree.
- **Up first:** climb `j` edges to an ancestor (1 ≤ `j` ≤ `k`), then either stop there (when
  `j = k`) or go down `k - j - 1` more levels into the ancestor's *other* subtree, the one that
  doesn't lead back to the target.

On Example 1 (target 2, `k = 2`), the rings around the target look like this:

```tree
values: 6 2 9 0 4 7 null null null 3 5 null 8
highlight: 2
caption: distance 0: the target, 2
---
values: 6 2 9 0 4 7 null null null 3 5 null 8
highlight: 0 4 6
dim: 2
caption: distance 1: its children 0 and 4, and its parent 6
---
values: 6 2 9 0 4 7 null null null 3 5 null 8
highlight: 3 5 9
dim: 2 0 4 6
caption: distance 2: 3 and 5 below 4, and 9 reached through 6
```

Edge cases: `k = 0` returns the target alone; a `k` larger than any distance in the tree returns
`[]`; a target at the root has only the "below" kind; a target that is a leaf has only the "up
first" kind.

## Brute force: each node's distance on its own

The distance between two nodes runs through their lowest common ancestor: up from one to it, then
down to the other. With a parent map, a node can find its distance to the target by climbing
until it reaches one of the target's ancestors, whose distance to the target is known. Do that
for every node and keep those at distance `k`.

Each climb costs up to the height h, so this is O(n · h). On a tall tree that is quadratic: a
perfect tree of 8,191 nodes hanging below a stick of about 1,000 nodes, with the target near the
top, takes about 8 million steps. But all those climbs retrace the same stick: the distances
could be spread out from the target once instead.

## The key insight: the tree is a graph, so use BFS

Once every node knows its parent, the tree is an undirected graph in which each node has up to
three neighbours. "All nodes exactly `k` edges away" in an unweighted graph is what
[breadth-first search](#/algo/learn/patterns/bfs-by-levels-and-shortest-paths) gives: start at the
target, and each round replace the current ring with its unvisited neighbours. After `k` rounds
the ring holds exactly the nodes at distance `k`.

The parent map is an ordinary [hash map](#/algo/learn/data-structures/hash-maps-and-sets) from a
node to its parent, filled by one traversal from the root. The graph for Example 1, with the
parent links the map adds drawn dashed, and the rings around 2 coloured:

```mermaid
flowchart TD
  N6(("#nbsp;6#nbsp;")):::good --> N2(("#nbsp;2#nbsp;")):::accent
  N6 --> N9(("#nbsp;9#nbsp;")):::warn
  N2 --> N0(("#nbsp;0#nbsp;")):::good
  N2 --> N4(("#nbsp;4#nbsp;")):::good
  N9 --> N7(("#nbsp;7#nbsp;"))
  N4 --> N3(("#nbsp;3#nbsp;")):::warn
  N4 --> N5(("#nbsp;5#nbsp;")):::warn
  N7 --> N8(("#nbsp;8#nbsp;"))
  N2 -. parent .-> N6
  N4 -. parent .-> N2
```

Blue is the target, green the first ring and amber the second. Only two of the parent links are
drawn; every node but the root has one. The search keeps a set of visited nodes, because each
link can be walked both ways: from 4, the parent link leads straight back to 2.

```array
label: ring
values: 2
caption: round 0: the target
---
label: ring
values: 0 4 6
caption: round 1: 2's left child, right child and parent
---
label: ring
values: 3 5 9
caption: round 2: 4's children, and 6's unvisited neighbour 9. That's k = 2
```

## The solution

```solution
```

Why it works: BFS reaches nodes in order of their distance from the start, so after round `d`
the ring is exactly the set of nodes at distance `d`. A node joins a ring only if it is unvisited,
so nobody is counted twice, and nobody is counted at the wrong distance: a tree has only one path
between two nodes, so the first time BFS reaches a node is the only time.

Two details: the root's parent is `None`, which the neighbour loop skips like a missing child; and
when the ring empties before round `k` (the tree isn't that deep around the target), the answer is
an empty list.

### Another way: distances from the ancestors

Without a parent map, a recursive search can find the target and report its distance back up.
Each ancestor at distance `d` then adds itself if `d = k`, or collects the nodes `k - d - 1`
levels down in its other subtree:

```python
class Solution:
    def distanceK(self, root: TreeNode | None, target: int, k: int) -> list[int]:
        out = []

        def collect(node, depth):  # the nodes exactly `depth` levels below node
            if node is None or depth < 0:
                return
            if depth == 0:
                out.append(node.val)
                return
            collect(node.left, depth - 1)
            collect(node.right, depth - 1)

        def find(node):  # distance from node down to the target, or -1 if it isn't below
            if node is None:
                return -1
            if node.val == target:
                collect(node, k)
                return 0
            for here, other in ((node.left, node.right), (node.right, node.left)):
                d = find(here)
                if d >= 0:  # the target is in `here`, d + 1 edges from node
                    if d + 1 == k:
                        out.append(node.val)
                    else:
                        collect(other, k - d - 2)
                    return d + 1
            return -1

        find(root)
        return out
```

It is also O(n) (each subtree is searched or collected at most once) and needs no map, but it is
harder to get right under pressure. The graph view is the one to reach for first.

## Complexity

- **Time: O(n).** Building the parent map visits every node once, and the BFS visits each node at
  most once, looking at three neighbours each.
- **Space: O(n)** for the parent map and the visited set, plus one ring at a time.

## Pitfalls and variations

- **No visited set.** Without it, a child steps back up to its parent in the next round, and the
  rings fill with nodes at the wrong distance (or the search never ends).
- **Only searching down.** Collecting `k` levels below the target misses everything in Example 2.
- **Losing the target as a node.** The map and the BFS work on nodes; with distinct values you
  could key them by value instead, but don't mix the two.
- **`k = 0`** must return the target itself, not an empty list.
- **Variations** on the same parent map plus BFS: all nodes *within* distance `k` (keep every
  ring); the nearest leaf to a node (stop at the first ring that contains a leaf); and the time
  for something spreading from one node to cover the whole tree (the number of rounds until the
  rings run out).
- The graph view comes from [graph traversal](#/algo/learn/patterns/graph-traversal); see also
  [Clone Graph](#/algo/problem/a10_clone_graph) for BFS with a visited map on a real graph.
