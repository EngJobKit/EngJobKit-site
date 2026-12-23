**Hint 1.** Starting everyone at 1 and fixing broken rules until none are left gives the right
answer, but a long falling run of ratings takes one sweep per child: O(n²). Try splitting the
rule in two, one about the left neighbor and one about the right.

**Hint 2.** Look only at left neighbors first. In one left-to-right pass, give child `i` one
more than child `i - 1` if its rating is higher, and 1 otherwise. That's the fewest candies that
satisfy the left-neighbor rule on its own.

**Hint 3.** Do the same from right to left for the right-neighbor rule. Every child needs at
least both of its numbers, whatever else happens.

**Hint 4.** Give each child the larger of its two numbers and add them up. It satisfies both
rules (on a rising slope, the child to the left has a right-pass number of 1), and nobody gets
more than they must.
