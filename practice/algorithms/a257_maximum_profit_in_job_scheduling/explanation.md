## Understand the problem

Each job is an interval of time with a price on it. We want a set of intervals, no two
overlapping, with the largest total price. This is known as weighted interval scheduling. Only
the total is returned.

| Jobs (start to end, profit) | Answer | Best plan |
|---|---|---|
| Example 1 | 100 | 1–2, 3–6 and 6–9 |
| 1–9 $100, 1–3 $30, 3–5 $30, 5–7 $30 | 100 | the long job alone beats the chain of three |
| 1–3 $5, 2–4 $6, 3–5 $5 | 10 | the two $5 jobs, skipping the $6 job between them |
| 5–8 $42 | 42 | the only job |
| 1–4 $7, 4–6 $8 | 15 | jobs that touch can both be done |
| 1–4 $7, 3–6 $8 | 8 | an overlap of one unit is still an overlap |
| 2–6 $9, 2–6 $9 | 9 | the same job twice overlaps itself |

The input isn't sorted in any way, and the same start or end time can appear many times.

## Two greedy rules that fail

**Earliest end first.** Without profits, this rule maximizes the number of jobs (it's how
[Non-overlapping Intervals](#/algo/problem/a17_non_overlapping_intervals) works). With profits it
can be badly wrong:

```intervals
offered: [1,2] [1,10] [3,4]
greedy: [1,2] [3,4]
best: [1,10]
caption: the short jobs pay $1 each, the long one $100: greedy earns $2
```

**Highest profit first.** Example 3 breaks it: the $6 job overlaps both $5 jobs, so taking it
first earns 6 instead of 10.

Both fail because the choices interact: taking a job rules out everything it overlaps, and
whether that's worth it depends on what those jobs could have been combined with. That's the
signal for dynamic programming
([greedy or DP](#/algo/learn/dynamic-programming/greedy-or-dp)).

## Brute force: take or skip each job

Trying every subset of jobs and checking it for overlaps is O(2^n × n²). A recursion that
decides one job at a time is the better starting point, and the order of the jobs matters for it.

**Sort the jobs by end time.** Now consider the last job in that order. Either it isn't in the
plan, and the answer is the best plan for the jobs before it, or it is, and the rest of the plan
must come from the jobs that end by the time it starts. The useful fact: with the jobs sorted by
end, *the jobs that end by time `s` are always a prefix of the list*. If a job ends by `s`, every
job before it ends even earlier. Here is Example 1 sorted, with the line at time 6, when the last
job starts:

```intervals
E $10: [1,2]
A $30: [1,4]
B $50: [3,6]
C $20: [4,7]
D $40: [6,9]
caption: sorted by end. When D starts at 6, E, A and B have ended; C hasn't
```

So with `best(i)` = the most profit using only the first `i` jobs in end order:

```python
def best(i: int) -> int:  # jobs is sorted by end time: (end, start, profit)
    if i == 0:
        return 0  # no jobs, no profit
    _, start, gain = jobs[i - 1]  # the last of the first i jobs
    k = i - 1
    while k > 0 and jobs[k - 1][0] > start:  # back up past the jobs that end too late
        k -= 1
    return max(best(i - 1), gain + best(k))  # skip it, or take it after the first k jobs


answer = best(len(jobs))
```

Each call makes two more. When no two jobs overlap, `k` is `i - 1` and *both* calls ask for
`best(i - 1)`, so the work doubles with every job: 2^n calls.

## Step 1: one question per prefix

The memo question: to finish `best(i)`, what do I need to know? Only `i`, the length of the prefix
that's still available. So there are just `n + 1` different questions, and a table `best[0..n]`
filled from left to right answers them, since `best[i]` reads only smaller indexes
([one-dimensional DP](#/algo/learn/dynamic-programming/one-dimensional-dp)). For Example 1, with
the jobs sorted by end and named E, A, B, C, D:

```grid
collabels: ∅ E A B C D
rowlabels: start end profit best
_ 1 1 3 4 6
_ 2 4 6 7 9
_ 10 30 50 20 40
0 10 30 _ _ _
highlight: 3,1 3,2
caption: E and A start at 1, before any job ends: best = max(10, 0 + 30) = 30
---
collabels: ∅ E A B C D
rowlabels: start end profit best
_ 1 1 3 4 6
_ 2 4 6 7 9
_ 10 30 50 20 40
0 10 30 60 _ _
highlight: 1,1 3,1 3,3
caption: B starts at 3, and only E ends by then: max(30, 10 + 50) = 60
---
collabels: ∅ E A B C D
rowlabels: start end profit best
_ 1 1 3 4 6
_ 2 4 6 7 9
_ 10 30 50 20 40
0 10 30 60 60 _
highlight: 3,2 3,4
caption: C starts at 4, after E and A: max(60, 30 + 20) = 60, so skip C
---
collabels: ∅ E A B C D
rowlabels: start end profit best
_ 1 1 3 4 6
_ 2 4 6 7 9
_ 10 30 50 20 40
0 10 30 60 60 100
highlight: 1,3 3,3 3,5
caption: D starts at 6, exactly when B ends: max(60, 60 + 40) = 100
```

That's correct, but each cell still scans back to find `k`. When the jobs are long and overlap a
lot, the scan goes back through most of the earlier jobs every time: O(n²) in all. For 50,000
jobs that's over a billion steps.

## Step 2: binary search for the prefix

The scan is looking for the number of jobs whose end is `<= start`, in a list of end times that
is already **sorted**. That's exactly what [binary search](#/algo/learn/patterns/binary-search)
answers in O(log n). Keep the end times in their own list and ask for the insertion point to the
right of `start`: Python's `bisect_right(ends, start)`, C++'s `upper_bound`.

```array
label: ends
values: 2 4 6 7 9
pointers: k=3
highlight: 0..2
caption: D starts at 6: bisect_right gives k = 3, counting B, which ends at 6
---
label: ends
values: 2 4 6 7 9
pointers: k=2
highlight: 0..1
caption: bisect_left would give 2 and drop B: best = 30 + 40 = 70, wrong
```

The right-hand version matters: a job that ends at the same moment the next one starts is
compatible, so an end equal to `start` must be counted.

## The solution

```solution
```

Why it's correct: in any plan using only the first `i` jobs, job `i - 1` is either absent, and
the plan is a plan for the first `i - 1` jobs, or present, and every other job in it ends by its
start, so they all lie in the first `k` jobs. The table takes the better of the two best cases,
and every cell it reads is already final. Also, `best` never decreases from left to right (more
jobs can't hurt), which is why reading `best[k]` (the best for the whole prefix, not just plans
ending with job `k - 1`) is right.

> **Pitfall.** A top-down version of this recursion goes `n` calls deep. That's fine in Python
> with a raised recursion limit, but in the browser's Java and C++ recursion stops after a few
> thousand calls, and the large tests have about 8,000 jobs. Write it bottom-up, as here.

## Complexity

- **Time: O(n log n).** Sorting is O(n log n), and each of the `n` jobs does one O(log n)
  binary search and O(1) other work.
- **Space: O(n)** for the sorted jobs, the end times and the table.

## Pitfalls and variations

- **`bisect_left` instead of `bisect_right`** (`lower_bound` instead of `upper_bound`): touching
  jobs are then treated as overlapping, and Example 1 returns 70.
- **Sorting the three lists separately.** Sort the jobs as tuples (or sort indexes), so each start
  stays with its end and profit.
- **Forgetting "skip"**: `best[i] = gain + best[k]` alone gives the best plan *ending with* job
  `i - 1`, not the best for the prefix. Either take the `max` with `best[i - 1]`, as here, or keep
  a running maximum.
- **Sorting by start instead** works too, mirrored: `best(i)` is the most from the jobs at index
  `i` and later, `best(i) = max(best(i + 1), gain + best(j))`, where `j` is the first job that
  starts at or after this one's end (`bisect_left` on the sorted starts), filled from the right.
- **Return the chosen jobs**: walk back from `i = n`. If `best[i] == best[i - 1]`, job `i - 1`
  was skipped, so step to `i - 1`; otherwise it was taken, so record it and jump to its `k`.
- **At most `k` jobs** (a common follow-up): add the number of jobs used to the state,
  `best[i][j]`, for O(n × k) cells, each with the same binary search.
- **Unweighted** (the most jobs, or the fewest to remove): every job is worth 1, and the greedy
  "earliest end first" is optimal; see
  [removing the fewest intervals](#/algo/learn/patterns/removing-the-fewest).
