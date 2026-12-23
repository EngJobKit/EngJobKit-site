A traveller has kept every plane ticket from a trip, but lost track of the order. `tickets[i] =
[from, to]` is a one-way flight from airport `from` to airport `to`; airports are written as
three capital letters. The trip started at `"JFK"` and used **every ticket exactly once**.

Return the trip as the list of airports visited, in order, starting with `"JFK"`. Several trips
may use all the tickets; return the one that comes first in alphabetical order when the lists
are compared airport by airport (so `["JFK", "ATL", ...]` comes before `["JFK", "BOS", ...]`).
At least one trip that uses every ticket is guaranteed to exist.

**Example 1**

```
Input:  tickets = [["BOS", "SEA"], ["JFK", "ORD"], ["ORD", "BOS"]]
Output: ["JFK", "ORD", "BOS", "SEA"]
```

Only one order chains the three tickets together from JFK.

**Example 2**

```
Input:  tickets = [["JFK", "LAX"], ["JFK", "DEN"], ["DEN", "JFK"]]
Output: ["JFK", "DEN", "JFK", "LAX"]
```

Flying to LAX first would strand the traveller there with two tickets unused. Going to DEN first
works, and DEN is also alphabetically first.

**Example 3**

```
Input:  tickets = [["JFK", "AUS"], ["JFK", "MIA"], ["MIA", "JFK"]]
Output: ["JFK", "MIA", "JFK", "AUS"]
```

AUS comes before MIA alphabetically, but nothing leaves AUS, so flying there first would end the
trip with tickets left over. The only trip that uses everything goes to MIA first.

```mermaid
flowchart LR
  J((JFK)):::accent -->|"last"| A((AUS)):::bad
  J -->|"first"| M((MIA))
  M --> J
```

**Constraints**

- `1 <= len(tickets) <= 300`
- `tickets[i] = [from, to]`, each three capital letters, with `from != to`.
- The same flight can appear on more than one ticket.
- A trip from `"JFK"` that uses every ticket exactly once exists.
