**Hint 1.** "The fewest buses" is a shortest path where every bus you board costs one, however far
you ride it. That is a job for [breadth-first search](#/algo/learn/patterns/bfs-by-levels-and-shortest-paths).
But what are the nodes: stops, or buses?

**Hint 2.** Searching over stops, with an edge between every two stops on the same route, means
`L²` edges for a route of `L` stops, which is ten billion for a single route of 100,000 stops. The
answer only counts buses, so let the search's levels be buses: level 1 is every bus through
`source`, level 2 every bus you can change to from those, and so on.

**Hint 3.** To find the buses you can change to from bus `b`, you need, for every stop of `b`, the
buses that stop there. Build that map once: stop → list of buses. Mark buses as taken when you
queue them.

**Hint 4.** Each stop's bus list only needs to be read once: the first time any bus reaches that
stop, every bus through it gets queued. Delete the list after reading it, and the whole search
reads each stop of each route a constant number of times. Don't forget `source == target`: zero
buses.
