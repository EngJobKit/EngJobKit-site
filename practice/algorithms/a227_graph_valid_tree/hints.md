**Hint 1.** A tree needs two things: everything connected, and no loops. Is there a quick test
that rules out many graphs before you look at the edges' shape? Count the edges in Example 1.

**Hint 2.** A tree on `n` nodes always has exactly `n - 1` edges. Example 2 shows the count alone
isn't enough. But with exactly `n - 1` edges, either property implies the other: no loops means
connected, and connected means no loops. So check the count, then just one of the two.

**Hint 3.** To find a loop, add the edges one at a time. An edge whose two ends are already
connected by the earlier edges closes a loop. So for each edge you need "are `a` and `b` already
connected?", and then to merge their groups.

**Hint 4.** That is [union-find](#/algo/learn/data-structures/union-find): if `find(a) == find(b)`,
return `False`; otherwise union them. If the count is right and no edge closes a loop, it is a
tree. (Alternatively: with the count right, search from node 0 and check you reach all `n` nodes.)
