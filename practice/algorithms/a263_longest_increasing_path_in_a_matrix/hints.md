**Hint 1.** Start with a depth-first search from every cell that steps only to larger neighbours.
Do you need a visited set to avoid walking in circles? (Can a strictly increasing path ever come
back to a cell?)

**Hint 2.** The longest path starting at a cell doesn't depend on how you got to that cell: every
earlier cell is smaller, so it can't be in the way. So `longest(cell) = 1 + max(longest(nb))`
over the larger neighbours `nb`, or 1 if there are none.

**Hint 3.** The plain search recomputes the same cells exponentially often (on a slope, each cell
has two larger neighbours and the paths keep meeting). Memoize `longest` per cell: each cell is
then solved once, O(m × n) in all. The answer is the largest value over all cells.

**Hint 4.** A recursive search can go as deep as the longest path, up to 40,000 cells. To avoid
recursion, note that a cell needs only its *larger* neighbours: visit the cells in decreasing
order of value (sort them), and every neighbour it needs is already final. That's a topological
order of the uphill steps.
