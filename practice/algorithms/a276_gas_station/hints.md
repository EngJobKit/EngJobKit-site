**Hint 1.** If the stations hold less gas in total than the whole loop burns, no start can work.
Write `gain[i] = gas[i] - cost[i]`: the tank, as you drive from a start, is a running sum of
gains, and it must never go negative.

**Hint 2.** Trying every start is O(n²). Suppose you start at `s` and first run dry on the way out
of station `j`. Is there any point in trying the stations between `s` and `j` next?

**Hint 3.** No. You reached each of them with a tank of 0 or more, so starting there with an empty
tank can only be worse, and that trip also runs dry by station `j`. The next start worth trying is
`j + 1`, and you never need to look back.

**Hint 4.** One pass: `tank += gain`, and whenever `tank < 0`, set `start = i + 1` and
`tank = 0`. Keep the total of all gains as well. If the total is negative, return -1; otherwise
`start` works. (It is where the running sum of gains is lowest, so from there every partial sum
is 0 or more.)
