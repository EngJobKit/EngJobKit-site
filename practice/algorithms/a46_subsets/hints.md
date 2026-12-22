**Hint 1.** How many subsets does a list of `n` numbers have? Each number is either in or out, so
the count doubles with every number. The output is exponential, so an exponential algorithm is
expected; the aim is to produce each subset exactly once.

**Hint 2.** Build a subset one number at a time and use recursion to choose the next one. If every
step may pick any unused number, you reach both `[3, 8]` and `[8, 3]`. What rule about which
numbers may come next leaves only one of them?

**Hint 3.** Only choose numbers that come **later** in `nums` than the last one chosen. Pass a
`start` index to the recursive call: after choosing `nums[i]`, the next call starts at `i + 1`.
This is the subsets row of the table in
[backtracking](#/algo/learn/patterns/backtracking).

**Hint 4.** Keep one list, `path`. In each call, first record a **copy** of `path` (every partial
choice is a subset). Then for each `i` from `start`: append `nums[i]`, recurse with `i + 1`, and
pop it again.
