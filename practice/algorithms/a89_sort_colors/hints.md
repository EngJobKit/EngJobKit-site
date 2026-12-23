**Hint 1.** With only three possible values, you can count them: one pass to count the 0s, 1s
and 2s, a second pass to write them back in order. That is O(n) time and O(1) space. Can you do
it in one pass, moving values as you meet them?

**Hint 2.** Picture the finished list as three blocks. While scanning, keep the 0s you have seen
packed at the front and the 2s packed at the back. Two pointers mark where those blocks end, and
a third walks through the middle.

**Hint 3.** Keep `low` (the next place for a 0), `mid` (the value being examined) and `high`
(the next place for a 2). A 0 at `mid` swaps with `low`; a 1 stays; a 2 swaps with `high`.

**Hint 4.** After swapping with `high`, don't move `mid`: the value that came back from the end
hasn't been examined yet. After swapping with `low`, move both, because what came back is a 1
that is already in place. Loop while `mid <= high`.
