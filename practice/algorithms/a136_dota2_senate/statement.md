A senate has two parties, Radiant and Dire. Its senators sit in a fixed order, given by the string
`senate`: senator `i` is Radiant if `senate[i]` is `'R'` and Dire if it is `'D'`.

The senate votes in rounds. In each round the senators take turns in order, from senator 0 to
senator `n - 1`, skipping any senator who has lost the right to vote. On their turn, a senator does
exactly one of two things:

- If every senator who still has the right to vote belongs to their own party, they announce
  victory for their party, and the vote is over.
- Otherwise, they take away the right to vote from one other senator who still has it. That
  senator gets no more turns, in this round or any later one.

After senator `n - 1`, the next round starts again from senator 0. Every senator plays as well as
possible for their own party. Return the party that wins: `"Radiant"` or `"Dire"`.

**Example 1**

```
Input:  senate = "DRR"
Output: "Radiant"
```

Senator 0 removes senator 1, then senator 2 removes senator 0. In round 2, senator 2 is the only
one left and announces victory for Radiant.

**Example 2**

```
Input:  senate = "RRDDD"
Output: "Radiant"
```

Radiant has fewer senators but acts first. Senators 0 and 1 remove senators 2 and 3. Senator 4
removes senator 0, the next Radiant senator to act (in round 2). Then, in round 2, senator 1
removes senator 4 and Radiant is alone.

```array
label: senate
values: R R D D D
pointers: turn=0
caption: round 1: senator 0 removes senator 2, the next Dire senator to act
---
label: senate
values: R R D D D
pointers: turn=1
dim: 2
caption: senator 1 removes senator 3
---
label: senate
values: R R D D D
pointers: turn=4
dim: 2 3
caption: senator 4 removes senator 0, who would act next, at the start of round 2
---
label: senate
values: R R D D D
pointers: turn=1
dim: 0 2 3
caption: round 2: senator 1 removes senator 4, and only Radiant is left
```

**Example 3**

```
Input:  senate = "RDDDR"
Output: "Dire"
```

Senator 0 removes senator 1. Senator 2 removes senator 4, and senator 3 removes senator 0. In round
2, senator 2 finds only Dire senators left and announces victory.

**Constraints**

- `1 <= len(senate) <= 10^5`
- Every character of `senate` is `'R'` or `'D'`.
