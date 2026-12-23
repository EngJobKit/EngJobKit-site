**Hint 1.** Ignore the directions for a moment and hang the tree from town 0. Every road then
joins a town to its parent, one step closer to 0. Which way must each road point at the end?

**Hint 2.** Every road must point from the child towards the parent. A road that already does is
fine; a road that points from parent to child blocks the child's whole subtree, since it is the
only way out. So the answer is the number of roads that point away from town 0, and you never need
to touch any other road.

**Hint 3.** To tell which roads point away, search outwards from town 0 along roads in **both**
directions. A road you cross in its own direction (from a town you already reached to a new one)
points away from 0 and must be reversed. A road you cross against its direction is fine.

**Hint 4.** Store each road twice in the adjacency lists, with a cost: road `[a, b]` adds `(b, 1)`
to `a`'s list and `(a, 0)` to `b`'s. A BFS from 0 that adds up the costs of the roads it uses to
reach new towns gives the answer in O(n).
