## Understand the problem

Make each word a node of a [graph](#/algo/learn/data-structures/graphs), and join two words when
they differ in exactly one letter. A ladder is then a path from `beginWord` to `endWord`, and we
want the shortest one, counted in **words** (one more than the number of steps). Example 1's graph:

```mermaid
flowchart LR
  cold((cold)):::accent --- cord((cord))
  cord --- card((card))
  cord --- word((word))
  cord --- corm((corm))
  card --- ward((ward))
  word --- ward
  word --- worm((worm))
  corm --- worm
  ward --- warm((warm)):::good
  worm --- warm
```

Every edge has the same length, one step, so the shortest path is what a
[breadth-first search](#/algo/learn/patterns/bfs-by-levels-and-shortest-paths) finds: from `cold`,
the search reaches `cord` after one step, `card`, `word` and `corm` after two, `ward` and `worm`
after three, and `warm` after four. Four steps is five words.

Details to settle before coding:

- **`endWord` must be in `wordList`**, or the answer is `0` straight away (Example 3).
- **`beginWord` doesn't have to be**, and when it is (the hidden test "beginWord is in the list
  too"), it must not be used twice. Marking it seen at the start handles both.
- **The graph may not connect the two ends** (Example 4): return `0`.
- **Count words, not steps.** Example 1 has four steps and answer 5.

## Brute force

Build the graph explicitly: compare every pair of words, letter by letter, and join those that
differ in one position. Then run the BFS. With N words of length L, building the graph is
**O(N² · L)**. A lazier version compares each word with every unreached word only when the BFS
takes it out of the queue. It saves nothing when `endWord` is far away or unreachable, because
then the search takes out nearly every word.

At the largest size (10,000 words), N² is 100 million comparisons. The hidden tests use 7,776
words, all five-letter words over `a` to `f`, and the comparing version takes several seconds.

Trying every ladder with a depth-first search is worse still: the number of paths grows
exponentially, and DFS finds *a* ladder, not the shortest.

## The key insight: generate the neighbors, don't search for them

A neighbor of `cold` differs in one position, so it matches one of four **patterns**: `*old`,
`c*ld`, `co*d` or `col*`. Two words are neighbors exactly when they share a pattern. So before the
search, file every word under each of its L patterns in a dict. A word's neighbors are then the
words in its L buckets, found by L dict lookups instead of N comparisons.

Some of Example 1's buckets (a bucket with one word in it links nothing):

| Pattern | Words | Pattern | Words |
|---|---|---|---|
| `co*d` | cord | `w*rd` | word, ward |
| `c*rd` | cord, card | `wor*` | word, worm |
| `*ord` | cord, word | `*orm` | worm, corm |
| `cor*` | cord, corm | `war*` | ward, warm |
| `*ard` | card, ward | `w*rm` | worm, warm |

`cold` isn't in the list, so it isn't filed anywhere, but its patterns can still be looked up:
`co*d` finds `cord`. The BFS grows one level at a time, each level built from the buckets of the
level before:

```array
label: level 1
values: cold
caption: start: the ladder so far has 1 word
---
label: level 2
values: cord
caption: cold's buckets *old, c*ld, co*d, col*: only co*d holds a word
---
label: level 3
values: word card corm
caption: cord's buckets *ord, c*rd and cor* give three new words
---
label: level 4
values: ward worm
caption: word gives ward and worm; card and corm only find them again
---
label: level 5
values: warm
highlight: 0
caption: ward's bucket war* holds warm, the end: return 5
```

Two refinements make it tight:

- **Mark a word seen when it is found**, before it goes into the next level, so it joins only the
  first level that reaches it. In level 4 above, `ward` is found from `word` and then again from
  `card`; the second time it is skipped.
- **Delete a bucket once it has been expanded.** All of its words are seen by then, so scanning it
  again (from another word with the same pattern) would find nothing new. With the delete, each
  bucket is scanned once in total.

## The solution

```solution
```

**Why it is correct.** It is BFS on the one-letter-change graph, with neighbors looked up rather
than compared: the words in a word's L buckets are exactly the listed words that differ from it in
one position (and the word itself, which is already seen). BFS visits words in order of distance,
and each word is placed on the first level that reaches it, so the first level that contains
`endWord` gives the shortest ladder. The answer counts words: level 1 is `beginWord` alone, so a
word on level k ends a ladder of k words.

What to watch for:

- **Check for `endWord` as it is found**, not when its level is processed. It saves a whole
  level of work, and it handles a `beginWord` that is one change from the end (answer 2).
- **`beginWord` is not filed in the buckets** unless it is in the list, but its patterns are
  still looked up. That is all it needs.
- **`endWord not in wordList`** scans a list, once. Fine here; build a set if you need many
  membership tests.

## Another way: try every letter

Instead of patterns, generate every word one change away, `L · 25` of them, and keep those in a
set of listed words that haven't been reached yet. Removing a word from the set when it is reached
doubles as the `seen` mark. It is simpler to write, and it is the version most people reach first,
but it builds `26 · L` strings per word instead of `L`, so it is about 26 times as much work:
O(N · 26 · L²). At this problem's sizes both are fast, and the hidden tests accept both.

## Going further: search from both ends

In a dense dictionary each level is much bigger than the last: with branching factor b and a
ladder of d steps, one search touches about b^d words. Searching from both ends at once and
stopping when the two frontiers meet touches about 2 · b^(d/2), which is far fewer. Always grow the
smaller frontier:

```python
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        words = set(wordList)
        if endWord not in words:
            return 0
        front, back = {beginWord}, {endWord}
        words -= front | back  # words not reached from either side yet
        length = 1
        while front and back:
            if len(front) > len(back):
                front, back = back, front  # grow the smaller side
            length += 1
            grown = set()
            for word in front:
                for i in range(len(word)):
                    for c in "abcdefghijklmnopqrstuvwxyz":
                        candidate = word[:i] + c + word[i + 1 :]
                        if candidate in back:
                            return length  # the two searches meet
                        if candidate in words:
                            words.remove(candidate)
                            grown.add(candidate)
            front = grown
        return 0
```

`length` counts the words on the ladder as it stands: the levels grown on both sides plus the two
ends. The worst case is the same as the plain BFS, but on large dictionaries it is often many times
faster, and an interviewer may ask for it as a follow-up.

## Complexity

With N words of length L:

- **Time: O(N · L²).** Filing the words makes N · L patterns, each O(L) to build. The BFS builds
  L patterns of length L for each word it takes out, and because every bucket is scanned at most
  once, all the bucket scans together touch at most N · L entries.
- **Space: O(N · L²)** for the dict: N · L pattern keys of L characters each, and N · L entries in
  the buckets. The levels and the seen set add O(N · L).

## Pitfalls and variations

- **Depth-first search.** It finds a ladder, not the shortest one. Shortest paths in unweighted
  graphs mean BFS.
- **Off by one.** The answer counts words: a single step gives 2, and "no ladder" gives 0, not 1.
- **Marking words seen when they leave the queue** instead of when they are found. A word can then
  be queued once per neighbor on the level before it: still correct, but with much more work.
- **Comparing against the whole list** for every word: O(N²), which the time limits reject.
- **Forgetting that `beginWord` may be in the list**, and reaching it again as if it were new.
- **Return every shortest ladder** (Word Ladder II). Run the BFS level by level, recording for
  each word every word on the level before it that reaches it, and stop after the level that
  finds `endWord`. Then walk those parent links back from `endWord` with
  [backtracking](#/algo/learn/patterns/backtracking) to list the ladders.
- **A different alphabet or rule.** [Minimum Genetic Mutation](#/algo/problem/a232_minimum_genetic_mutation)
  is the same search over 8-letter genes made of `A`, `C`, `G` and `T`, counting steps instead of
  words.
- **Changes with different costs**, such as some letters being dearer to change: the edges get
  weights, and BFS gives way to Dijkstra's algorithm with a heap
  ([weighted edges](#/algo/learn/patterns/weighted-edges-dijkstra)).
