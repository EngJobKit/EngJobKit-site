**Hint 1.** Greedy rules don't survive the profits. "Earliest end first" ignores what a job pays,
and "highest profit first" fails on Example 3. Each job is a choice: take it or skip it, and
taking it rules out the jobs it overlaps.

**Hint 2.** Sort the jobs by end time. Then look at the last job in that order: either it's not in
the plan, and the answer is the best for the other jobs, or it is, and the rest of the plan is the
best among the jobs that end by the time it starts. With `best[i]` for the first `i` jobs,
`best[i] = max(best[i - 1], profit + best[k])`.

**Hint 3.** Because the jobs are sorted by end, "the jobs that end by time `s`" is always a prefix
of the list: the first `k` jobs. Finding `k` by scanning back costs O(n) per job and O(n²) in
all, too slow for 50,000 jobs.

**Hint 4.** The end times are sorted, so binary search for `k`: the number of ends `<= s`
(`bisect_right` in Python, `upper_bound` in C++). Use `<=`, because a job may start exactly when
the previous one ends. Sorting plus one search per job is O(n log n).
