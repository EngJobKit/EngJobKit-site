## Understand the problem

`pop()` must find the value with the most copies in the stack, break ties by which value has a
copy nearest the top, and remove that copy. Here is Example 1, with the stack written bottom to
top:

| Call | Stack afterwards | Copies afterwards | Returns | Why |
|---|---|---|---|---|
| six pushes | 4 9 4 6 9 4 | 4: 3, 9: 2, 6: 1 | | |
| `pop()` | 4 9 4 6 9 | 4: 2, 9: 2, 6: 1 | 4 | three copies, the most |
| `pop()` | 4 9 4 6 | 4: 2, 9: 1, 6: 1 | 9 | ties with 4, and its top copy is higher |
| `pop()` | 4 9 6 | all 1 | 4 | the only value with two copies |
| `pop()` | 4 9 | all 1 | 6 | everything ties, so the top |

Cases to keep in mind:

- **All values different**: every frequency is 1, and the class behaves as an ordinary stack.
- **All values the same**: every pop returns that value.
- **Frequencies go down.** Only the copies still in the stack count, so after a pop a value can
  lose a tie it used to win (Example 2).
- **The most frequent value buried at the bottom** under many others must still come out first.

## Brute force

Keep the stack as a list, and on every pop count the values, then scan down from the top:

```python
def pop(self) -> int:
    counts = Counter(self.stack)
    top = max(counts.values())
    for i in range(len(self.stack) - 1, -1, -1):  # from the top down
        if counts[self.stack[i]] == top:
            return self.stack.pop(i)
```

Each pop is **O(n)**. Keeping the counts up to date in a dictionary, instead of recounting, saves
the `Counter` but not the scan: the copy to remove can be anywhere, and removing it from the
middle of a list shifts everything above it.

The timed hidden test puts 2,000 copies of one value under 2,000 other values and then pops 2,000
times. The buried value stays the most frequent all along, so every pop scans past the 2,000
values on top: about 4 million steps, around a fifth of a second even with the counts kept up to
date.

## A better answer: a heap

Give every push an increasing number, and push `(frequency after this push, push number, value)`
onto a max-heap. The top entry has the highest frequency and, among ties, the latest push. Pop it,
and lower that value's count.

This works because a value with `c` copies has exactly one entry for each frequency from 1 to `c`,
and the entry with frequency `c` belongs to its highest copy. Popping that entry leaves the value
with its `c - 1` entry, which belongs to its new highest copy. Push and pop are **O(log n)**, a
good answer, and the interviewer's next question is whether you can do it in O(1).

## The key insight: a stack for each frequency

The heap sorts by two keys, but both change in a very simple way. A value's frequency only moves
up or down by one. And among the values with the same frequency, the order that matters is the
order in which they reached it, which is just a stack.

So keep:

- `freq`: each value's number of copies in the stack,
- `groups[f]`: a stack of the values that have reached frequency `f`, in the order they got
  there,
- `top_freq`: the highest frequency.

A push of a value that now has `f` copies appends it to `groups[f]`. Its earlier copies stay in
`groups[1]` to `groups[f - 1]`, so a value with three copies appears in three groups, once for
each copy. A pop takes the top of `groups[top_freq]`.

Here are the groups through Example 1. Each row is one frequency's stack, bottom on the left, and
the highlighted cell is what the next pop takes:

```grid
rowlabels: f3 f2 f1
4 . .
4 9 .
4 9 6
highlight: 0,0
caption: after six pushes: 4 reached 3 copies, 4 and 9 reached 2, all three reached 1
---
rowlabels: f3 f2 f1
. . .
4 9 .
4 9 6
highlight: 1,1
caption: pop() returned 4; group 3 is empty, so the top frequency drops to 2
---
rowlabels: f3 f2 f1
. . .
4 . .
4 9 6
highlight: 1,0
caption: pop() returned 9, the value that reached 2 copies last
---
rowlabels: f3 f2 f1
. . .
. . .
4 9 6
highlight: 2,2
caption: pop() returned 4; group 2 is empty, so the top frequency drops to 1
---
rowlabels: f3 f2 f1
. . .
. . .
4 9 .
highlight: 2,1
caption: pop() returned 6, the top of the stack
```

Nothing ever moves between groups. When 4 is popped from group 3, its other two copies are
already in groups 1 and 2, at the positions that record when it got its first and second copies.

## The solution

```solution
```

**Why it's correct.** A value with `c` copies has one entry in each of `groups[1]` to `groups[c]`,
and its entry in `groups[c]` was added when its topmost copy was pushed. So the values in
`groups[top_freq]` are exactly the most frequent ones, and the one whose topmost copy was pushed
last, the one nearest the top of the real stack, is that group's top. After the pop the value has
`c - 1` copies, its topmost copy is the one that added its entry to `groups[c - 1]`, and that
entry is still where it should be.

**Why `top_freq` only ever drops by one.** If `groups[top_freq]` becomes empty, the value just
popped still has `top_freq - 1` copies, so `groups[top_freq - 1]` holds it and isn't empty. When
`top_freq` was 1, the stack is now empty and `top_freq` becomes 0, ready for the next push.

What to watch for:

- **Don't remove the value from the lower groups.** Its other copies are still in the stack.
- **Don't recompute the highest frequency** with `max(freq.values())`: that is O(number of
  values) per pop.
- **Break ties by recency, not by value.** The smaller or larger value has nothing to do with it.

## Complexity

| Method | Time | Extra space |
|---|---|---|
| `FreqStack()` | O(1) | O(1) |
| `push(val)` | O(1) | one group entry |
| `pop()` | O(1) | frees one entry |

Every copy in the stack has exactly one entry in one group, so the groups take **O(n)** space for
`n` copies, plus O(d) for the counts of `d` distinct values. Compared with the other designs:

| Design | `push` | `pop` |
|---|---|---|
| list, scanned on every pop | O(1) | O(n) |
| heap of (frequency, push number) | O(log n) | O(log n) |
| a stack per frequency | O(1) | O(1) |

## Pitfalls and variations

- **Counting pushes instead of copies.** Forgetting to lower the count on a pop makes a value look
  more frequent than it is.
- **Moving a popped value down to the next group.** It is already there, at the right position;
  appending it again duplicates it and puts it in the wrong order.
- **A single stack plus counts.** It answers "which frequency?" but not "which value, nearest the
  top?", and that second question is the whole difficulty.
- **Follow-up: `peek()`.** Return the top of `groups[top_freq]` without removing it.
- **Follow-up: an LFU cache.** A least-frequently-used cache evicts the key used least often,
  oldest first among ties. It uses the same idea of a bucket per frequency, each an ordered list of
  keys (a doubly linked list, so a key can leave the middle of a bucket when it is used again),
  with a pointer to the lowest non-empty frequency. Every operation is O(1).

The groups are plain [stacks](#/algo/learn/data-structures/stacks-and-queues) indexed by a
[hash map](#/algo/learn/data-structures/hash-maps-and-sets), and the heap version is a
[top-k heap](#/algo/learn/patterns/heaps-and-top-k) with a recency tie-breaker.
