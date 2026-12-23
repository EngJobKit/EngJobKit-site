## Understand the problem

The h-index balances quantity against impact: `h` papers, each cited at least `h` times. Checking
a candidate `h` means counting the papers with at least `h` citations and comparing with `h`.

| `citations` | Answer | Why |
|---|---|---|
| `[4, 0, 6, 1, 5]` | 3 | three papers have 3 or more; only three have 4 or more |
| `[25, 8]` | 2 | capped by the number of papers |
| `[0, 0]` | 0 | `h = 0` always holds |
| `[2, 2, 2]` | 2 | three papers have 2 or more, none has 3 |
| `[5, 5, 5, 5, 1, 1]` | 4 | four papers have 4 or more |

Two facts to state early:

- **`0 <= h <= n`.** `h = 0` always works, and `h` can't exceed the number of papers.
- **It's monotonic.** If `h` works, every smaller `h` works too (the same papers still qualify,
  and fewer are needed). So "the largest `h` that works" is well defined, and once a candidate
  fails going upwards, all larger ones fail too.

## Brute force

Try every `h` from `n` down to 0, count the qualifying papers with a full scan, and return the
first `h` that works:

```python
for h in range(len(citations), -1, -1):
    if len([c for c in citations if c >= h]) >= h:
        return h
```

Up to n + 1 candidates, each costing an O(n) scan: **O(n²)**. When the answer is small, the loop
goes through nearly every candidate: for 20,000 lightly cited papers, that's hundreds of millions
of comparisons.

## The key insight: look at the papers in order

**Sort the counts in decreasing order.** Now the papers with at least `h` citations are a prefix
of the sorted list, so `h` works exactly when the `h`-th paper (index `h - 1`) has at least `h`
citations. Walk down the list while `sorted[i] >= i + 1`:

```array
label: sorted
values: 6 5 4 1 0
pointers: i=0
highlight: 0
caption: 6 >= 1: the top paper alone gives h = 1
---
label: sorted
values: 6 5 4 1 0
pointers: i=2
highlight: 0..2
caption: 5 >= 2 and 4 >= 3: h = 3
---
label: sorted
values: 6 5 4 1 0
pointers: i=3
highlight: 0..2
dim: 3 4
caption: 1 < 4: the 4th paper fails, so the answer is 3
```

That's **O(n log n)**, and a good answer. To get to O(n), remove the sort.

### Counting instead of sorting

The answer is at most `n`, so any count above `n` can be treated as exactly `n` without changing
the answer. After that cap, every count is an integer from 0 to `n`, and integers in a small range
can be **counted** rather than sorted ([counting sort](#/algo/learn/data-structures/sorting-algorithms)).
Make `n + 1` buckets, where `buckets[c]` is the number of papers with exactly `c` citations.

Then walk `h` downwards from `n`. The number of papers with at least `h` citations is
`buckets[h] + buckets[h + 1] + ... + buckets[n]`, a running sum from the top (a suffix sum, the
mirror image of a [prefix sum](#/algo/learn/patterns/prefix-sums-and-products)). The first `h`
where that sum reaches `h` is the largest one that works.

For `[4, 0, 6, 1, 5]`, `n = 5`, and the 6 is capped to 5:

```grid
collabels: 0 1 2 3 4 5
rowlabels: buckets "at least h"
1 1 0 0 1 2
5 4 3 3 3 2
highlight: 1,3
caption: walking down from h = 5: 2 < 5, 3 < 4, then 3 >= 3: the answer is 3
```

Reading the second row from the right: at `h = 5`, 2 papers qualify (the 5 and the capped 6), too
few; at `h = 4`, 3 papers, too few; at `h = 3`, still 3 papers, and 3 >= 3.

## The solution

```solution
```

**Why it's correct.** After the cap, `buckets[c]` counts the papers with `min(citations, n) = c`.
For every `h <= n`, a paper has at least `h` citations exactly when its capped count is at least
`h`, so `papers` at step `h` is exactly the number of papers with at least `h` citations. The loop
checks every `h` from the largest possible downwards and stops at the first that works, which is
the largest. It always stops by `h = 0`.

## Complexity

- **Time: O(n).** One pass to fill the buckets and at most one pass over them.
- **Space: O(n)** for the `n + 1` buckets.

The sorting version is O(n log n) time and O(1) extra space if you sort in place, so neither
strictly beats the other: counting trades memory for time. Both pass these tests, which reject
the O(n²) scan.

## Pitfalls and variations

- **Letting `h` exceed `n`.** `[25, 8]` has two papers, so the answer is 2, not 8 or 25. In the
  counting version, an uncapped count of 25 is an index out of range.
- **`>` instead of `>=`.** A paper cited exactly `h` times counts toward `h`: `[3, 3, 3]` has
  h-index 3.
- **Off by one in the sorted version:** with 0-based indices, the paper at index `i` is the
  `(i + 1)`-th largest, so the test is `sorted[i] >= i + 1`.
- **Sorted input (H-Index II):** with the counts sorted in increasing order, `h` works when
  `citations[n - h] >= h`, and that test is monotonic in `h`, so
  [binary search](#/algo/learn/patterns/binary-search) finds the answer in O(log n).
- **Papers arriving one at a time:** keep the counts of the papers behind the current h-index in
  a min-heap; its size is `h`. When a paper cited more than `h` times arrives, push it. If the
  heap's smallest count is now below the heap's size, pop it: `h` stays. Otherwise `h` has grown
  by one. Each arrival costs O(log h).
