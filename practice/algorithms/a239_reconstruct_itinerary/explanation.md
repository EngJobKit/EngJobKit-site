## Understand the problem

Draw an airport as a node and a ticket as a directed edge. Two tickets for the same flight are two
parallel edges. A trip that uses every ticket exactly once is a walk that crosses every edge once,
an **Eulerian path**, and it must start at JFK. The problem promises one exists; we want the
alphabetically smallest.

The smallest trip starts with the smallest destination out of JFK *if* that choice can still be
completed. That "if" is the whole difficulty. In Example 3 the smallest choice, AUS, has no tickets
out of it, so taking it first strands the traveller with the MIA tickets unused. AUS must be the
**last** stop instead.

Cases to keep in mind:

- **Repeated tickets.** `[["JFK", "SEA"], ["SEA", "JFK"], ["JFK", "SEA"], ["SEA", "JFK"]]` is two
  round trips; a set of destinations would lose one. Keep a list, or a count.
- **Dead ends anywhere**, not only at JFK: the walk can get stuck halfway through.
- **The trip can end anywhere**, including back at JFK.
- Comparing whole lists airport by airport is the same as comparing the joined strings, since
  every code has three letters.

## Brute force: backtracking

Walk from JFK, trying the unused tickets out of the current airport in alphabetical order. When
the walk is stuck with tickets left, undo the last ticket and try the next one. Because choices
are tried smallest first, the first complete trip found is the answer.

```python
def findItinerary(self, tickets: list[list[str]]) -> list[str]:
    tickets = sorted(tickets)
    used = [False] * len(tickets)
    trip = ["JFK"]

    def extend() -> bool:
        if len(trip) == len(tickets) + 1:
            return True
        for i, (src, dst) in enumerate(tickets):
            if not used[i] and src == trip[-1]:
                used[i] = True
                trip.append(dst)
                if extend():
                    return True
                used[i] = False
                trip.pop()
        return False

    extend()
    return trip
```

It is correct, and often fast, but a dead end can be found very late. Suppose JFK has a ticket to
ABC and a couple of round trips, and ABC is where the trip must end, with ten round trips of its
own:

```mermaid
flowchart LR
  J((JFK)):::accent -->|"smallest"| A((ABC)):::bad
  J <--> X1((MXA))
  J <--> X2((MXB))
  A <--> Y1((QAZ))
  A <--> Y2((QBZ))
  A <--> Y3(("..."))
```

Taking ABC first is wrong, but the search only finds out after trying every order of ABC's ten
round trips, `10!`, over 3.6 million, before backing up. It then does the same after each JFK round
trip. In general backtracking is **exponential**.

## The key insight: where the walk gets stuck is where the trip ends

Run the greedy walk without undoing anything. When it gets stuck at an airport, every ticket out of
that airport is used, so in a trip that uses everything, that airport must come **last** (among the
tickets still unused). Record it as the end of the trip, back up one airport, and if that airport
still has unused tickets, walk again from there. Each detour is a loop that comes back to where it
started, or ends at the same dead end, so it slots in just before what has already been recorded.

This is **Hierholzer's algorithm**. As code, it is a depth-first search that adds an airport to the
route only when all of its tickets are used (post-order), so the route is built from the end
backwards.

With `tickets = [["JFK", "BOS"], ["BOS", "ATL"], ["BOS", "DEN"], ["DEN", "BOS"]]`, the search path
(the recursion stack) and the route, built backwards:

```array
label: path
values: JFK BOS ATL
highlight: 2
caption: smallest tickets first: JFK → BOS → ATL. Nothing leaves ATL: route = [ATL]
---
label: path
values: JFK BOS
highlight: 1
caption: back up to BOS: its DEN ticket is still unused, so walk again from BOS
---
label: path
values: JFK BOS DEN BOS
highlight: 3
caption: BOS → DEN → BOS, and BOS is out of tickets: route = [ATL, BOS]
---
label: path
values: _
caption: unwinding adds DEN, BOS, JFK: route = [ATL, BOS, DEN, BOS, JFK]
```

Reversed, the trip is JFK, BOS, DEN, BOS, ATL. The greedy walk tried ATL first, as alphabetical
order says, found it was the end, and the post-order put it last; the loop through DEN went in
before it. No ticket was ever un-used.

## The solution

```solution
```

**Why it gives the smallest trip.** At each airport the search takes destinations in alphabetical
order. If a destination's walk comes back around, it simply continues from this airport inside that
call, so the trip goes there first, which is the smallest choice. The search only returns to an
airport's loop with tickets left when the walk it started got stuck: that walk holds the end of the
trip and is placed after everything found later. So the smaller destination is postponed only when
taking it now would strand the traveller, which is exactly when the alphabetical rule must give way.

What to watch for:

- **Append after the loop, not before.** Appending when an airport is entered gives the greedy walk,
  which fails Example 3.
- **Pop the smallest destination in O(1).** Sorting the tickets in reverse and appending gives
  each airport a list whose smallest destination is at the end, ready for `pop()`. A heap per
  airport works too, at O(log) per ticket.
- **Recursion depth** equals the number of tickets in the worst case, 300 here. For much larger
  inputs, use the explicit-stack version below.

## Complexity

With E tickets:

- **Time: O(E log E)** for the sort. The search itself pops each ticket exactly once and appends
  each stop once: O(E).
- **Space: O(E)** for the destination lists, the route and the recursion stack.

## Another way: an explicit stack

The same algorithm without recursion. The top of the stack is the current airport; take a ticket
out of it if one is left, otherwise move it to the route:

```python
from collections import defaultdict


def findItinerary(self, tickets: list[list[str]]) -> list[str]:
    targets = defaultdict(list)
    for src, dst in sorted(tickets, reverse=True):
        targets[src].append(dst)
    stack, route = ["JFK"], []
    while stack:
        if targets[stack[-1]]:
            stack.append(targets[stack[-1]].pop())
        else:
            route.append(stack.pop())
    return route[::-1]
```

## Pitfalls and variations

- **The greedy walk** (smallest ticket, never undo) fails whenever the smallest destination is a
  dead end that isn't the last stop (Example 3).
- **A set of destinations** loses repeated tickets.
- **Backtracking with sorting** passes small inputs but is exponential on dead ends found late.
- **Is there an Eulerian path at all?** In a directed graph: every airport has as many tickets in
  as out, except possibly a start with one extra out and an end with one extra in, and every
  airport with a ticket is reachable from the start.
- **No fixed start** (*Valid Arrangement of Pairs*): start at the node with one more edge out than
  in, or anywhere if there is none, and run the same search.
- **Undirected edges**: the same idea, with each edge removed from both ends when used. A path
  exists when zero or two nodes have odd degree.
- **Visit every node rather than every edge** (a Hamiltonian path) is a different, much harder
  problem: no polynomial algorithm is known.
