`temperatures[i]` is the temperature on day `i`. For each day, find how many days you would have
to wait after it for a **strictly warmer** day. If no later day is warmer, the answer for that day
is `0`.

Return a list with the answer for every day.

**Example 1**

```
Input:  temperatures = [61, 58, 63, 59, 59, 66, 60]
Output: [2, 1, 3, 2, 1, 0, 0]
```

Day 0 (61) waits 2 days, for the 63 on day 2. Day 3 (59) waits 2 days: day 4 is also 59, which
isn't warmer, so its wait ends on day 5. Nothing after day 5 (66) is warmer, and day 6 is the last
day, so both get 0.

```array
label: temperatures
values: 61 58 63 59 59 66 60
pointers: day=2 warmer=5
highlight: 2 5
caption: day 2 (63) waits 3 days: 59 and 59 aren't warmer, 66 on day 5 is
```

**Example 2**

```
Input:  temperatures = [55, 50, 45, 60]
Output: [3, 2, 1, 0]
```

A cold spell: the one warm day at the end answers every day before it.

**Example 3**

```
Input:  temperatures = [80, 80, 79]
Output: [0, 0, 0]
```

An equal temperature isn't warmer.

**Constraints**

- `1 <= len(temperatures) <= 10^5`
- `30 <= temperatures[i] <= 100`
