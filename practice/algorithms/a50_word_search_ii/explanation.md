## Understand the problem

The rules for one word are those of [Word Search](#/algo/problem/a48_word_search): step up, down,
left or right, and never use a cell twice in the same walk. Now there are up to 10,000 words, and
we return all those that are on the board.

Things to settle before coding:

- **Words don't compete for cells.** Each word is judged by itself, so `LINE` and `LINEAR` may
  use the same L.
- **A word may be the beginning of another.** Finding `LINE` must not end the walk that goes on
  to `LINEAR`.
- **A word is reported once**, however many walks spell it.

## Brute force: search for each word separately

Run Word Search once per word. With `W` words of up to `L` letters on an `m x n` board that is
**O(W · m · n · 3^L)** at worst.

What makes it slow in practice is repetition. `LINE`, `LINEAR` and `LINEN` all start by finding
the same L, I, N and E, and each search does it from the beginning. In the largest hidden tests,
4,000 words begin with `AAAA` on a board made mostly of A's. One search takes about 12,000 calls,
nearly all of them spent on those four A's, so 4,000 searches take about 48 million.

## The key insight: search for all the words at once

Turn the loops inside out. Instead of asking, for each word, "where on the board is it?", walk
the board and ask at each step, "**does any word begin like this?**"

That's the question a [trie](#/algo/learn/data-structures/tries) answers. Each node stands for a
beginning, words that begin alike share nodes, and moving on by one letter is one lookup. Here is
the trie for Example 1. The green nodes end a word:

```mermaid
flowchart TD
  T(("top")) -->|S| S["S"]
  S -->|T| ST["ST"]
  ST -->|A| STA["STA"]
  STA -->|R| STAR["STAR"]:::good
  T -->|L| L["L"]
  L -->|I| LI["LI"]
  LI -->|N| LIN["LIN"]
  LIN -->|E| LINE["LINE"]:::good
  LINE -->|A| LINEA["LINEA"]
  LINEA -->|R| LINEAR["LINEAR"]:::good
  LINE -->|N| LINEN["LINEN"]:::good
```

Now make the two walks together. The [backtracking](#/algo/learn/patterns/backtracking) on the
board stays as it was: mark the cell, try the four neighbours, put the cell back. What changes is
the test for going on. In place of "is this the next letter of the word?" it is "does the trie
node have a child for this letter?"

```grid
S T A R
O N E K
L I P S
highlight: 2,0 2,1
path: 2,0 2,1
caption: at "LI" the only child is N: of N, P and L, only N is tried
---
S T A R
O N E K
L I P S
highlight: 2,0 2,1 1,1 1,2
path: 2,0 2,1 1,1 1,2
caption: at "LINE" a word ends: record it, but don't stop
---
S T A R
O N E K
L I P S
highlight: 2,0 2,1 1,1 1,2 0,2 0,3
path: 2,0 2,1 1,1 1,2 0,2 0,3
caption: "LINE" has children A and N. The A leads to LINEAR
```

At `LINE` the trie also allows an N. The only N beside that E is the one the walk came through,
which is marked, so `LINEN` isn't found.

One walk now does the work of every word that shares the beginning. And a walk that no word
follows ends at once, for all of the words together.

Keep the **whole word** on the node where it ends, not only a flag. Then reaching the node gives
the word, with no need to rebuild it from the walk.

## Remove the words you have found

Two problems remain. The same word can be reached by several walks, and a part of the trie whose
words are all found keeps sending walks down paths that can bring nothing new.

Both have the same cure, which is to shrink the trie as words are found:

1. When a node's word is found, clear it. Later walks through the node don't report it again.
2. When stepping back from a node that has **no children left**, delete it from its parent. Its
   own word has just been cleared, so there's nothing below to look for. The parent is checked in
   the same way when the walk steps back from it, so an exhausted branch disappears from the
   bottom up.

This is the trie of Example 1 after the walk that finds `LINEAR`. `STAR` was found earlier, and
its whole branch went. `LINE` has been cleared but its node stays, because `LINEN` is still below
it:

```mermaid
flowchart TD
  T(("top")) -->|L| L["L"]
  L -->|I| LI["LI"]
  LI -->|N| LIN["LIN"]
  LIN -->|E| LINE["LINE<br/>(cleared)"]:::muted
  LINE -->|N| LINEN["LINEN"]:::good
```

The S in the bottom right corner is reached after this, and isn't explored at all: the top has no
child S any more.

On this board that saves a few steps. On the hidden test with the words `A`, `AA` and so on up to
twelve A's, it decides whether the solution passes:

| Version | Calls to explore the board |
|---|---|
| one search per word | about 48 million |
| trie, found words kept | 1,485,535 |
| trie, found words removed | 3,869 |

Without the removal, every walk of up to twelve A's is made, from every cell, for words that were
all found within the first few steps.

## The solution

```solution
```

Details that matter:

- **Deleting is safe while the walks are running.** The calls in progress stand on the nodes from
  the top to here, one per letter. A call deletes only its own node, when it is finished, and the
  loop of the call above looks children up by letter each time instead of iterating over them.
- **`"#"` needs no test of its own.** It's never a key in `children`, so the check for a child
  also refuses the cells in use.
- **Check for the word before exploring further**, and don't return after finding it: longer
  words may go on from here.

## Complexity

With an `m x n` board, words of up to `L` letters, and `K` letters in all the words together:

- **Time: O(K + m · n · 3^L)** at worst. Building the trie takes one step per letter. The search
  starts at `m · n` cells and goes on in at most three directions after the first step, to a depth
  of `L`. The number of words isn't in the second term: with more words, more walks stay alive,
  but no walk is made twice for two words.
- **Space: O(K)** for the trie, plus O(L) for the call stack.

The bound is loose. A walk goes on only while it matches some word, so on a board with varied
letters the search is close to the `m · n` starts plus the letters actually matched.

## Pitfalls and variations

- **Stopping at the end of a word.** Returning after `LINE` misses `LINEAR`.
- **Collecting results in a list without clearing the word**: `ON` in Example 2 would come back
  four times. A set hides that, but the walks are still repeated.
- **Deleting a node that still has children**, or before its loop has finished: words that go on
  from a found word are lost.
- **Building the prefix as a string** and asking `any(w.startswith(prefix) for w in words)` at
  each step. That is a scan of all the words per step, which is what the trie avoids. A set of all
  the prefixes does work, at O(L) per step to build and hash each one, but is awkward to shrink.
- **Few words, or one.** Then the trie isn't worth it, and Word Search with its two quick checks
  (enough of every letter, start from the rarer end) is simpler. The first check helps here too:
  leave out of the trie any word that needs more of a letter than the board has.
- **Follow-up: the same words on many boards.** Build the trie once. The search consumes it, so
  copy it for each board, or record what was cleared and deleted and put it back afterwards.
- **Follow-up: a word game**, with diagonal steps or a score per word: add four neighbours, or
  keep the score on the node beside the word.
