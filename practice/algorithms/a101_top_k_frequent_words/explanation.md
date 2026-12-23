## Understand the problem

Two jobs: **count** each word, then **rank** the distinct words by two rules, more uses first and
alphabetical order among equal counts, and return the first `k`. Unlike
[Top K Frequent Elements](#/algo/problem/a14_top_k_frequent_elements), the order of the answer
matters, and so do ties: the tie-break makes the answer unique.

Write n for the number of words, m for the number of distinct words (m ≤ n), and L for the
longest word (at most 10 letters). Example 2 counted:

```grid
rowlabels: word count rank
pear fig kiwi plum
2 2 2 1
3 1 2 4
highlight: 0,1 1,1 2,1
caption: three words tie at 2, so alphabetical order ranks them: fig, kiwi, pear
```

Points to settle before coding:

- "Alphabetical" is plain string comparison: `"a" < "ab" < "b"`. A word comes before any longer
  word it starts. Every mainstream language's string `<` does exactly this.
- `k` is at most the number of distinct words, so there are always enough.
- `["echo", "echo"]` with `k = 1` → `["echo"]`: repeats count, but each word appears in the answer
  once.

## Brute force: sort by count, then by word

```python
from collections import Counter

counts = Counter(words)
return sorted(counts, key=lambda w: (-counts[w], w))[:k]
```

The key `(-count, word)` encodes both rules at once. Python compares tuples left to right, so a
larger count (a smaller `-count`) comes first, and only when counts are equal are the words
compared. Negating the count is how to get "descending" on one part of the key and "ascending" on
the other.

Counting is O(n · L) and the sort O(m log m) comparisons: **O(n · L + m log m · L)**. That's a
fine first answer.

The look-alike to avoid: `sorted(set(words), key=lambda w: (-words.count(w), w))`. It reads the
same, but `words.count(w)` rescans all n words for each of the m distinct words, which is
O(n · m), quadratic when most words are distinct. The large hidden tests reject it.

## The key insight: a heap hands over the best word first

We need only the first `k` of the ranking, and `k` can be much smaller than m. A
[heap](#/algo/learn/data-structures/heaps) gives the smallest item in O(1) and removes it in
O(log m), and building one from m items (`heapify`) is O(m), cheaper than sorting. With
`(-count, word)` tuples, the smallest tuple is the answer's first word. So: heapify all of them,
then pop `k` times. Each pop gives the next word in exactly the answer's order.

Words in counting order: gold, green, blue, red, blue, red, green, red, with `k = 3` (the heap is
shown as its array, root first):

```array
label: heap
values: (-1,gold) (-2,green) (-2,blue) (-3,red)
caption: one (-count, word) tuple per distinct word, in counting order
---
label: heap
values: (-3,red) (-2,green) (-2,blue) (-1,gold)
highlight: 0
caption: after heapify: the smallest tuple, red's, is at the root
---
label: heap
values: (-2,blue) (-2,green) (-1,gold)
highlight: 0
caption: pop red. On the tie at -2, "blue" < "green" puts blue at the root
---
label: heap
values: (-2,green) (-1,gold)
highlight: 0
caption: pop blue, then pop green: k = 3 pops give [red, blue, green]
```

The one-liner `heapq.nsmallest(k, counts, key=lambda w: (-counts[w], w))` does the same job with
a size-k heap inside. See [heaps and top-k](#/algo/learn/patterns/heaps-and-top-k).

## The solution

```solution
```

Why it's correct: the tuple order is the answer's order (count descending, then word ascending),
and a min-heap always pops its smallest remaining tuple. So the pops come out as the first,
second, ..., k-th word of the ranking. No two words share a tuple, since the words differ, so
there is never a tie to break.

## The other heap: keep only k words

The classic follow-up answer keeps a heap of at most `k` entries, the best `k` seen so far, and
pops the weakest whenever it grows to `k + 1`. Its root must be the **weakest** of the `k`: the
lowest count, and among equal counts the word **later** in the alphabet. That flips the tie
order, and it's the trap in this problem. With plain `(count, word)` tuples and `k = 2`:

```array
label: heap
values: (2,blue) (3,red)
caption: k = 2 so far: red (3) and blue (2)
---
label: heap
values: (2,blue) (3,red) (2,green)
highlight: 0
caption: push green: 3 entries. The root is (2, blue), because "blue" < "green"
---
label: heap
values: (2,green) (3,red)
caption: popping the root throws out blue, which should have beaten green
```

Words can't be negated like counts, so the fix is a comparison of your own: an entry with a
`__lt__` that means "weaker than".

```python
import heapq


class Entry:
    def __init__(self, count, word):
        self.count, self.word = count, word

    def __lt__(self, other):  # "weaker than": fewer uses, or as many and later alphabetically
        if self.count != other.count:
            return self.count < other.count
        return self.word > other.word


heap = []
for word, count in counts.items():
    heapq.heappush(heap, Entry(count, word))
    if len(heap) > k:
        heapq.heappop(heap)  # drop the weakest of the k + 1
top = [heapq.heappop(heap).word for _ in range(len(heap))]  # weakest first
return top[::-1]
```

The pops come out weakest first, so the list is reversed at the end. In Java this is a
`PriorityQueue` with a comparator; in C++ a `priority_queue` with a comparator whose "less" means
"stronger". It uses O(k) heap space and suits a stream of words, where you can't hold all m
entries at once.

## Complexity

| Approach | Time | Extra space |
|---|---|---|
| Sort the distinct words | O(n + m log m) | O(m) |
| Heapify all, pop k (the solution) | O(n + m + k log m) | O(m) |
| Size-k min-heap | O(n + m log k) | O(m) for the counts, O(k) for the heap |

Each comparison or hash also costs up to O(L), at most 10 letters here. Counting dominates when
words repeat a lot; otherwise the heap work does. The solution is **O(n + k log m)** time, which
fits inside the follow-up's O(n log k) (k log m ≤ m log k whenever 3 ≤ k ≤ m), and **O(m)** extra
space for the counts and the heap.

## Pitfalls and variations

- **`words.count(w)` inside the sort key**: O(n · m), hidden in one line.
- **A size-k min-heap with `(count, word)` tuples** keeps the alphabetically *later* word on a
  tie (see above). Flip the word comparison inside the heap.
- **Forgetting to reverse** the size-k heap's output, which lists the weakest word first.
- **Java's `Integer` objects.** `counts.get(a) != counts.get(b)` compares references, and it's
  only right for counts up to 127 (the cached ones). Compare with `.equals`, `Integer.compare`,
  or unbox to `int` first.
- **Returning any order.** The comparison here is exact, so `["blue", "red"]` for Example 1 fails.
- **Bucket sort** also works: bucket the words by count (counts run from 1 to n), then walk the
  buckets from high to low, sorting each bucket alphabetically (or storing each bucket in a
  [trie](#/algo/learn/data-structures/tries) and walking it in order) until `k` words are taken.
- **Top k over a huge stream** (search queries, hashtags): exact counts may not fit in memory.
  Keep approximate counts in a count-min sketch and a size-k heap of the current heavy hitters,
  or count per shard and merge the shards' top lists.
