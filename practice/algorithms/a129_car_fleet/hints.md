**Hint 1.** Simulating the cars and their meetings is messy. Look at the car closest to the
destination first: can anything slow it down? Then the car behind it: what decides whether it
catches up?

**Hint 2.** For each car, work out how long it would take on an empty road:
`(target - position) / speed`. A car can never arrive **earlier** than any car ahead of it, since
it can't pass. So when does it actually arrive?

**Hint 3.** Sort the cars by position, closest to the destination first, and keep the arrival time
of the fleet just ahead. A car whose own time is no larger than that catches up (at the destination
at the latest) and arrives with that fleet. A car whose time is larger can never catch it: it
starts a new fleet, and its time becomes the one the cars behind it must beat.

**Hint 4.** Count the cars that start a new fleet. Equal times mean the same fleet, so start a new
one only on a strictly larger time. One variable holds the time of the fleet ahead; the classic
version keeps a [stack](#/algo/learn/patterns/stacks-and-monotonic-stacks) of fleet times, but only
its top is ever compared.
