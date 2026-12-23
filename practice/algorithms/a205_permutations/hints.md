**Hint 1.** How many permutations are there? The first place can hold any of the `n` numbers,
the second any of the `n - 1` left, and so on: `n!` in all. The output is that big, so the aim is
to build each permutation once, with little work on the side.

**Hint 2.** Build a permutation one place at a time with recursion. In
[Subsets](#/algo/problem/a46_subsets) a `start` index said which elements could come next. That
doesn't work here: after putting 8 first, the 5 and the -2 to its left must still be available.
What does each step need to know instead?

**Hint 3.** It needs to know which elements are already in the permutation. Keep a list of
booleans, `used`, beside the `path`. Each call loops over **all** the elements and tries the ones
not used yet; a path holding all `n` elements is a finished permutation.

**Hint 4.** Choose: set `used[i]`, append `nums[i]`. Explore: recurse. Un-choose: pop, and clear
`used[i]`, so that the element is free again for the next branch. Record a copy of the path when
its length is `n`. This is the permutations row of the table in
[backtracking](#/algo/learn/patterns/backtracking).
