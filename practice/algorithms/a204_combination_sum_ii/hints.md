**Hint 1.** Without the repeated values, this is the subsets search with a target: build a
combination from left to right, pass down the amount still to fill, and recurse with `i + 1` so
that each element is used once. Try it by hand on `candidates = [1, 1, 5]`, `target = 6`. What
goes wrong?

**Hint 2.** `[1, 5]` is found twice, once with each 1. Passing the answers through a set fixes
the output but not the work: with a hundred 1s and a target of 30, the search builds the single
answer `[1] * 30` once for every way to choose 30 of the 100 positions.

**Hint 3.** Sort `candidates`, so that equal values sit next to each other. The repeats come from
putting *different copies of the same value in the same place* of the combination. At one place,
how many copies of a value are worth trying?

**Hint 4.** In the loop of one call, skip `candidates[i]` when `i > start` and
`candidates[i] == candidates[i - 1]`: that value has already been tried in this place. The copy
at `start` itself is never skipped, so a second 1 can still follow a first one (the note on
duplicates under [pruning](#/algo/learn/patterns/pruning) says the same). And stop the loop at
the first candidate bigger than what's left to fill.
