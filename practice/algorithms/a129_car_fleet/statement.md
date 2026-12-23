`n` cars drive along a one-lane road toward the same destination, `target` miles from the start of
the road. Car `i` starts `position[i]` miles along the road and drives at a constant `speed[i]`
miles per hour.

No car can pass another. When a car catches up with a slower car ahead of it, it slows down, and
from then on the two drive together at the slower speed. A group of cars driving together like
this is a **fleet**, and a car driving on its own is a fleet of one. A car that catches up exactly
at the destination still joins that fleet. Treat the cars as points: they have no length.

Return the number of fleets that arrive at the destination.

**Example 1**

```
Input:  target = 20, position = [14, 2, 10, 5], speed = [3, 6, 1, 2]
Output: 2
```

On an empty road the cars would need these times:

```grid
rowlabels: position speed hours
14 10 5 2
3 1 2 6
2 10 7.5 3
highlight: 2,1
caption: the car at mile 10 is the slowest, and nobody behind it can pass it
```

The car at mile 14 arrives alone after 2 hours. The car at mile 10 needs 10 hours. The cars at
miles 5 and 2 would be faster on their own, so they catch up with it and arrive in the same fleet.

**Example 2**

```
Input:  target = 12, position = [0, 6], speed = [4, 2]
Output: 1
```

Both cars need exactly 3 hours, so the car from mile 0 catches up at the destination itself. That
counts as one fleet.

**Example 3**

```
Input:  target = 10, position = [9, 6, 3, 0], speed = [1, 2, 3, 4]
Output: 4
```

Each car is faster than the one ahead, but starts too far behind to catch it before the
destination: they need 1, 2, 2.33 and 2.5 hours.

**Constraints**

- `n == len(position) == len(speed)`
- `1 <= n <= 10^5`
- `1 <= target <= 10^6`
- `0 <= position[i] < target`, and all the positions are different.
- `1 <= speed[i] <= 10^6`
