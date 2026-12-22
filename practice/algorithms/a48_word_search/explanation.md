## Understand the problem

The board is a graph: each cell is a node joined to the cells above, below, left and right of it.
We need a walk whose letters spell the word and that visits no cell twice.

Cases worth checking by hand on the board of the examples:

| `word` | Answer | Why |
|---|---|---|
| `"CANES"` | `True` | each letter touches the next |
| `"ERE"` | `False` | it needs two different E's beside the R, and there's one |
| `"TEA"` | `False` | the letters touch only diagonally |
| `"CODEBUSTRA"` | `True` | a walk can bend as often as it likes: this one goes round the edge |

And in general: a one-letter word only needs that letter on the board, and a word with more
letters than the board has cells can't be there.

## Brute force: walk every path, then compare

From every cell, walk every path of `len(word)` cells and compare the letters at the end. After
the first step there are at most three ways to go on (the fourth goes back), so a start has up to
4 × 3 × 3 × ... paths. An 8 x 8 board has 1,575,976 paths of 12 cells, and each extra letter more
than doubles that.

Almost all of that work is wasted. If the word starts with C and the path starts on a T, nothing
that follows can help.

## The key insight: check each letter before going on

Compare as you walk. Step onto a cell only while the letters still match the start of the word,
so a wrong letter ends that walk and **every longer walk that begins with it**. This is
[pruning](#/algo/learn/patterns/pruning). On a board with varied letters, very few cells match
the next letter, and most walks end at their first or second cell.

That gives a recursive helper: `search(r, c, k)` says whether `word[k:]` can be spelled by a walk
that starts at `(r, c)`.

```mermaid
flowchart TD
  S["search(r, c, k)"] --> L{"board[r][c]<br/>== word[k]?"}
  L -->|no| F["return False"]:::bad
  L -->|yes| E{"last letter?"}
  E -->|yes| T["return True"]:::good
  E -->|no| M["mark the cell with #"]
  M --> N["search the four neighbours<br/>for word[k + 1:]"]
  N --> U["put the letter back"]
  U --> R["return whether<br/>one of them worked"]
```

## Why the mark has to come off again

The walk must not reuse a cell, so mark the cells it is on. In an ordinary
[graph traversal](#/algo/learn/patterns/graph-traversal), a visited cell stays visited, because
arriving there a second time can't tell us anything new. Here it can. Whether a cell is useful
depends on **how we got there**: which letter we are up to, and which cells are already taken.

Take this board and the word `"BEEEF"`. The neighbours are tried in the order down, up, right,
left:

```grid
B E
E E
F X
highlight: 0,0 1,0 1,1 0,1
path: 0,0 1,0 1,1 0,1
caption: B, E, E, E: stuck, there is no F beside this E
---
B E
E E
F X
highlight: 0,0
caption: walk back, putting each E back: only the B is in use
---
B E
E E
F X
highlight: 0,0 0,1 1,1 1,0 2,0
path: 0,0 0,1 1,1 1,0 2,0
caption: go right first: the same three E's in the other order reach F
```

The successful walk uses exactly the cells the failed walk gave up on. If the marks had stayed,
the search would have answered `False`.

So a mark means "on the current walk", not "seen before". It goes on when we step onto the cell
and comes off when we step back. That's [backtracking](#/algo/learn/patterns/backtracking):
choose, explore, un-choose.

Writing `"#"` into the board is a cheap way to mark: a `"#"` is never equal to the next letter,
so one comparison rejects both wrong letters and used cells. If the board must not be touched,
keep a set of `(r, c)` cells instead: add on the way in, remove on the way out.

## The solution

```solution
```

Details that matter:

- **The letter is checked first**, before the end of the word. The check on `k` can then rely on
  this letter matching.
- **`k == len(word) - 1`, not `k == len(word)`.** The bounds are checked before each call, so on a
  board of one cell there is no call for "one past the last letter", and a solution that waits
  for it misses the word `"Q"` on the board `[["Q"]]`.
- **The letter goes back before returning**, also after a success. `return True` from inside the
  loop would leave `"#"` in the caller's board.

## Complexity

With `m x n` cells and a word of `L` letters:

- **Time: O(m · n · 3^L)** at worst. There are `m · n` starts, and each step after the first has
  at most three ways to go on. The worst case needs a board where nearly everything matches, such
  as all A's and the word `"AAAAAAAB"`. With varied letters it's close to O(m · n).
- **Space: O(L)** for the call stack. The marks use the board itself.

Can a memo help, as in dynamic programming? No: the result of `search(r, c, k)` also depends on
which cells are taken, so the memo key would have to include the whole walk, and nearly every key
would be different.

## Pruning further

An interviewer who asks "can you make it faster?" usually wants these two checks, made once
before the search:

```python
count = Counter(letter for row in board for letter in row)
if any(count[letter] < need for letter, need in Counter(word).items()):
    return False  # the board doesn't have enough of some letter
if count[word[0]] > count[word[-1]]:
    word = word[::-1]  # the reversed word uses the same cells: start from the rarer end
```

The second one looks like a trick, but it does a lot. On a 6 x 6 board of A's with a B in two
opposite corners, the word `"AAAAAAAABB"` takes 112,360 calls to reject. Reversed, there are two
cells to start from, neither has a B beside it, and 40 calls are enough. The worst case is still
exponential.

## Pitfalls and variations

- **Not restoring the cell**, or restoring it only when the search fails.
- **One `visited` set for the whole board** that is never undone: `False` on the `"BEEEF"` board.
- **Indexing before checking the bounds.** In Python, `board[r][-1]` is the last column, so the
  walk wraps round the edge without an error. In Java and C++ it's out of bounds.
- **Marking a cell after exploring its neighbours**: the walk can step straight back, and `"ERE"`
  comes out `True`.
- **Follow-up: return the path.** Keep a list of cells, append when marking, pop when unmarking.
- **Follow-up: diagonal steps too.** Add four more neighbours. Nothing else changes.
- **Follow-up: thousands of words on the same board.** Running this search once per word repeats
  the walks that the words have in common. A
  [trie](#/algo/learn/data-structures/tries) searches for them all at once:
  [Word Search II](#/algo/problem/a50_word_search_ii).
