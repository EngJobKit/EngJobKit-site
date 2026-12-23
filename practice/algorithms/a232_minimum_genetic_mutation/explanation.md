## Understand the problem

Make every valid gene a node of a [graph](#/algo/learn/data-structures/graphs), and join two genes
when one mutation turns one into the other, that is, when they differ in exactly one position. The
answer is the fewest edges on a path from `startGene` to `endGene`. Example 3's graph shows why it
can fail:

```mermaid
flowchart LR
  s(("CCCCCCCC")):::accent --- a(("CCCCGCCC"))
  a --- b(("CCCCGGCC"))
  e(("CCCCGGGG")):::bad
```

`CCCCGGCC` and `CCCCGGGG` differ in two positions, and no gene in the bank sits between them, so
`endGene` is in a piece of its own: `-1`.

The rules to pin down before coding:

- **`startGene == endGene`** needs no mutations: `0`, even with an empty bank.
- **`endGene` must be in the bank**, or the answer is `-1` (Example 4), however close it is.
- **`startGene` doesn't have to be in the bank**, and if it is, it must not be counted twice.
- **The answer counts mutations** (edges), not genes. A path through three genes is 2 mutations.

## Brute force

Find each gene's neighbors by comparing it with every gene in the bank, position by position, and
run a BFS. Each comparison is 8 steps, but there are O(N²) of them for N genes: with 4,000 genes
that is 8 million comparisons, a couple of seconds in Python. With the bank of at most 10 genes
that the classic version of this problem allows, that would be fine; with thousands it isn't.

## The key insight: there are only 24 possible mutations

A gene has 8 positions, and each can change to 3 other letters: **24 mutations**, whatever the
size of the bank. So instead of searching the bank for a gene's neighbors, generate its 24
mutations and keep those that are in a set of the bank's genes, an O(1) check each. Then run
[BFS by levels](#/algo/learn/patterns/bfs-by-levels-and-shortest-paths): level k holds the genes
exactly k mutations from the start, and the first level that produces `endGene` is the answer.

One more saving: remove each gene from the set the moment it is reached. The set then holds only
the genes nobody has reached yet, so "in the set" means "valid and new", and no gene is queued
twice.

On Example 2 (the bank is `GATTACAT`, `GCTTACAA`, `GCTTACAT`, `TATTACAA`):

```array
label: level 0
values: GATTACAA
caption: the start gene
---
label: level 1
values: TATTACAA GCTTACAA GATTACAT
caption: 3 of GATTACAA's 24 mutations are in the bank. Remove them from it
---
label: level 2
values: GCTTACAT
highlight: 0
caption: TATTACAA gives nothing new. GCTTACAA gives GCTTACAT, the end: 2
```

## The solution

```solution
```

**Why it is correct.** It is BFS on the mutation graph. The 24 mutations of a gene include every
gene one position away, so filtering them by the set yields exactly its valid neighbors. BFS
reaches genes in order of distance, and removing each gene from `unseen` when it is first reached
keeps it on the lowest level that reaches it. So the level that first produces `endGene` is the
fewest mutations; if the levels run out, no route exists.

What to watch for:

- **Do the two early checks.** Without `startGene == endGene`, an equal pair with an empty bank
  returns `-1`. Without the bank check for `endGene`, nothing breaks here (it is never generated as
  valid), but returning early saves the whole search.
- **Remove `startGene` from the set** in case it is in the bank, so the search can't come back to
  it.
- **Skip the letter already there.** Changing `A` to `A` is not a mutation; in this code it would be
  harmless (the gene is no longer in the set), but it wastes a lookup.

## Complexity

With N genes in the bank and genes of length L = 8 over an alphabet of 4 letters:

- **Time: O(N · L · 3 · L)**, that is O(N) for fixed L. Each gene is taken out of a level at most
  once; it generates 24 mutations, each built and hashed in O(L).
- **Space: O(N · L)** for the set of genes and the levels.

## Pitfalls and variations

- **Depth-first search** finds a route, not necessarily the shortest one.
- **Counting genes instead of mutations.** Example 1 is 2 mutations, through 3 genes.
- **Marking genes visited when they leave the queue** instead of when they are found lets a gene
  be queued once per neighbor that reaches it. Still correct, but with more work.
- **Comparing against the whole bank** for every gene: O(N²), which the hidden tests reject.
- **Words instead of genes**: [Word Ladder](#/algo/problem/a229_word_ladder) is the same search with
  26 letters and words of up to 10 letters. Generating `25 · L` candidates per word still works
  there, and its explanation also shows how to file words under wildcard patterns (`co*d`), which
  builds `L` strings per word instead of `25 · L`.
- **Mutations with different costs** (some changes rarer than others): the edges get weights, and
  BFS gives way to Dijkstra's algorithm with a heap
  ([weighted edges](#/algo/learn/patterns/weighted-edges-dijkstra)).
- **Return the mutation sequence**: remember, for each gene, the gene it was reached from, and walk
  back from `endGene`.
- **Search from both ends** at once, growing the smaller frontier each time, and stop when they
  meet. With 24 neighbors per gene this explores far fewer genes when the answer is long.
