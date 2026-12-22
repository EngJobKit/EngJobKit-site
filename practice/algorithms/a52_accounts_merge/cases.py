"""Tests for Accounts Merge. Expected outputs come from solution.py, checked against brute().
The merged accounts may come in any order ("compare": "unordered"), but inside each one the name
comes first and the emails are sorted."""

import random

SHOWN = [
    {
        "name": "Example 1",
        "args": (
            [
                ["Maya", "maya@home.test", "mk@work.test"],
                ["Leo", "leo@home.test"],
                ["Maya", "maya@club.test", "m99@club.test"],
                ["Maya", "m99@club.test", "mk@work.test"],
            ],
        ),
        "expect": [
            ["Maya", "m99@club.test", "maya@club.test", "maya@home.test", "mk@work.test"],
            ["Leo", "leo@home.test"],
        ],
    },
    {
        "name": "Example 2",
        "args": ([["Sam", "sam@home.test"], ["Sam", "sam@work.test"]],),
        "expect": [["Sam", "sam@home.test"], ["Sam", "sam@work.test"]],
    },
    {
        "name": "Example 3",
        "args": ([["Ada", "zed@a.test", "ada@a.test", "zed@a.test"]],),
        "expect": [["Ada", "ada@a.test", "zed@a.test"]],
    },
]


def strangers(n: int, seed: int) -> list[list[str]]:
    """n accounts with one email each and nothing shared. They all have the same name, so
    comparing only accounts with equal names doesn't help."""
    emails = [f"{i}@a.b" for i in range(n)]
    random.Random(seed).shuffle(emails)
    return [["Al", email] for email in emails]


def long_chain(n: int, seed: int) -> list[list[str]]:
    """Account i lists emails i and i + 1, so all n accounts are one person, but only through a
    chain of n links. Shuffled, so groups form all over the chain and join up later."""
    accounts = [["Al", f"{i}@a.b", f"{i + 1}@a.b"] for i in range(n)]
    random.Random(seed).shuffle(accounts)
    return accounts


HIDDEN = [
    {"name": "one account", "args": ([["Ada", "ada@a.test"]],), "expect": [["Ada", "ada@a.test"]]},
    {
        "name": "two accounts share an email",
        "args": ([["Bo", "b@a.test", "a@a.test"], ["Bo", "c@a.test", "b@a.test"]],),
        "expect": [["Bo", "a@a.test", "b@a.test", "c@a.test"]],
    },
    {
        "name": "the same account twice",
        "args": ([["Bo", "b@a.test", "a@a.test"], ["Bo", "a@a.test", "b@a.test"]],),
        "expect": [["Bo", "a@a.test", "b@a.test"]],
    },
    {
        "name": "the last account joins two groups",
        "args": (
            [
                ["Kim", "k1@a.test", "k2@a.test"],
                ["Kim", "k3@a.test", "k4@a.test"],
                ["Kim", "k2@a.test", "k3@a.test"],
            ],
        ),
        "expect": [["Kim", "k1@a.test", "k2@a.test", "k3@a.test", "k4@a.test"]],
    },
    {
        "name": "a chain that links up backwards",
        "args": (
            [
                ["Kim", "d@a.test", "e@a.test"],
                ["Kim", "c@a.test", "d@a.test"],
                ["Kim", "b@a.test", "c@a.test"],
                ["Kim", "a@a.test", "b@a.test"],
            ],
        ),
        "expect": [["Kim", "a@a.test", "b@a.test", "c@a.test", "d@a.test", "e@a.test"]],
    },
    {
        "name": "two people with the same name, two accounts each",
        "args": (
            [
                ["Sam", "s1@a.test", "s2@a.test"],
                ["Sam", "t1@a.test", "t2@a.test"],
                ["Sam", "t2@a.test"],
                ["Sam", "s2@a.test", "s3@a.test"],
            ],
        ),
        "expect": [
            ["Sam", "s1@a.test", "s2@a.test", "s3@a.test"],
            ["Sam", "t1@a.test", "t2@a.test"],
        ],
    },
    {
        "name": "one email shared by every account",
        "args": (
            [
                ["Eva", "x@a.test", "e4@a.test"],
                ["Eva", "e1@a.test", "x@a.test"],
                ["Eva", "x@a.test"],
                ["Eva", "e3@a.test", "x@a.test", "e2@a.test"],
            ],
        ),
        "expect": [["Eva", "e1@a.test", "e2@a.test", "e3@a.test", "e4@a.test", "x@a.test"]],
    },
    {
        "name": "digits and dots sort before letters",
        "args": (
            [["Ira", "ab@a.test", "a@a.test"], ["Ira", "a.b@a.test", "a1@a.test", "ab@a.test"]],
        ),
        "expect": [["Ira", "a.b@a.test", "a1@a.test", "a@a.test", "ab@a.test"]],
    },
    {
        "name": "nothing to merge, different people",
        "args": ([["Lin", "lin@a.test"], ["Ola", "ola@a.test"], ["Lin", "lin@b.test"]],),
        "expect": [["Lin", "lin@a.test"], ["Lin", "lin@b.test"], ["Ola", "ola@a.test"]],
    },
    {
        "name": "two accounts already in one group share a second email",
        "args": (
            [
                ["Uma", "u1@a.test", "u2@a.test", "u3@a.test"],
                ["Uma", "u3@a.test", "u1@a.test"],
                ["Uma", "u2@a.test", "u4@a.test", "u1@a.test"],
            ],
        ),
        "expect": [["Uma", "u1@a.test", "u2@a.test", "u3@a.test", "u4@a.test"]],
    },
    {
        "name": "5,000 accounts, nothing shared",
        "args": (strangers(5000, 52),),
        "limit_ms": 500,
    },
    {
        "name": "4,000 accounts in one long chain",
        "args": (long_chain(4000, 53),),
        "limit_ms": 500,
    },
]


def brute(accounts):
    """Keep merging any two groups that share an email until no two do."""
    groups = [(name, set(emails)) for name, *emails in accounts]
    merged = True
    while merged:
        merged = False
        for i in range(len(groups)):
            for j in range(i + 1, len(groups)):
                if groups[i][1] & groups[j][1]:
                    groups[i][1].update(groups.pop(j)[1])
                    merged = True
                    break
            if merged:
                break
    return [[name, *sorted(emails)] for name, emails in groups]


def naive(accounts):
    """The O(n²) approach the large tests must reject: compare every pair of accounts to build a
    graph, then walk its connected components."""
    sets = [set(emails) for _, *emails in accounts]
    linked = [[] for _ in accounts]
    for i, emails in enumerate(sets):
        for j in range(i):
            if emails & sets[j]:
                linked[i].append(j)
                linked[j].append(i)
    seen, out = set(), []
    for start in range(len(accounts)):
        if start in seen:
            continue
        seen.add(start)
        stack, emails = [start], set()
        while stack:
            i = stack.pop()
            emails |= sets[i]
            for j in linked[i]:
                if j not in seen:
                    seen.add(j)
                    stack.append(j)
        out.append([accounts[start][0], *sorted(emails)])
    return out


def random_cases(rng: random.Random):
    for _ in range(400):
        # Emails belong to one person each, so accounts that share one always share a name too.
        people = [
            (rng.choice(["Ann", "Bob"]), [f"{p}{i}@a.test" for i in range(rng.randint(1, 6))])
            for p in "vwxyz"[: rng.randint(1, 5)]
        ]
        accounts = []
        for _ in range(rng.randint(1, 9)):
            name, emails = rng.choice(people)
            accounts.append([name, *rng.choices(emails, k=rng.randint(1, 3))])
        yield (accounts,)
