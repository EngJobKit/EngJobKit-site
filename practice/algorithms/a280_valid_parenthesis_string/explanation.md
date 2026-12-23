## Understand the problem

Without wildcards, this is the one-bracket version of
[Valid Parentheses](#/algo/problem/a27_valid_parentheses): count the unmatched `(` from left to
right. The string is balanced when that count never drops below 0 (a `)` with nothing to close)
and ends at 0 (no `(` left open). Wildcards make the count uncertain: each `*` can add 1, add
nothing or subtract 1.

| `s` | Answer | Why |
|---|---|---|
| `"(*()"` | True | `*` as `)`: `"()()"` |
| `"*())"` | True | `*` as `(`: `"(())"` |
| `"())*"` | False | the second `)` comes before any wildcard |
| `"*("` | False | a wildcard can only close a `(` that came **before** it |
| `"*"` | True | the wildcard becomes nothing, and an empty string is balanced |
| `"("` | False | nothing closes it |

Order matters: counting `(`, `)` and `*` overall isn't enough, as `"*("` shows.

## Brute force: try every choice for every wildcard

Each `*` has three choices, so `k` wildcards give 3^k strings to check: exponential. Many choices
lead to the same situation, though, because all that matters after a prefix is the open count. So
memoize on (position, open count), a
[top-down DP](#/algo/learn/dynamic-programming/top-down-helper-plus-memo):

```python
from functools import cache


def checkValidString(self, s: str) -> bool:
    @cache
    def can_finish(i: int, opened: int) -> bool:
        if opened < 0:
            return False  # a ')' closed nothing
        if i == len(s):
            return opened == 0
        if s[i] == "(":
            return can_finish(i + 1, opened + 1)
        if s[i] == ")":
            return can_finish(i + 1, opened - 1)
        return any(can_finish(i + 1, opened + d) for d in (1, 0, -1))

    return can_finish(0, 0)
```

There are up to n positions times n counts: **O(n²)** time and space. For 10,000 characters
that's tens of millions of states.

## The key insight: the possible counts always form a range

Run the DP the other way, position by position: after each character, keep the **set** of open
counts that some choice of the wildcards so far could give. Here it is for `"((*)*)"`, one column
per character, with an `x` for each possible count:

```grid
collabels: ( ( * ) * )
rowlabels: 3 2 1 0
_ _ x _ x _
_ x x x x x
x _ x x x x
_ _ _ x x x
highlight: 3,5
caption: each column's possible counts have no gaps; 0 is possible at the end
```

Every column is one unbroken run of counts, and that is always true:

- `(` adds 1 to every count, and `)` subtracts 1 and drops any count that would go below 0.
  Either way a range stays a range.
- `*` turns each count `c` into `c - 1`, `c` and `c + 1`. The union of a range shifted down,
  kept and shifted up is the range widened by one at each end.

So two numbers describe the set completely: its lowest value `lo` and its highest value `hi`.

- `(`: `lo += 1`, `hi += 1`. `)`: `lo -= 1`, `hi -= 1`. `*`: `lo -= 1`, `hi += 1`.
- If `hi < 0`, every choice has closed more than it opened: return False.
- Clamp `lo` at 0. A count below 0 means a `)` or a wildcard closed nothing; those choices are
  dead, so the real range starts at 0.
- At the end, the string can be balanced exactly when 0 is in the range: `lo == 0`.

```grid
collabels: ( ( * ) * )
rowlabels: hi lo
1 2 3 2 3 2
1 2 1 0 0 0
highlight: 1,4 1,5
caption: at indices 4 and 5, lo would drop to -1 and is clamped to 0: True
```

The two ends have a greedy reading. `hi` is what you get if every wildcard opens, the most
forgiving choice for the `)` still to come. `lo` is what you get if wildcards close whenever
something is open, the choice that gives the best chance of ending at 0. The string works when
the first never fails and the second ends at 0, and the range argument shows that checking those
two extremes is enough. This is the
[greedy or DP](#/algo/learn/dynamic-programming/greedy-or-dp) collapse again: the DP's state
set turns out to be described by two numbers.

### Why the clamp is safe

Clamping looks like cheating: it raises `lo` without any character doing so. But a choice that
drives the count to -1 used a `)` or a wildcard with nothing open. If it was a wildcard, change
that wildcard to "nothing" instead: the count stays at 0, and everything after it is unaffected.
If it was a real `)`, there was no way to close it with the choices on this path, and the clamp
just drops the dead path. Either way, the counts still reachable are exactly `max(lo, 0)..hi`.

## The solution

```solution
```

**What to watch for.**

- **Check `hi < 0` before clamping.** Once `hi` is negative, even the most generous choice
  has failed, and no later character can repair a `)` that closed nothing.
- **Clamp `lo`, don't fail on it.** `lo < 0` only means one choice failed. In `"(*)"`, `lo` goes
  1, 0, -1, yet the string is fine with the wildcard as nothing.
- **Compare `lo` with 0 at the end, not `hi`.** `hi` counts the `(` you could leave open; the
  question is whether you can leave none.

## Complexity

- **Time: O(n).** One pass, constant work per character.
- **Space: O(1).** Two integers, instead of the memo's O(n²) states.

## Pitfalls and variations

- **No clamp at all.** Then `"*("` gives `lo` = -1, then 0, and returns True: the wildcard was
  used to close the `(` that comes after it.
- **Counting the wildcards overall,** as in "`(` count ≤ `)` count + `*` count": it ignores
  order. `"*("` passes that test and is still invalid.
- **Two stacks.** Push the indices of `(` and `*` onto two stacks. A `)` pops a `(` if there is
  one, otherwise a `*`, otherwise fails. At the end, pair each leftover `(` with a `*` that comes
  after it, popping both from the top. O(n) time but O(n) space; it's a natural answer if you
  think in [stacks](#/algo/learn/patterns/stacks-and-monotonic-stacks).
- **Two passes.** Left to right, treat every `*` as `(` and fail if the count goes negative.
  Right to left, treat every `*` as `)` and do the same. Passing both is equivalent to the range
  check.
- **Several bracket types with wildcards** break the range trick, since a count no longer says
  which bracket is open: that needs an interval DP over substrings, O(n³).
- **The fewest insertions to balance a string** (Minimum Add to Make Parentheses Valid) uses the
  same counter: count the `)` that close nothing, plus whatever is open at the end.

The [greedy pattern](#/algo/learn/patterns/greedy) has more problems where a DP's whole state
collapses to a couple of running numbers.
