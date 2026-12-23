Workers stand in a line, and `costs[i]` is the cost of hiring worker `i`. You will hire exactly
`k` workers, one per round, using these rules:

- In each round, look only at the first `candidates` workers and the last `candidates` workers
  still in the line. If fewer than `2 * candidates` workers are left, look at all of them.
- Hire the cheapest worker you are looking at. If several cost the same, hire the one with the
  smallest index (the one nearest the front of the original line).
- The hired worker leaves the line, and the next round starts.

Return the total cost of the `k` workers hired.

**Example 1**

```
Input:  costs = [7, 3, 9, 8, 2, 6, 5], k = 3, candidates = 2
Output: 10
```

Round 1 looks at 7, 3 (front) and 6, 5 (back) and hires the 3. Round 2 looks at 7, 9 and 6, 5 and
hires the 5. Round 3 looks at 7, 9 and 2, 6 and hires the 2. Total: 3 + 5 + 2 = 10.

```array
label: round 1
values: 7 3 9 8 2 6 5
highlight: 0 1 5 6
pointers: hire=1
---
label: round 2
values: 7 _ 9 8 2 6 5
highlight: 0 2 5 6
pointers: hire=6
---
label: round 3
values: 7 _ 9 8 2 6 _
highlight: 0 2 4 5
pointers: hire=4
caption: each round looks at the 2 workers at each end of what's left
```

**Example 2**

```
Input:  costs = [5, 2, 8, 2, 5], k = 3, candidates = 1
Output: 12
```

Round 1 sees the 5 at each end; they tie, so the front one (index 0) is hired. Round 2 sees 2 and 5
and hires the 2. Round 3 sees 8 and 5 and hires the 5. The other 2, at index 3, is never at either
end. Total: 5 + 2 + 5 = 12.

**Example 3**

```
Input:  costs = [3, 1, 2], k = 2, candidates = 4
Output: 3
```

Fewer than `2 * 4` workers, so every round looks at everyone: hire the 1, then the 2.

**Constraints**

- `1 <= len(costs) <= 10^5`
- `1 <= costs[i] <= 10^9`
- `1 <= k, candidates <= len(costs)`
- The total can exceed 32 bits: Java and C++ return a 64-bit `long`.
