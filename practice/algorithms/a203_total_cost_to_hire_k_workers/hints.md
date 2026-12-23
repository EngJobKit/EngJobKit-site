**Hint 1.** Simulating with a list works but is slow: each round scans up to `2 * candidates`
workers and removing one from the middle of a list shifts everything after it.

**Hint 2.** The workers you look at form two groups: a front group and a back group. Each round you
need the cheapest of each group, then you remove one worker and a new one joins that group from
the middle of the line.

**Hint 3.** Keep each group in its own min-heap, and two pointers to the next unseen worker from
the front and from the back. A worker joins a group only while the pointers haven't crossed, so no
worker is ever in both heaps.

**Hint 4.** Compare the two roots and hire the cheaper one; on a tie, hire from the front heap,
because every front worker has a smaller index than every back worker. Refill that heap from its
pointer. Use 64-bit integers for the total in Java and C++.
