## Understand the problem

Only the difference between what a station gives and what the next leg burns matters, so write
`gain[i] = gas[i] - cost[i]`. Starting at station `s` with an empty tank, the tank on arrival at
each next station is a running sum of gains: `gain[s]`, then `gain[s] + gain[s + 1]`, and so on
round the circle. A start works when none of those sums is negative.

| `gas` | `cost` | gains | Answer | Why |
|---|---|---|---|---|
| `[1, 5, 2, 3]` | `[3, 1, 4, 2]` | -2, 4, -2, 1 | 1 | sums 4, 2, 3, 1 |
| `[3, 1, 2]` | `[2, 3, 2]` | 1, -2, 0 | -1 | the gains add up to -1 |
| `[0, 2, 1, 6]` | `[2, 3, 2, 1]` | -2, -1, -1, 5 | 3 | sums 5, 3, 2, 1 |
| `[4]` | `[4]` | 0 | 0 | arriving with exactly 0 is fine |

Two facts fall out straight away:

- **The total decides whether any start exists.** The full loop collects every gain once, so if
  the gains add up to less than 0, every trip runs dry somewhere and the answer is -1.
- **A start must have a gain of 0 or more**, or the first leg already fails.

The problem promises at most one start works, so there is a single right answer.

## Brute force: drive from every start

```python
def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
    n = len(gas)
    for s in range(n):
        tank = 0
        for k in range(n):
            i = (s + k) % n
            tank += gas[i] - cost[i]
            if tank < 0:
                break  # this start fails
        else:
            return s  # the loop finished without running dry
    return -1
```

Each start can drive almost the whole circle before failing, so the worst case is **O(n²)**.
Give every station a gain of +1 except three near the end that burn it all, and each wrong start
gets most of the way round: 10,000 stations mean 50 million legs.

## The key insight: a failed trip rules out every station it passed

Say a trip from `s` runs dry on the way out of station `j`. Now consider starting at any station
`k` between them, `s < k <= j`. The trip from `s` arrived at `k` with a tank of 0 or more (it
didn't run dry until `j`). A trip that starts at `k` arrives there with an empty tank, which is
no better, and from then on it sees exactly the same gains. So it runs dry by station `j` too.

```array
label: gain
values: -1 2 -3 1 -2 4
pointers: s=1 j=2
highlight: 1 2
caption: from station 1 the tank goes 2, then -1: stuck after station 2
---
label: gain
values: -1 2 -3 1 -2 4
pointers: next=3
dim: 0..2
caption: station 2 would start empty and fail the same way, so try station 3 next
```

So after a failure, the next start worth trying is `j + 1`, and stations are never revisited.
One left-to-right pass tries every candidate that matters: keep a `tank` from the current
candidate, and when it goes negative at station `i`, move the candidate to `i + 1` and empty
the tank.

| Station | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| gain | -1 | 2 | -3 | 1 | -2 | 4 |
| tank | **-1** | 2 | **-1** | 1 | **-1** | 4 |
| candidate after this station | 1 | 1 | 3 | 3 | 5 | 5 |

The tank goes negative three times (in bold), and the candidate ends at station 5. The gains add
up to 1, so station 5 is the answer.

### Why the last candidate works: the lowest point of the running sum

The pass only tested the last candidate from station 5 to the end of the array. Why is the part
after the wrap, stations 0 to 4, safe too? Look at the running sum of gains from station 0,
`P[k] = gain[0] + ... + gain[k - 1]`:

```mermaid
xychart-beta
  title "Running sum of gains P[k] for gains -1, 2, -3, 1, -2, 4"
  x-axis "k (stations passed)" ["0", "1", "2", "3", "4", "5", "6"]
  y-axis "P[k]" -4 --> 2
  line [0, -1, 1, -2, -1, -3, 1]
```

A trip from station `s` has `P[k] - P[s]` in the tank after passing station `k - 1`, for each
`k` after `s`. After wrapping round, it has collected the whole total as well:
`total + P[k] - P[s]`. Starting at the station where `P` is **lowest** makes every `P[k] - P[s]`
at least 0, and a total of 0 or more keeps the wrapped sums at least 0 too. Here the lowest
point is `P[5] = -3`, so station 5 is the start: picture the line lifted until its lowest point
sits on 0.

The greedy pass finds exactly that point. Its tank is `P[i + 1] - P[start]`, which goes negative
precisely when `P` drops below its lowest value so far, and that is when the candidate moves. So
the final candidate is the station just after the lowest point of `P`.

Put as an invariant: no station before `start` can work, and `tank` is the gas left driving from
`start` to the current station. Each step keeps both true, and at the end the prefix-sum argument
shows that `start` works whenever the total is 0 or more. That pair, a running total for
feasibility and a reset when the tank goes negative, is the
[running state](#/algo/learn/patterns/running-state-in-one-pass) pattern on top of
[prefix sums](#/algo/learn/patterns/prefix-sums-and-products).

## The solution

```solution
```

**Why it works.** A negative tank at station `i` rules out every station from `start` to `i`,
so the stations skipped are never answers. If the total is negative, nothing works. Otherwise the
last candidate starts at the lowest point of the running sum, and every partial trip from there
is 0 or more.

**What to watch for.**

- **Reset the tank to 0**, not to the current gain: the new candidate is `i + 1`, and station `i`
  itself has been ruled out.
- **`start` can become `n`** when the last station empties the tank. That only happens when the
  total is negative (every stretch the pass gave up on lost gas, and so did the last one), so the
  final check returns -1 before the out-of-range index escapes.
- **Use `tank < 0`, not `tank <= 0`.** Arriving with exactly 0 is allowed. With `<=`, the gains
  2, 1, -3 (`gas = [2, 1, 0]`, `cost = [0, 0, 3]`) empty the tank exactly at the last station,
  the candidate moves past the end to 3, and the answer, station 0, is lost.

## Complexity

- **Time: O(n).** One pass, constant work per station.
- **Space: O(1).** Three integers.

## Pitfalls and variations

- **Forgetting the total.** Without it, the pass returns a candidate even when no start works
  (Example 2 would return 2).
- **Starting at the station with the most gas,** or the biggest gain, is a tempting rule that
  fails: in `gas = [1, 9, 1, 6]`, `cost = [2, 3, 8, 2]`, station 1 has the most gas, but its trip
  dies at the 8-unit leg; station 3 is the answer.
- **What if several starts could work?** Without the promise, the pass still returns a valid
  start (the first lowest point of `P`). To list every valid start, check each `s` against the
  lowest `P` after it and before it, with prefix and suffix minimums: still O(n).
- **How much gas would you need to bring?** Starting at station 0, you need `-min(P)` extra units
  (or 0 if `P` never goes negative): the same running sum answers it.
- **Circular arrays in general:** walking the array once and reasoning about the wrap with the
  total is a common trick, as in Maximum Sum Circular Subarray (total minus the worst run; see
  [Maximum Subarray](#/algo/problem/a274_maximum_subarray)).
- **Minimum Number of Refueling Stops** (a straight road, a fuel tank you start with, and
  stations you may skip) is a different greedy: keep a max-heap of the stations passed and refuel
  from the biggest one only when you would otherwise run dry.

See the [greedy pattern](#/algo/learn/patterns/greedy) for how to argue that a skip like this
never throws away the answer.
