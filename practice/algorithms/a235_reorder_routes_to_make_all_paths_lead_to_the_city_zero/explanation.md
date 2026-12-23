## Understand the problem

Forget the directions first. `n` towns joined by `n - 1` roads, with every town reachable, is a
**tree**. Hang it from town 0: every other town gets a parent, the next town on its only route to
0. Example 1 hangs like this. Each town is coloured by the road to its parent: red when that road
points away from 0, green when it already points towards 0.

```mermaid
flowchart TD
  t0((0)):::accent
  t0 -->|"0 → 2: away"| t2((2)):::bad
  t0 ---|"4 → 0: fine"| t4((4)):::good
  t2 ---|"3 → 2: fine"| t3((3)):::good
  t2 -->|"2 → 1: away"| t1((1)):::bad
  t4 -->|"4 → 5: away"| t5((5)):::bad
```

The route from any town to 0 is fixed: climb parent by parent. So town `x` can reach 0 exactly
when every road on its climb points **upwards**, from child to parent. That settles which roads to
reverse:

- A road pointing **up** never needs to change.
- A road pointing **down**, from parent to child, must be reversed: it is the child's only way
  towards 0, and the only way for its whole subtree too.

The answer is simply **the number of roads pointing away from town 0**. In Example 1 those are
`0 → 2`, `2 → 1` and `4 → 5`: 3.

Cases worth naming:

- **Every road already points in** (Example 2): 0.
- **Every road points out** (Example 3, or a star with 0 at its centre and all roads leaving it):
  `n - 1`.
- **Town 0 can be anywhere**: a leaf, the middle of a chain, the hub of a star. A road's
  direction alone (`a < b`, say) says nothing; only its position relative to 0 does.
- **The list is in no particular order.** A road far from 0 can come first.

## Brute force

A natural first attempt grows the set of towns already known to reach 0, starting from `{0}`, by
scanning the road list again and again:

```python
reached, count, remaining = {0}, 0, connections
while remaining:
    left = []
    for a, b in remaining:
        if b in reached:  # a -> b and b gets to 0: so does a
            reached.add(a)
        elif a in reached:  # a -> b leads away from a town that gets to 0
            reached.add(b)
            count += 1
        else:
            left.append((a, b))  # neither end decided yet: try again next pass
    remaining = left
return count
```

It is correct, but one pass can settle as few as one road. When the roads of a long chain are
listed starting from the far end, it takes `n - 1` passes over a list that shrinks by one road
each time: **O(n²)**, about 32 million road checks for 8,000 towns. Checking each road on its own,
by searching to see which of its ends is nearer to 0, is O(n) per road and also O(n²).

## The key insight: one search from town 0, using roads both ways

The order of the list doesn't matter if we walk the tree ourselves. Search outwards from town 0,
crossing roads in **either** direction. Every time the search steps from a town it has reached,
`x`, to a new town `y`, the road between them joins a parent `x` to its child `y`:

- if the road is `x → y`, it points away from 0: count it;
- if the road is `y → x`, it already points towards 0: cost nothing.

To know which case applies, store each road twice with a cost. Road `[a, b]` adds `(b, 1)` to
`a`'s list (stepping from `a` to `b` goes along the road, so the road points away from the side the
search came from) and `(a, 0)` to `b`'s list (stepping from `b` to `a` goes against it). For
Example 1:

| Town | Neighbours as `(town, cost)` |
|---|---|
| 0 | `(2, 1)`, `(4, 0)` |
| 1 | `(2, 0)` |
| 2 | `(0, 0)`, `(3, 0)`, `(1, 1)` |
| 3 | `(2, 1)` |
| 4 | `(0, 1)`, `(5, 1)` |
| 5 | `(4, 0)` |

A [breadth-first search](#/algo/learn/patterns/bfs-by-levels-and-shortest-paths) from 0 then adds
up the cost of each road it uses to reach a new town:

```array
label: queue
values: 0
caption: start at town 0. Reversed so far: 0
---
label: queue
values: 2 4
highlight: 0 1
caption: from 0: road 0 → 2 points away (cost 1), 4 → 0 points in (cost 0). Reversed: 1
---
label: queue
values: 4 3 1
highlight: 1 2
caption: from 2: 0 is already reached, 3 → 2 is fine, 2 → 1 points away. Reversed: 2
---
label: queue
values: 3 1 5
highlight: 2
caption: from 4: 0 is reached, 4 → 5 points away. Reversed: 3
---
label: queue
values: _
caption: 3, 1 and 5 only lead back to reached towns. The answer is 3
```

The roads the search ignores (from 2 back to 0, from 4 back to 0) are the same roads seen from the
child's side, and are skipped because their far end is already reached.

## The solution

```solution
```

**Why it is correct.** In a tree, the search reaches each town `y` other than 0 exactly once, from
its parent `x`, through the road between them. So it looks at every road exactly once, from the
parent's side, and the stored cost says whether that road runs parent to child. The sum is the
number of roads pointing away from 0, and the argument above shows that is both necessary (each
such road blocks its child) and enough (after reversing them, every climb goes upwards).

What to watch for:

- **Search along both directions.** Following only the roads as given, from town 0, gets nowhere
  in Example 2, where every road points into 0.
- **The tree means no cycles**, so the `seen` list could be replaced by remembering each town's
  parent. A seen list is just as cheap and harder to get wrong.
- **A BFS, or a DFS with an explicit stack.** A chain of 50,000 towns makes a recursive DFS 50,000
  calls deep, past the default limit of most languages.

## Complexity

- **Time: O(n).** Building the lists touches each road twice; the search visits each town once and
  scans each list once.
- **Space: O(n)** for the adjacency lists (two entries per road), the seen list and the queue.

## Pitfalls and variations

- **Comparing town numbers** (`a > b` means "points in") has nothing to do with distance from 0.
- **Counting roads that leave town 0 only.** Roads deep in the tree can point the wrong way too
  (`2 → 1` and `4 → 5` in Example 1).
- **Assuming the list is in order**, and deciding each road in one pass by whether one end is
  already known: a road whose ends are both still undecided gets dropped or decided wrongly.
- **Which roads to reverse?** Record the road instead of adding its cost.
- **The best town to host the festival** (*Minimum Edge Reversals So Every Node Is Reachable*):
  run this once from town 0, then move the host across each road. Moving from `x` to its child `y`
  changes the count by exactly one, up if the road was `y → x` (now it points away) and down if it
  was `x → y`. One more traversal gives every town's count in O(n) total: the "rerooting" trick.
- **A general one-way road network, not a tree**: the fewest reversals for a route from `s` to
  `t` is a shortest-path problem where driving a road costs 0 and driving it backwards costs 1,
  solved with a deque-based "0-1 BFS".
- **Counting components instead**: the same search, started from every unreached town, is
  [Number of Provinces](#/algo/problem/a234_number_of_provinces).
