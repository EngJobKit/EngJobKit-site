`n` gas stations stand around a circular road, numbered 0 to `n - 1` in driving order. Station `i`
lets you fill up with `gas[i]` units of gas, and driving on from station `i` to the next station
(from station `n - 1` back to station 0) burns `cost[i]` units. Your car's tank has no limit.

You start at one of the stations with an empty tank and fill up there. Return the index of the
station to start from so that you can drive once all the way round, back to where you began,
without the tank running out between two stations. Return -1 if no start works. When a start
works, it is the only one that does.

Arriving at a station with exactly 0 units left is fine: you fill up there before driving on.

**Example 1**

```
Input:  gas = [1, 5, 2, 3], cost = [3, 1, 4, 2]
Output: 1
```

Start at station 1 with 5 units and burn 1 on the way to station 2, leaving 4. Fill up to 6,
burn 4: 2 left. At station 3: 2 + 3 - 2 = 3. At station 0: 3 + 1 - 3 = 1 left on arrival back at
station 1. Stations 0 and 2 burn more than they give, so a trip from either can't even reach the
next station, and a trip from station 3 runs dry between stations 0 and 1.

```grid
collabels: 0 1 2 3
rowlabels: gas cost gain
1 5 2 3
3 1 4 2
-2 4 -2 1
highlight: 2,1
caption: gain = gas - cost at each station; starting at station 1 works
```

**Example 2**

```
Input:  gas = [3, 1, 2], cost = [2, 3, 2]
Output: -1
```

The stations hold 6 units of gas in all, but the loop burns 7, so no start can make it.

**Example 3**

```
Input:  gas = [0, 2, 1, 6], cost = [2, 3, 2, 1]
Output: 3
```

Stations 0, 1 and 2 each burn more than they give, so a trip can't start at any of them. From
station 3: 6 - 1 = 5, then 5 + 0 - 2 = 3, then 3 + 2 - 3 = 2, then 2 + 1 - 2 = 1 on arrival back.

**Constraints**

- `n == len(gas) == len(cost)`
- `1 <= n <= 10^5`
- `0 <= gas[i], cost[i] <= 10^4`
- At most one starting station works.
