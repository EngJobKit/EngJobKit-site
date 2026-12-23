**Hint 1.** This is [Combinations](#/algo/problem/a209_combinations) of `k` numbers from 1 to 9,
keeping only the ones with the right sum. Build each set in increasing order so that it is built
once, and carry the amount still to reach.

**Hint 2.** A call gets `start`, the smallest digit it may still use, and `remaining`. It tries
each digit `x` from `start` to 9, recursing with `x + 1` and `remaining - x`. When the path holds
`k` digits, record it if `remaining` is 0, and return either way.

**Hint 3.** The digits are tried in increasing order, so as soon as one is bigger than
`remaining`, every later one is too: `break`, as in
[Combination Sum](#/algo/problem/a47_combination_sum).

**Hint 4.** There are only 2⁹ = 512 sets of digits, so checking every bitmask is a valid answer
too. The search is the one that keeps working if the digits went up to 100. To prune harder,
compare `remaining` with the smallest and largest sums the remaining choices could still make.
