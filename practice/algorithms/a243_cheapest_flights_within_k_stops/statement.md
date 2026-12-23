There are `n` cities, numbered `0` to `n - 1`, and a list of one-way flights:
`flights[i] = [from, to, price]` is a flight from city `from` to city `to` that costs `price`.

You want to travel from city `src` to city `dst` with **at most `k` stops**. A stop is a city where
you land and change planes on the way, so a trip with at most `k` stops takes at most `k + 1`
flights. Return the cheapest total price of such a trip, or `-1` if no trip with at most `k` stops
reaches `dst`.

The first three examples share these flights:

```mermaid
flowchart LR
  c0((0)) -->|50| c1((1))
  c1 -->|50| c3((3))
  c0 -->|20| c2((2))
  c2 -->|10| c1
  c0 -->|200| c3
```

**Example 1**

```
Input:  n = 4, flights = [[0, 1, 50], [1, 3, 50], [0, 2, 20], [2, 1, 10], [0, 3, 200]],
        src = 0, dst = 3, k = 1
Output: 100
```

The cheapest trip overall, 0 → 2 → 1 → 3 for 80, makes two stops. With one stop allowed, the best
is 0 → 1 → 3 for 50 + 50 = 100.

**Example 2**

```
Input:  n = 4, flights = [[0, 1, 50], [1, 3, 50], [0, 2, 20], [2, 1, 10], [0, 3, 200]],
        src = 0, dst = 3, k = 2
Output: 80
```

Two stops are allowed now, so 0 → 2 → 1 → 3 for 20 + 10 + 50 = 80 counts.

**Example 3**

```
Input:  n = 4, flights = [[0, 1, 50], [1, 3, 50], [0, 2, 20], [2, 1, 10], [0, 3, 200]],
        src = 0, dst = 3, k = 0
Output: 200
```

No stops: only the direct flight is allowed.

**Example 4**

```
Input:  n = 3, flights = [[0, 1, 5], [1, 0, 5]], src = 0, dst = 2, k = 2
Output: -1
```

No flight lands in city 2, so it can't be reached with any number of stops.

**Constraints**

- `2 <= n <= 100`
- `0 <= len(flights) <= 5000`
- `flights[i] = [from, to, price]` with `0 <= from, to < n`, `from != to` and
  `1 <= price <= 10^4`. There is at most one flight from any city to any other city.
- `0 <= src, dst, k < n`, and `src != dst`.
