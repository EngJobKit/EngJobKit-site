**Hint 1.** A plot can take a flower when it is empty and both its neighbors are empty, where
"outside the bed" counts as empty. Work through `[1, 0, 0, 0, 0, 1]` by hand: why does only one
flower fit?

**Hint 2.** Trying every set of plots is exponential. Instead, walk from left to right and plant
in the first plot that can take a flower. Can planting as early as possible ever cost you a flower
later?

**Hint 3.** It can't: a flower in the leftmost possible plot blocks at most the plot to its right,
and any other choice for the first flower blocks at least as much. So the greedy left-to-right
walk plants the most flowers possible, in one pass.

**Hint 4.** As you walk, remember whether the plot to your left holds a flower, counting the ones
you just planted. Plant when the left plot, this plot and the right plot (or the edge) are all
empty, and return `True` as soon as you have planted `n`.
