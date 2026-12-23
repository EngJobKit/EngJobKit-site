## Understand the problem

We never see the alphabet, only a list that is sorted by it. Each pair of neighbouring words leaks
at most one fact. Walk along both words to the **first position where they differ**: the earlier
word's letter comes first in the alphabet. Everything after that position is noise, because the
first difference alone decided the order of the two words.

Take `words = ["ca", "cb", "ab", "ad", "be"]`:

| Neighbours | First difference | Fact |
|---|---|---|
| `"ca"`, `"cb"` | `a` / `b` | `a` before `b` |
| `"cb"`, `"ab"` | `c` / `a` | `c` before `a` |
| `"ab"`, `"ad"` | `b` / `d` | `b` before `d` |
| `"ad"`, `"be"` | `a` / `b` | `a` before `b` (again) |

So `c` comes before `a`, which comes before `b`, which comes before `d`. Nothing at all is known
about `e`: it only appears after a first difference. It still belongs in the answer, anywhere, so
`"ceabd"`, `"cabde"` and `"ecabd"` are all correct.

Things to settle before coding:

- **A pair with no difference.** If the first word is a prefix of the second (`"ab"` then
  `"abc"`), the pair is fine and gives no fact. If the second is a proper prefix of the first
  (`"note"` then `"no"`, Example 3), no alphabet can sort the list: return `""` at once.
- **Contradictory facts.** In Example 4, `k` must come before `a` and `a` before `k`: `""`.
- **One word, or identical words.** No facts at all, so any order of the letters works.
- **Several answers.** Whenever two letters are never compared, either can go first, and the tests
  accept any valid order.

## Brute force

**Try every alphabet.** For each ordering of the letters that appear, sort `words` by it and see
whether the list comes back unchanged. With u distinct letters there are u! orderings: for 26
letters, about 4 × 10^26. Hopeless.

**Compare every pair of words.** A more reasonable first version takes a fact from every pair of
words, near or far, not just neighbours, then orders the letters. It is correct, but with n words of
length L it does O(n² · L) work: 12.5 million comparisons for 5,000 words, which is what the
time-limited tests reject. The far pairs never add anything, as the next section shows.

## The key insight: neighbours give every fact, and the facts form a graph

**Neighbours are enough.** Fix any alphabet. Dictionary order under it is transitive: if
`w1 <= w2` and `w2 <= w3`, then `w1 <= w3`. So a list is sorted exactly when every neighbouring
pair is in order, and an alphabet sorts `words` exactly when it satisfies the neighbouring facts
(and no word is followed by its own proper prefix). A fact from a far pair is implied: in Example 1,
`"mup"` and `"pl"` say `m` before `p`, which already follows from `m` before `u` and `u` before
`p`. That makes the work O(total letters) instead of O(n² · L).

**The facts form a directed graph.** Make each letter a node and each fact "`a` before `b`" an arrow
`a → b`. An alphabet that respects every fact is an order of the nodes in which every arrow points
forwards: a [topological order](#/algo/learn/patterns/topological-sort-and-cycles). One exists
exactly when the [graph](#/algo/learn/data-structures/graphs) has no cycle, the same question as in
[Course Schedule](#/algo/problem/a12_course_schedule), with letters for courses.

The graph of the example above. `e` has no arrows, but it is still a node:

```mermaid
flowchart LR
  c((c)) --> a((a))
  a --> b((b))
  b --> d((d))
  e((e)):::muted
```

**Kahn's algorithm** builds the order directly. Count each letter's missing predecessors (its
incoming arrows). Every letter with none is ready. Take a ready letter, append it to the order,
and lower the count of each letter it points to; any that reach zero become ready. A dash marks a
letter already placed:

```grid
collabels: c a b d e
rowlabels: missing
0 1 1 1 0
highlight: 0,0 0,4
caption: c and e wait for nothing: ready = [c, e]
---
collabels: c a b d e
rowlabels: missing
- 0 1 1 0
highlight: 0,1
caption: place c: a drops to 0. order = "c", ready = [e, a]
---
collabels: c a b d e
rowlabels: missing
- 0 1 1 -
caption: place e: it points nowhere. order = "ce", ready = [a]
---
collabels: c a b d e
rowlabels: missing
- - 0 1 -
highlight: 0,2
caption: place a: b drops to 0. order = "cea", ready = [b]
---
collabels: c a b d e
rowlabels: missing
- - - 0 -
highlight: 0,3
caption: place b: d drops to 0. order = "ceab", ready = [d]
---
collabels: c a b d e
rowlabels: missing
- - - - -
caption: place d. All five letters placed: "ceabd"
```

On a cycle the counts never reach zero. In Example 4, `k` waits for `a` and `a` waits for `k`, so
neither is ever ready and the order stays shorter than the number of letters:

```mermaid
flowchart LR
  k((k)):::bad --> a((a)):::bad
  a --> k
```

## The solution

```solution
```

It runs in two phases:

1. **Collect the facts.** One node per letter that appears, then one arrow per neighbouring pair
   (at its first difference), or an early `""` for a word followed by its own proper prefix.
   Python's `for ... else` runs the `else` only when the loop ends without `break`, that is,
   when the shorter word ran out with no difference.
2. **Order the letters** with Kahn's algorithm, and return `""` if any letter was never placed.

**Why it is correct.** Every letter Kahn places had all its predecessors placed before it, so the
order keeps every fact, and by the argument above it then sorts `words`. Conversely, if Kahn gets
stuck, every unplaced letter still waits for another unplaced letter. Following those waits must
eventually revisit a letter, which is a cycle of facts, and no alphabet satisfies a cycle.

What to watch for:

- **Build the nodes from every letter of every word**, not from the facts. Otherwise `e` above, or
  every letter of a one-word list, goes missing from the answer.
- **Count each arrow once.** Several pairs can give the same fact (`a` before `b` twice above). If
  the count goes up twice but the arrow is stored once, `b` never reaches zero and a valid list is
  reported as impossible. A set of successors, or a 26 × 26 table as in the Java and C++ versions,
  avoids this.
- **The prefix check comes before anything else** for that pair, and only the longer-then-shorter
  case is an error.

## Complexity

Let C be the total number of letters in `words`, and U the number of distinct letters (at most 26).

- **Time: O(C).** Each neighbouring comparison stops at its first difference, so it reads at most
  the shorter word, and each word takes part in at most two comparisons. Building the nodes reads
  every letter once. The graph has U nodes and at most U · (U - 1) arrows, so Kahn's algorithm
  costs O(U²), a constant bounded by the alphabet.
- **Space: O(U²)** for the graph and counts, which is O(1) for a fixed alphabet, besides the input.

Compared with taking a fact from every pair of words, O(n² · L), the neighbours-only version on
5,000 words does 5,000 comparisons instead of 12.5 million.

## Pitfalls and variations

- **Reading past the first difference.** `["ab", "ba"]` gives only `a` before `b`. Also adding
  `b` before `a` from the second letters creates a false cycle.
- **Treating a prefix pair as a fact.** `"ab"` before `"abc"` says nothing about the alphabet.
- **A repeated word with others between.** `["ab", "cd", "ab"]` gives `a` before `c` and `c`
  before `a`: a cycle, so `""`. Kahn's algorithm finds it without a special case.
- **DFS instead of Kahn.** The three-state search from Course Schedule works too: mark a letter
  *visiting*, explore its successors, then mark it *done* and push it on a list. Reaching a visiting
  letter means a cycle. The done order lists each letter after everything that must follow it, so
  reverse it at the end.
- **Follow-up: is the alphabet unique?** It is exactly when the ready queue never holds more than
  one letter. If two letters are ever ready together, they can swap.
- **Follow-up: the alphabetically smallest valid order.** Use a min-heap for the ready letters
  instead of a queue.
- **Follow-up: given the alphabet, is the list sorted?** (Verifying an Alien Dictionary.) Map each
  letter to its position and compare neighbours only, by the same first-difference and prefix
  rules: O(C).
- **Follow-up: a bigger alphabet** (Unicode, or tokens instead of letters). Nothing changes except
  that the 26-slot arrays become dictionaries, and the graph can now be large, so Kahn's O(U + E)
  matters.

> **Interview tip.** Say the two reductions out loud before coding: only neighbouring words matter,
> and only their first difference. The rest is a topological sort you have written before.
