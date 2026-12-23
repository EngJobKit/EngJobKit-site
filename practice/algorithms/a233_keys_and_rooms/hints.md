**Hint 1.** Opening a room only ever gives you more keys, never fewer, and keys never run out. So
the order in which you open rooms doesn't matter: the question is just *which* rooms you can open
at all.

**Hint 2.** Draw an arrow from room `i` to room `j` when room `i` holds key `j`. The rooms you can
open are exactly the rooms reachable from room 0 along the arrows.

**Hint 3.** Search from room 0, with DFS or BFS: keep a stack (or queue) of rooms you can open but
haven't entered yet, and a `seen` list so that no room is entered twice. Each key either opens a
new room (push it) or is a duplicate (ignore it).

**Hint 4.** At the end, compare the number of rooms you entered with `len(rooms)`. Avoid repeating
whole passes over all the rooms "until nothing changes": a chain of keys pointing backwards forces
one pass per room.
