## Understand the problem

Strip away the board and this is a graph question. Each square is a node. From square `s` a move
leads to `s + 1`, ..., `s + 6` (never past `n²`), except that a move landing on a ladder or snake
leads to where it goes. Every move costs one, and we want the fewest moves from square 1 to square
`n²`: the shortest path in an unweighted [graph](#/algo/learn/data-structures/graphs).

The board is just an awkward encoding of that graph. Square `s` sits in row `(s - 1) // n` counted
from the **bottom**, and at offset `(s - 1) % n` along it, counted from the left on even rows (from
the bottom) and from the right on odd ones. Rather than convert every time, read the board once
into a flat list `jump` indexed by square number. On Example 1:

```grid
16 15 14 13
9 10 11 12
8 7 6 5
1 2 3 4
highlight: 3,2 0,1
caption: Example 1: square 3 holds a ladder to 14, square 15 a snake to 6
```

```array
label: jump
values: _ -1 -1 14 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 6 -1
highlight: 3 15
caption: the same board, indexed by square number (index 0 unused)
```

Rules that change the answer, worth repeating back to the interviewer:

- **One jump per move.** In Example 2, the ladder from 2 ends at the foot of the ladder at 12, and
  you stay at 12. A ladder can also end on a snake's head without sliding down.
- **You rest where a jump ends**, never on its start. A square with a ladder at its foot can only
  be passed through.
- **Snakes make cycles**: square 15 in Example 1 leads back to 6, from which 15 can be reached
  again.
- **No overshooting**: from square `n² - 2` only rolls of 1 and 2 are allowed.
- **It may be impossible** (Example 3): six snakes in a row form a wall no roll can jump over.

## Brute force

Try every sequence of rolls: all 6 sequences of one move, all 36 of two moves, and so on, until a
sequence reaches the end. After k moves there are 6^k sequences. An empty 20 x 20 board needs 67
moves, so this never finishes. A BFS that forgets to mark visited squares does exactly the same
work: its queue holds every sequence, not every square.

Two shortcuts are tempting, and both are wrong:

- **Memoized DFS**, "fewest moves from `s` = 1 + the fewest from any square one move on". A snake
  makes the recursion come back to a square whose answer is still being computed, and whatever
  placeholder you return there corrupts the memo.
- **Greedy**, "always take the move that gets furthest". In the hidden test "climbing the biggest
  ladder first is not fastest", the ladder from 2 to 12 looks best, but rolling 6 to square 7 and
  then landing on the ladder at 8 that goes straight to 25 is faster.

## The key insight: BFS finds the fewest moves

Since every move costs the same, [breadth-first search](#/algo/learn/patterns/bfs-by-levels-and-shortest-paths)
from square 1 visits squares in order of how many moves they need: first square 1 (0 moves), then
every square one move away, then every square two moves away. The first time a square is reached is
its fewest moves, so each square is processed once, and the search stops as soon as it reaches
`n²`. Snakes are harmless: a snake back to a square already reached just finds it marked.

Example 1, with the fewest moves written in each square once found (`^` is a ladder's foot and `v`
a snake's head; you never rest on either):

```grid
_ v _ _
_ _ _ _
_ _ _ _
0 _ ^ _
caption: start: square 1 needs 0 moves
---
_ v 1 _
_ _ _ _
_ 1 1 1
0 1 ^ 1
highlight: 0,2 2,1 2,2 2,3 3,1 3,3
caption: move 1 reaches 2, 4, 5, 6, 7, and 14 by the ladder from 3
---
2 v 1 _
_ _ _ _
2 1 1 1
0 1 ^ 1
highlight: 0,0 2,0
caption: move 2: square 2 reaches 8, and square 14 reaches 16. Answer 2
```

From 14, a roll of 1 lands on the snake to 6, which already has a move count, so it is skipped.

## The solution

```solution
```

**Why it is correct.** It is BFS on the graph described above. Each square enters the queue once,
with the fewest moves that leave you resting on it, and BFS processes squares in increasing move
count, so the move count recorded when square `n²` is first reached is the minimum. If the queue
empties first, no sequence of moves reaches the end.

What to watch for:

- **Look up the jump once.** `rest = jump[landing]` and stop there; looking up `jump[rest]` again
  would follow two ladders in one move (Example 2 would wrongly give 1).
- **Mark the square you rest on**, the end of the jump. Then a snake's head or a ladder's foot is
  never stored as a place you stand.
- **The bottom row runs left to right, whatever `n` is.** Working out the direction from the top
  row instead gets every row backwards when `n` is even.
- **Stop the rolls at `n²`.** `break` as soon as `square + roll` passes the last square.

## Complexity

With `n²` squares:

- **Time: O(n²).** Flattening reads every cell once. Each square enters the queue at most once,
  and each tries 6 rolls.
- **Space: O(n²)** for `jump`, `moves` and the queue.

The board has at most 400 squares, so the interviewer isn't looking for speed tricks, only for
recognizing BFS, converting square numbers correctly, and getting the one-jump rule right.

## Pitfalls and variations

- **Converting coordinates by hand** inside the search, instead of flattening once, invites
  off-by-one errors in the zigzag. If you do convert, here is the mapping:

```python
def cell(square: int, n: int) -> tuple[int, int]:
    """(row, column) of a square on an n x n board, row 0 at the top."""
    row_from_bottom, offset = divmod(square - 1, n)
    column = offset if row_from_bottom % 2 == 0 else n - 1 - offset
    return n - 1 - row_from_bottom, column
```

- **Forgetting the visited mark** turns BFS into the exponential search above.
- **Checking for the end only when a square leaves the queue** is still correct, just a level of
  work later. Checking when it is found returns sooner.
- **Return the moves themselves.** Store, for each square, the square it was reached from, and walk
  back from `n²`.
- **With a real die**, the question becomes the *expected* number of moves. That is a system of
  equations, one per square (`E[s] = 1 + (E[next1] + ... + E[next6]) / 6`), solved directly or by
  iterating until the values settle; snakes again rule out a single backwards pass.
- **Bounce-back rules** (overshooting the end moves you back) only change which squares a roll
  leads to: build the edges differently and run the same BFS.
- The same "fewest steps, each step costs one" search runs on grids in
  [Shortest Path in Binary Matrix](#/algo/problem/a35_shortest_path_in_binary_matrix), and on words
  in [Word Ladder](#/algo/problem/a229_word_ladder).
