**Hint 1.** First get rid of the zigzag. Read the board into a flat list `jump` where `jump[s]` is
where square `s` sends you (or -1). The bottom row of `board` is squares 1 to n; reverse every
second row.

**Hint 2.** Every move costs the same, one, so this is a shortest-path question on a graph whose
nodes are squares: from square `s` there is an edge to each of `s + 1` ... `s + 6` (or to where
that square's ladder or snake leads). Which search finds the fewest edges?

**Hint 3.** [Breadth-first search](#/algo/learn/patterns/bfs-by-levels-and-shortest-paths) from
square 1, storing the number of moves to each square the first time it is reached. A memoized DFS
or a greedy "always climb the biggest ladder" both go wrong here: snakes create cycles, and
sometimes going down a snake is the fastest way.

**Hint 4.** The square you rest on after a move is the end of the ladder or snake, not its start.
Mark *that* square as visited. And follow only one jump per move: look up `jump[s + roll]` once,
and don't look up the result again.
