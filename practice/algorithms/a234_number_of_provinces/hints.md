**Hint 1.** Read the matrix as a graph: each city is a node, and a `1` at `(i, j)` is an edge
between `i` and `j`. A province is then a connected component. Which cities does a search from
city 0 reach?

**Hint 2.** A depth-first or breadth-first search from a city visits exactly the cities of its
province. If you mark them as you go, what can you say about a city the search didn't mark?

**Hint 3.** Loop over the cities. Each time you meet a city that no earlier search has marked, it
belongs to a province you haven't seen yet: count it, and search from it to mark its whole
province. The neighbours of city `i` are the `1`s in row `i`.

**Hint 4.** Another way is [union-find](#/algo/learn/data-structures/union-find): start with `n`
groups and, for every `1` above the diagonal, merge the two cities' groups. Each merge that joins
two different groups lowers the count by one.
