## Understand the problem

Each turn removes the two heaviest stones and maybe puts one stone back, so the pile shrinks by one
or two stones per turn and the game always ends. There is nothing to choose: the rules fix every
move, so the task is to simulate them efficiently.

| `stones` | Answer | Why |
|---|---|---|
| `[9]` | 9 | one stone: no turn happens |
| `[6, 6]` | 0 | equal stones destroy each other |
| `[5, 5, 5]` | 5 | two 5s vanish, one is left |
| `[1, 1000]` | 999 | the heavier one survives, lighter by 1 |
| `[10, 4, 4, 2]` | 0 | 10 and 4 leave 6, 6 and 4 leave 2, then 2 and 2 vanish |

The last stone is usually what is left of earlier smashes (in Example 1 it is the remainder of 2
and 1), not an untouched stone from the input.

## Brute force

Follow the rules literally: find the two heaviest stones, remove them, append the difference.

```python
def last_stone_weight(stones):
    stones = stones[:]
    while len(stones) > 1:
        y = max(stones)
        stones.remove(y)
        x = max(stones)
        stones.remove(x)
        if y != x:
            stones.append(y - x)
    return stones[0] if stones else 0
```

Each `max` and `remove` scans the list, so a turn costs O(n), and there are up to n - 1 turns:
**O(n²)**.

Sorting the pile every turn and popping the two largest off the end is the other common first
answer. A sort is O(n log n), so on paper this is O(n² log n). In practice Python's sort (Timsort)
notices that the list is already sorted except for one new stone at the end and finishes in about
O(n), so it is O(n²) like the scans, only faster. Either way each turn does O(n) work to move one
stone: with 30,000 stones that is a few hundred million steps, and the large tests reject both.

## The key insight: a max-heap

Every turn needs the same two operations: **remove the largest** stone (twice) and **insert** a
new one. A [max-heap](#/algo/learn/data-structures/heaps) does both in O(log n), and building it
from the starting pile takes O(n) with `heapify`.

Python's `heapq` only offers a min-heap, so store each weight negated: the smallest stored value,
`heap[0]`, is minus the heaviest stone. Here is Example 1, drawn with the real (positive) weights.
The heaviest stone is always at the root:

```tree
values: 8 5 4 1 3
highlight: 8 5
caption: heapify [3, 8, 4, 1, 5]: pop 8, then 5, and push back 8 - 5 = 3
---
values: 4 3 1 3
highlight: 4 3
caption: pop 4 and a 3, push back 1
---
values: 3 1 1
highlight: 3 1
caption: pop 3 and a 1, push back 2
---
values: 2 1
highlight: 2 1
caption: pop 2 and 1, push back 1
---
values: 1
caption: one stone left: return 1
```

```mermaid
flowchart TD
  A["heap = all stones, negated<br/>heapify: O(n)"] --> B{"more than one stone?"}
  B -->|yes| C["y = pop, x = pop<br/>the two heaviest"]:::accent
  C --> D{"y heavier than x?"}
  D -->|yes| E["push y - x"]:::good
  D -->|no| B
  E --> B
  B -->|no| F["return the last stone, or 0"]:::good
```

## The solution

```solution
```

Why it works: the heap always holds exactly the stones in the pile, and popping twice from it
gives the two heaviest, so each loop iteration is one turn of the game, played by the rules.

Things to watch:

- **The signs.** The heap stores `-weight`, so negate on the way out (`y = -heappop(heap)`) and
  on the way in (`heappush(heap, -(y - x))`). Pushing `y - x` without the minus makes a light
  stone look like the heaviest one.
- **Which stone is which.** The first pop is the heavier stone `y`, so the difference `y - x` is
  never negative.
- **Equal stones push nothing.** Pushing a stone of weight 0 happens to give the same answer
  (smashing `x` with 0 leaves `x`), but it is a stone that doesn't exist and costs an extra turn.
- **The empty pile.** Two equal stones can be the last pair, so the loop can end with an empty
  heap: return 0 then, instead of reading `heap[0]`.

## Complexity

- **Time: O(n log n).** `heapify` is O(n). Each turn does two pops and at most one push, each
  O(log n), and there are at most n - 1 turns because each turn removes at least one stone.
- **Space: O(n)** for the heap of negated weights. The input list isn't modified; to save that
  copy you could negate `stones` in place and heapify it, if changing the input is allowed.

| Approach | Time | Notes |
|---|---|---|
| Scan for the two heaviest | O(n²) | `max` and `remove` each walk the list |
| Re-sort every turn | O(n² log n), about O(n²) with Timsort | still O(n) per turn |
| Max-heap | O(n log n) | the answer to give |

## Pitfalls and variations

- **Using `heapq` as if it were a max-heap.** Popping without negating smashes the two
  *lightest* stones.
- **Bucket counting.** Weights are at most 1,000, so you can keep `count[w]` for each weight and
  walk down from the heaviest. Each turn then costs O(W) for the largest weight W in the worst
  case, which is worth it when n is huge and W small. Mention it as a follow-up; the heap is the
  general answer.
- **Choosing which two stones to smash** (any two, to make the last stone as light as possible) is
  a different problem, Last Stone Weight II. It becomes splitting the stones into two groups with
  sums as close as possible, a [knapsack](#/algo/learn/dynamic-programming/knapsack-and-coin-problems)
  DP.
- **The same "pop the best, push back the remainder" loop** appears in Huffman coding (pop the two
  smallest, push their sum), merging ropes or files at minimum cost, and in
  [Task Scheduler](#/algo/problem/a199_task_scheduler), which pops the most frequent tasks and
  pushes them back with one fewer to run.

See [heaps and top-k](#/algo/learn/patterns/heaps-and-top-k) for `heapq` mechanics, including the
negation trick.
