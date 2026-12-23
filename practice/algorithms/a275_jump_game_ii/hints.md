**Hint 1.** Treat each index as a node with an edge to each of the next `nums[i]` indices. The
fewest jumps is then a shortest path, and BFS finds it. But BFS looks at every edge, and with long
jumps there are O(n²) of them. What shape do BFS's levels have here?

**Hint 2.** As in [Jump Game](#/algo/problem/a39_jump_game), if you can reach index `j` in `k`
jumps, you can reach every index before `j` in `k` jumps too (a shorter jump on the same route
lands on it). So the indices reachable in at most `k` jumps are always a prefix `0..end`.

**Hint 3.** So BFS's levels are windows of neighboring indices. The next window ends at the
furthest `i + nums[i]` over the indices `i` in the current window. Count windows until one
contains the last index.

**Hint 4.** One pass: keep `end` (where the current window ends) and `farthest`. For each `i`
before the last index, update `farthest = max(farthest, i + nums[i])`, and when `i == end`, take a
jump: `jumps += 1`, `end = farthest`. Stopping before the last index keeps you from counting a
jump out of it.
