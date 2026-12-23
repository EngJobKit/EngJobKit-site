## Understand the problem

Each turn removes one senator for good, so the vote always ends: sooner or later one party is all
that's left, and its next senator to act announces victory. The question is who that is when both
sides play well.

Two observations narrow the choices on every turn:

- **Never remove an ally.** It only weakens your own side.
- **A senator who has already acted this round still matters.** They act again next round, so they
  are a perfectly good target.

Counting senators isn't enough. In Example 2, `"RRDDD"`, Radiant wins two against three, because
its senators act before any Dire senator can. Order matters as much as numbers.

Edge cases to test:

| `senate` | Winner | Why |
|---|---|---|
| `"R"` | Radiant | the only senator announces at once |
| `"RRRR"` | Radiant | one party only: senator 0 announces |
| `"DR"` | Dire | equal numbers: the first to act removes the other |
| `"DDRRR"` | Dire | a minority that acts first can win |
| `"RRDDDDR"` | Dire | senator 5 removes senator 0, wrapping around into round 2 |

## Brute force: try every removal

The rules define "plays as well as possible" as a game. The state is the set of senators who still
vote plus whose turn it is, and the senator to move wins if any of their possible removals leads to a
state their party wins. Searching that game tree tries every removal on every turn, which is
exponential: fine for checking an idea on 8 senators, hopeless for 10^5. (The tests use exactly this
search, on up to 10 senators, to check the reference.)

So we need a rule for the best removal, and a fast way to apply it.

## The key insight: remove the next opponent to act

Suppose it's senator X's turn. Among the opponents, one will act **next**: the first one after X in
turn order, wrapping around to the start of the next round if needed. Call them Y.

Removing Y is never worse than removing some other opponent Z. Z acts after Y, so anything Z could
do on their turn, such as removing one of X's allies, Y would do sooner. Leaving Y and taking Z
gives the other side an earlier move, never a better position. That is an exchange argument:
swap any other removal for "remove Y" and the result is at least as good. See
[greedy](#/algo/learn/patterns/greedy) for the pattern.

With that rule, the whole vote is fixed. Simulating it with a list (scan forward from X for the next
opponent, delete them) is correct, but each turn scans and shifts O(n) senators: **O(n²)**. For
90,000 senators that's many seconds.

### Two queues

Here is the trick that makes it fast. Put the indices of the Radiant senators in one queue and those
of the Dire senators in another, each in the order of their next turns. Then:

- The **front of each queue** is the next senator of that party to act.
- The **smaller front acts first**, and the other front is exactly the opponent who acts next after
  it, which is who it removes.
- The senator who acted keeps their vote for the next round, so they go to the **back** of their
  queue. To sort after everyone still to act in this round, they come back as `index + n`.

When one queue is empty, the other party's next senator finds only allies and announces. Example 2,
`"RRDDD"` with n = 5:

| Step | Radiant queue | Dire queue | Fronts | What happens |
|---|---|---|---|---|
| 1 | 0, 1 | 2, 3, 4 | 0 and 2 | 0 acts first: Dire 2 is out, Radiant 0 returns as 5 |
| 2 | 1, 5 | 3, 4 | 1 and 3 | 1 acts first: Dire 3 is out, Radiant 1 returns as 6 |
| 3 | 5, 6 | 4 | 5 and 4 | 4 acts first: Radiant 5 (senator 0) is out, Dire 4 returns as 9 |
| 4 | 6 | 9 | 6 and 9 | 6 (senator 1) acts first: Dire 9 (senator 4) is out |
| end | 11 | empty | | Radiant wins |

Step 3 is where `+ n` pays off. Senator 0 already acted in round 1, so in round 2 it is "index 5",
and senator 4, still to act in round 1, correctly goes before it:

```array
label: radiant
values: 5 6
pointers: front=0
caption: before step 3: senators 0 and 1, both waiting for round 2
---
label: dire
values: 4
pointers: front=0
highlight: 0
caption: senator 4 hasn't acted in round 1 yet: 4 < 5, so it goes first
---
label: radiant
values: 6
pointers: front=0
caption: after step 3: senator 0 (index 5) is removed
---
label: dire
values: 9
pointers: front=0
caption: senator 4 returns as 4 + 5 = 9, for round 3
```

## The solution

```solution
```

**Why it works.** The queues always hold the senators still voting, each in the order of their next
turns, where an index of `i + n` means "senator i, one round later". Comparing the fronts finds the
senator who acts next overall, and the other front is the next opponent after them, so each step is
one turn of the greedy rule. Turns where a senator has already been removed are skipped
automatically: they're no longer in any queue.

What to watch for:

- **`+ n`, not "back of the queue" alone.** Putting the senator back with their old index would
  make them compare as if they were still in the current round.
- **Who removes whom.** The smaller index acts; the larger one is removed and is *not* put back.
- **Return the full party name**, `"Radiant"` or `"Dire"`, not the letter.

## Complexity

- **Time: O(n).** Every step removes one senator for good, so there are at most n - 1 steps, each
  O(1).
- **Space: O(n)** for the two queues.

Indices grow by n each round, but the number of voters at least halves every round (everyone who
acts removes someone), so they stay below n × (log₂ n + 2), far from overflowing an `int`.

## Pitfalls and variations

- **Deciding by majority.** `"RRDDD"` and `"DDRRR"` are won by the minority.
- **Removing only within the current round.** The next opponent to act may sit earlier in the
  order, in the next round: in `"RRDDDDR"`, senator 4 removes senator 6, and senator 5 has to wrap
  around and remove senator 0.
- **Simulating with deletions from a list or string.** It's correct, but O(n²): each deletion shifts
  everything after it.
- **Forgetting that the senator who acted votes again.** Dropping both fronts each step undercounts
  the winning side.

**Follow-up: prove the greedy rule.** Interviewers sometimes ask why removing the next opponent is
optimal. The answer is the exchange argument above: any other removal leaves an opponent who acts
sooner, so it can't be better.

**Another O(n) simulation: removals owed.** Keep one queue of all the senators in turn order, and
two counters: how many Radiant and how many Dire senators are due to be removed. Pop the front
senator. If their party has a removal due, they are the one removed: decrement the counter and drop
them. Otherwise they act: add one removal due against the other party, and put them at the back.
Stop when one party has no senators left in the queue. A removal that is due lands on the next
opponent to take a turn, which is exactly the greedy rule.

**Follow-up: more than two parties.** The "next opponent" rule no longer settles it, since a senator
must also choose *which* party to weaken. Expect to discuss it rather than code it.
