**Hint 1.** Without repeated values this is [Subsets](#/algo/problem/a46_subsets): record the
path at every call, and extend it only with elements to the right of the last one chosen. Run
that search by hand on `[5, 1, 5]`. Which subsets come out twice?

**Hint 2.** `[5]` comes out once for each 5, and so does `[1, 5]`. Passing the results through a
set of sorted tuples fixes the output but not the work: 24 copies of one value have 25 subsets,
and the search still builds all 2²⁴, about 16.8 million, selections. The tests include inputs
like that.

**Hint 3.** Sort `nums`, so that copies of a value sit side by side. The repeats come from
putting *different copies of the same value in the same place* of the subset. In one place, how
many copies of a value are worth trying?

**Hint 4.** In the loop of one call, skip `nums[i]` when `i > start` and
`nums[i] == nums[i - 1]`: that value has already been tried in this place. The copy at `start`
is never skipped, so `[5, 5]` can still be built. Everything else is the Subsets search.
