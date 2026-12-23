## Understand the problem

`isConnected` is an **adjacency matrix**: one row and one column per city, and a `1` where two
cities share a road. Read it as an undirected [graph](#/algo/learn/data-structures/graphs) and a
province is a **connected component**: a largest set of nodes that can all reach each other.

In Example 1 the `1`s off the diagonal are the roads 0-3, 1-3 and 2-4 (each written twice, at
`(i, j)` and `(j, i)`). Following them from city 0 reaches 3, and from 3 reaches 1, so
`{0, 1, 3}` is one province even though 0 and 1 have no road of their own. `{2, 4}` is the other.

```mermaid
flowchart LR
  c0((0)):::accent --- c3((3)):::accent
  c3 --- c1((1)):::accent
  c2((2)):::good --- c4((4)):::good
```

Cases to settle before coding:

- **One city**: one province.
- **No roads** (only the diagonal): `n` provinces.
- **All ones**: one province.
- **Indirect links count.** Counting the cities that have some road, or counting roads, gives the
  wrong answer: a chain of 200 cities has 199 roads and is one province.
- The diagonal is always `1` and says nothing, and the matrix holds every road twice. Neither
  breaks a search, as long as already-visited cities are skipped.

## Brute force

One honest first answer: for every city, run a fresh search and collect every city it reaches.
Two cities are in the same province exactly when their searches reach the same set, so count the
city only when it is the smallest number in its own set:

```python
def findCircleNum(self, isConnected: list[list[int]]) -> int:
    n = len(isConnected)
    count = 0
    for start in range(n):
        seen, stack = {start}, [start]
        while stack:
            city = stack.pop()
            for other in range(n):
                if isConnected[city][other] and other not in seen:
                    seen.add(other)
                    stack.append(other)
        if min(seen) == start:
            count += 1
    return count
```

Each search scans the rows of every city it reaches, up to `n · n` entries, and there are `n`
searches: **O(n³)**. Computing who-reaches-whom with Warshall's transitive closure is O(n³) too.
The waste is plain: a province of 150 cities is searched 150 times, and every search finds the
same 150 cities.

## The key insight: one search per province

A search from any city of a province marks the whole province. So mark visited cities **once,
for the whole run**, and never start a search from a marked city. Then each search finds a
province nobody has counted yet, and the number of searches started is the answer.

Walk the cities in order. On Example 1, with each city labelled by the province that claimed it:

```array
label: province
values: _ _ _ _ _
caption: nothing visited yet. City 0 is unmarked: province 1 starts there
---
label: province
values: 1 _ _ 1 _
highlight: 0 3
pointers: start=0
caption: row 0 has a 1 in column 3, so the search marks city 3
---
label: province
values: 1 1 _ 1 _
highlight: 1
pointers: start=0
caption: row 3 has 1s in columns 0, 1 and 3; only 1 is new. Province 1 is done
---
label: province
values: 1 1 2 1 2
highlight: 2 4
pointers: start=2
caption: city 1 is marked, so skip it. City 2 is not: province 2, which marks 4
---
label: province
values: 1 1 2 1 2
pointers: start=5
caption: cities 3 and 4 are marked. Two searches started: the answer is 2
```

The neighbours of a city are the `1`s in its row. Here is row 3, the one that brought city 1 in:

```grid
collabels: 0 1 2 3 4
rowlabels: 0 1 2 3 4
1 0 0 1 0
0 1 0 1 0
0 0 1 0 1
1 1 0 1 0
0 0 1 0 1
highlight: 3,0 3,1
dim: 0,0 0,1 0,2 0,3 0,4 1,0 1,1 1,2 1,3 1,4 2,0 2,1 2,2 2,3 2,4 4,0 4,1 4,2 4,3 4,4
caption: row 3: roads to 0 and 1 (the 1 at column 3 is the diagonal)
```

## The solution

```solution
```

**Why it is correct.** A search started at `start` marks exactly the cities reachable from
`start`, which is `start`'s province. A city is skipped only if an earlier search marked it, and
then it belongs to a province already counted. A city that is still unmarked when the loop
reaches it can't be in any counted province (that search would have marked it), so counting it
as a new province is right, and every province is counted when the loop reaches its
lowest-numbered city.

What to watch for:

- **Mark a city when you push it**, not when you pop it. Otherwise a city with roads to several
  cities on the stack is pushed once by each of them.
- **The search uses an explicit stack**, so a chain of cities can't run into a recursion limit. A
  recursive DFS is just as good here, since 200 cities means at most 200 nested calls.
- **Scan the whole row.** With a matrix there is no list of neighbours: finding them costs `n`
  checks per city however few roads it has.

## Another way: union-find

[Union-find](#/algo/learn/data-structures/union-find) keeps groups of cities and merges two
groups in near-constant time. Start with `n` groups, one per city, and visit each road once (the
entries above the diagonal). A merge that joins two different groups leaves one group fewer; a
road inside a group changes nothing:

```python
def findCircleNum(self, isConnected: list[list[int]]) -> int:
    n = len(isConnected)
    parent = list(range(n))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]  # path halving
            x = parent[x]
        return x

    groups = n
    for i in range(n):
        for j in range(i + 1, n):  # each road once: the upper triangle
            if isConnected[i][j]:
                ri, rj = find(i), find(j)
                if ri != rj:
                    parent[ri] = rj
                    groups -= 1
    return groups
```

It reads the same `n²` entries, so it costs the same. It is the better choice when the roads
arrive one at a time and the count is wanted after each one, since a search would have to start
over every time.

## Complexity

- **Time: O(n²).** Every city is pushed once, and its row of `n` entries is scanned once, when it
  is popped. The union-find version is O(n² · α(n)), effectively the same.
- **Space: O(n)** for the marks and the stack (the stack never holds a city twice).

No algorithm can do better than O(n²) on this input: any single unread entry could be the one road
that joins two provinces, so every entry must be looked at. The
[input size](#/algo/learn/complexity/input-size-tells-you-the-target) also explains why the tests
have no time limit: at 200 cities even the O(n³) brute force takes only a fraction of a second.
An interviewer still expects the O(n²) search, and the argument for why it can't be beaten.

## Pitfalls and variations

- **Counting roads or connected cities** instead of components. Example 1 has three roads and
  four cities with a road, but two provinces.
- **Unmarked revisits.** Without the marks, a search goes back and forth along a road forever
  (`0 → 3 → 0 → 3 ...`), since the matrix lists every road in both directions.
- **Starting only from city 0** finds one province. The outer loop over all cities is what finds
  the rest.
- **Roads given as a list of pairs** (*Number of Connected Components in an Undirected Graph*):
  build adjacency lists first. The search is then O(V + E), which is much less than O(V²) when
  there are few roads.
- **The size of the largest province**: count the cities each search marks, or keep a size per
  root in union-find.
- **Islands in a grid** (*Number of Islands*) are the same idea: count the searches, where a
  cell's neighbours are the four cells around it instead of a matrix row.
- **Which extra road would create a loop?** That is union-find's other classic use:
  [Redundant Connection](#/algo/problem/a51_redundant_connection). Groups linked through shared
  values, such as e-mail addresses, are in [Accounts Merge](#/algo/problem/a52_accounts_merge).
