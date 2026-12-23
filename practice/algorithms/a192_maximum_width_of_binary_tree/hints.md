**Hint 1.** Counting the nodes on a level isn't enough: the empty positions between them count
too. Give every node a number, its position on its level as if the tree were complete, counting
from 0 at the left. If a node is at position `p`, where are its children?

**Hint 2.** At `2p` and `2p + 1`, the same rule that stores a heap in an array. A level's width is
then its last position minus its first, plus one. Walk the tree level by level (BFS) with
`(node, position)` pairs, and the first and last pair of each level give you the width.

**Hint 3.** Don't fill the gaps with placeholder `None` entries to count them. Two paths that part
at the root and run 30 levels down are only 61 nodes, but their bottom level is a billion
positions wide.

**Hint 4.** Positions double on every level, so 1,000 levels down they are about 2^1000: far too
big for a 64-bit integer. Only the differences within a level matter, so subtract the level's
first position from every position on it before computing the children's. Then no number gets
larger than twice the width.
