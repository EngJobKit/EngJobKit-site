"""Tests for Reconstruct Itinerary. Expected outputs come from solution.py, checked against brute()
(backtracking that tries destinations in alphabetical order, so the first complete trip it finds
is the smallest) on every case and on random ones.

The time-limited tests make backtracking exponential. ABC is the alphabetically smallest
destination out of JFK, but it is where the trip must end, and it has ten round trips of its own
(QAZ, QBZ, ...). Backtracking takes ABC first and tries every order of those round trips, 10!
of them, before it learns that the JFK tickets were left unused, and it does this again every
time it is back at JFK. Hierholzer's algorithm never undoes a ticket. The second test hides the
same trap at the end of a 250-ticket tour."""

import random

AIRPORTS = ["ATL", "BOS", "DEN", "LAX", "MIA", "ORD", "PHX", "SEA", "SFO", "YUL"]


def walk(rng, length, airports, end_at=None):
    """Tickets for a random trip of `length` flights from JFK among `airports` (plus JFK), never
    flying from an airport to itself, ending at `end_at` if given. Shuffled."""
    stops = ["JFK", *airports]
    trip = ["JFK"]
    for i in range(length):
        if end_at is not None and i == length - 1 and trip[-1] != end_at:
            trip.append(end_at)
        else:
            trip.append(rng.choice([a for a in stops if a != trip[-1]]))
    tickets = [[a, b] for a, b in zip(trip, trip[1:], strict=False)]
    rng.shuffle(tickets)
    return tickets


def round_trips(hub, others):
    return [t for o in others for t in ([hub, o], [o, hub])]


def trap(round_trips_at_abc, seed, tour=None):
    """JFK -> ABC, where ABC is the end of the trip and has its own round trips. Before it, two
    round trips out of JFK, or a random tour back to JFK of `tour` flights."""
    rng = random.Random(seed)
    if tour is None:
        tickets = round_trips("JFK", ["MXA", "MXB"])
    else:
        tickets = walk(rng, tour, AIRPORTS, end_at="JFK")
    tickets.append(["JFK", "ABC"])
    tickets += round_trips("ABC", [f"Q{chr(65 + i)}Z" for i in range(round_trips_at_abc)])
    rng.shuffle(tickets)
    return tickets


SHOWN = [
    {
        "name": "Example 1",
        "args": ([["BOS", "SEA"], ["JFK", "ORD"], ["ORD", "BOS"]],),
        "expect": ["JFK", "ORD", "BOS", "SEA"],
    },
    {
        "name": "Example 2",
        "args": ([["JFK", "LAX"], ["JFK", "DEN"], ["DEN", "JFK"]],),
        "expect": ["JFK", "DEN", "JFK", "LAX"],
    },
    {
        "name": "Example 3",
        "args": ([["JFK", "AUS"], ["JFK", "MIA"], ["MIA", "JFK"]],),
        "expect": ["JFK", "MIA", "JFK", "AUS"],
    },
]

HIDDEN = [
    {"name": "one ticket", "args": ([["JFK", "YYZ"]],), "expect": ["JFK", "YYZ"]},
    {
        "name": "there and back",
        "args": ([["SEA", "JFK"], ["JFK", "SEA"]],),
        "expect": ["JFK", "SEA", "JFK"],
    },
    {
        "name": "the same round trip twice",
        "args": ([["JFK", "SEA"], ["SEA", "JFK"], ["SEA", "JFK"], ["JFK", "SEA"]],),
        "expect": ["JFK", "SEA", "JFK", "SEA", "JFK"],
    },
    {
        "name": "a dead end in the middle of the trip",
        "args": ([["JFK", "BOS"], ["BOS", "ATL"], ["BOS", "DEN"], ["DEN", "BOS"]],),
        "expect": ["JFK", "BOS", "DEN", "BOS", "ATL"],
    },
    {
        "name": "loops through JFK, taken in alphabetical order",
        "args": (round_trips("JFK", ["SFO", "ATL", "MIA", "DEN"]),),
        "expect": ["JFK", "ATL", "JFK", "DEN", "JFK", "MIA", "JFK", "SFO", "JFK"],
    },
    {
        "name": "the smallest choice is a dead end twice over",
        "args": (
            [
                ["JFK", "AAA"],
                ["JFK", "BBB"],
                ["BBB", "JFK"],
                ["AAA", "CCC"],
                ["AAA", "DDD"],
                ["DDD", "AAA"],
            ],
        ),
        "expect": ["JFK", "BBB", "JFK", "AAA", "DDD", "AAA", "CCC"],
    },
    {
        "name": "a loop that must be spliced in later",
        "args": ([["JFK", "KUL"], ["JFK", "NRT"], ["NRT", "JFK"], ["NRT", "ICN"], ["ICN", "NRT"]],),
    },
    {
        "name": "12 random flights among 4 airports",
        "args": (walk(random.Random(1), 12, AIRPORTS[:3]),),
    },
    {
        "name": "60 random flights among 6 airports",
        "args": (walk(random.Random(2), 60, AIRPORTS[:5]),),
    },
    {
        "name": "300 random flights among 4 airports",
        "args": (walk(random.Random(3), 300, AIRPORTS[:3]),),
    },
    {
        "name": "300 random flights among 11 airports",
        "args": (walk(random.Random(4), 300, AIRPORTS),),
    },
    {
        "name": "a dead end with ten round trips of its own",
        "args": (trap(10, 5),),
        "limit_ms": 500,
    },
    {
        "name": "the same trap after a 250-flight tour",
        "args": (trap(9, 6, tour=250),),
        "limit_ms": 500,
    },
]


def brute(tickets):
    """Backtracking: extend the trip from the current airport with each unused ticket in
    alphabetical order of destination, undoing it when the trip gets stuck. The first trip that
    uses every ticket is the smallest."""
    tickets = sorted(tickets)
    out_of = {}
    for i, (src, _) in enumerate(tickets):
        out_of.setdefault(src, []).append(i)
    used = [False] * len(tickets)
    trip = ["JFK"]

    def extend():
        if len(trip) == len(tickets) + 1:
            return True
        tried = set()
        for i in out_of.get(trip[-1], []):
            dst = tickets[i][1]
            if used[i] or dst in tried:
                continue
            tried.add(dst)  # a repeated ticket would only repeat the same search
            used[i] = True
            trip.append(dst)
            if extend():
                return True
            used[i] = False
            trip.pop()
        return False

    extend()
    return trip


def random_cases(rng: random.Random):
    for _ in range(300):
        airports = rng.sample(AIRPORTS, rng.randint(1, 4))
        yield (walk(rng, rng.randint(1, 9), airports),)
