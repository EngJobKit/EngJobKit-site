**Hint 1.** A tree with `n` nodes has `n - 1` edges, and here there are `n`: the graph has exactly
one loop. What happens if you remove an edge on the loop? And one that isn't on it?

**Hint 2.** So the answer is the loop's last edge in the list. Build the network one cable at a
time, in order. What is special about the moment the loop's last cable goes in?

**Hint 3.** Just before that cable is added, its two ends are already connected by the rest of the
loop. For every other cable, the two ends are still in separate groups. So for each cable you need
to answer "are `a` and `b` already connected?", and if not, merge their groups.

**Hint 4.** That is what [union-find](#/algo/learn/data-structures/union-find) does. For each edge,
find the roots of `a` and `b`. If they differ, put one root under the other; if they are the same,
return this edge. The computers are numbered from 1, so make the parent list `n + 1` long.
