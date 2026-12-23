## Understand the problem

Two rules let you combine facts:

- **Invert**: `a / b = v` also gives `b / a = 1 / v`.
- **Chain**: `(a / b) · (b / c) = a / c`. The `b` cancels.

So the facts form a weighted [graph](#/algo/learn/data-structures/graphs): one node per variable,
and for each fact `a / b = v` an edge `a → b` of weight `v` plus an edge `b → a` of weight `1 / v`.
The answer to `c / d` is the **product of the weights along a path** from `c` to `d`. Example 3:

```mermaid
flowchart LR
  m((m)) -->|"m/n = 3"| n((n))
  n -->|"n/m = 1/3"| m
  o((o)) -->|"o/n = 1.5"| n
  n -->|"n/o = 1/1.5"| o
  o -->|"o/p = 2"| p((p))
  p -->|"p/o = 0.5"| o
```

`m / p` follows `m → n → o → p`: `3 · (1/1.5) · 2 = 4`. The middle step uses the fact `o / n = 1.5`
backwards, which is why both directions are needed.

The cases that give `-1.0`:

- **A variable that appears in no equation**, even when it is divided by itself: nothing says it
  is a nonzero number. (`w / w` in Example 1.)
- **Two variables in different groups**: no path joins them (`a1 / e1` in Example 2).

And `x / x` for a known `x` is `1.0`: the empty path, product 1.

## Brute force

Work out the ratio of *every* pair of variables before looking at the queries: start from the
facts and, whenever `i / k` and `k / j` are known but `i / j` isn't, fill it in. Done in the right
order (Floyd-Warshall's: for each `k`, every `i`, every `j`), one pass suffices, and each query is
then a lookup. It costs **O(V³)** for V variables: with up to 400 variables, 64 million steps,
far more work than a few queries need.

The tempting search is worse. A recursive DFS from `c` that marks a variable while it is on the
current path and **unmarks it when it backs out** does find the answer, but unmarking lets it
reach the same variable again by another route, so it explores every *simple path*. In a chain of
diamonds, where each pair of variables is linked to both of the next pair, the number of paths
doubles with each pair:

```mermaid
flowchart LR
  x0((x0)) --- x2((x2))
  x0 --- x3((x3))
  x1((x1)) --- x2
  x1 --- x3
  x2 --- x4((x4))
  x2 --- x5((x5))
  x3 --- x4
  x3 --- x5
  y0((y0)):::bad --- y1((y1)):::bad
```

When the answer is `-1.0` (here `x0 / y0`), the search can't stop early and tries all of them: 30
diamonds is over a billion paths.

## The key insight: any path will do

The facts never contradict each other, so **every path from `c` to `d` gives the same product**.
That means we need only one path, and a variable reached once never needs reaching again: a plain
BFS (or DFS) with a visited set that stays marked, each variable visited once. While searching,
carry for each variable `x` the product so far, which is `c / x`. Crossing an edge `x → y`
multiplies it by `x / y`.

On Example 3, querying `m / p`:

```grid
collabels: m n o p
rowlabels: m/x
1 _ _ _
highlight: 0,0
caption: start: m / m = 1. The queue holds m
---
collabels: m n o p
rowlabels: m/x
1 3 _ _
highlight: 0,1
caption: take m. Edge m -> n has weight 3, so m / n = 1 · 3
---
collabels: m n o p
rowlabels: m/x
1 3 2 _
highlight: 0,2
caption: take n. Edge n -> o has weight 1/1.5, so m / o = 3 / 1.5 = 2
---
collabels: m n o p
rowlabels: m/x
1 3 2 4
highlight: 0,3
caption: take o. Edge o -> p has weight 2, so m / p = 4. p is the goal
```

## The solution

```solution
```

**Why it works.** Every value stored in `found` is a product of weights along some path from
`start`, so `found[x]` really is `start / x`. BFS reaches every variable connected to `start`, so if
`goal` is connected it is found, and its value is right whichever path reached it first, because
all paths agree. If `goal` isn't reached, nothing links the two and the answer is `-1.0`.

What to watch for:

- **Check that both variables are known before searching.** Otherwise `w / w` returns `1.0`
  through the `x == goal` check at the start of the search. In C++, `graph[x]` on a missing key
  quietly inserts it, which breaks the same check for later queries: use `find`.
- **Add both directions of each fact.** With `a → b` alone, `b / a` and every chain that runs
  against a fact (Example 3) come out as `-1.0`.
- **Compare floats with a tolerance.** Different paths multiply in different orders and may differ
  in the last bits; that is why the tests accept answers within `10^-5`.

## Another way: weighted union-find

When there are many queries, searching for each one repeats work. A
[union-find](#/algo/learn/data-structures/union-find) that also stores, for every variable, its
ratio to its parent answers each query in nearly O(1). `find(x)` returns the root and, as it
compresses the path, updates `weight[x]` to `x / root`. Two variables in the same group then give
`c / d = (c / root) / (d / root)`.

```python
class Solution:
    def calcEquation(
        self, equations: list[list[str]], values: list[float], queries: list[list[str]]
    ) -> list[float]:
        parent: dict[str, str] = {}
        weight: dict[str, float] = {}  # weight[x] = x / parent[x]

        def find(x: str) -> str:
            if parent[x] != x:
                root = find(parent[x])  # now weight[parent[x]] = parent[x] / root
                weight[x] *= weight[parent[x]]
                parent[x] = root
            return parent[x]

        for (a, b), value in zip(equations, values, strict=True):
            for v in (a, b):
                if v not in parent:
                    parent[v], weight[v] = v, 1.0
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb
                weight[ra] = value * weight[b] / weight[a]  # ra/rb = ra/a · a/b · b/rb

        answers = []
        for c, d in queries:
            if c not in parent or d not in parent or find(c) != find(d):
                answers.append(-1.0)
            else:
                answers.append(weight[c] / weight[d])
        return answers
```

## Complexity

With V variables, E equations and Q queries:

- **Time: O(E + Q · (V + E))** for the BFS version: building the graph is O(E), and each query
  searches at most one group. Weighted union-find is O((E + Q) · α(V)) with union by size added,
  and close to it with path compression alone.
- **Space: O(V + E)** for the graph, plus O(V) for one search's `found` map and queue.

## Pitfalls and variations

- **Unmarking on the way back** turns a linear search into an exponential one, as above. Mark
  each variable once and leave it marked.
- **`x / x` for an unknown `x`** is `-1.0`, not `1.0`.
- **Recursion depth.** A recursive DFS along a long chain of facts goes as deep as the chain. The
  BFS above has no recursion.
- **Contradictory facts.** To detect them, use the weighted union-find: when a new fact `a / b = v`
  joins two variables already in the same group, compare `v` with `weight[a] / weight[b]`.
- **Currency exchange.** Rates are ratios like these. Asking whether some loop of trades makes
  money is asking for a cycle whose product exceeds 1; with weights `-log(rate)` it becomes a
  negative cycle, which Bellman-Ford detects.
- **Many queries on the same facts.** Group the variables first (with union-find, or one BFS per
  group storing every variable's ratio to the group's first variable), and each query becomes a
  lookup and a division.
