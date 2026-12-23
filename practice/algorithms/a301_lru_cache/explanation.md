## Understand the problem

The cache has two jobs. It must find a key's value fast, and it must know, at every moment, which
key was used least recently. Example 1, with the keys listed least recent first:

| Call | Keys afterwards | Returns |
|---|---|---|
| `put(5, 50)`, `put(8, 80)` | 5 8 | |
| `get(5)` | 8 5 | 50 |
| `put(3, 30)` | 5 3 (8 evicted) | |
| `get(8)` | 5 3 | -1 |
| `get(3)` | 5 3 | 30 |
| `put(9, 90)` | 3 9 (5 evicted) | |

Cases worth saying out loud:

- **`put` on a key already present** replaces the value and refreshes the key, and evicts nothing
  (Example 2).
- **A `get` that misses** changes nothing.
- **Capacity 1**: every new key evicts the previous one (Example 3).
- **Values can be 0.** Values are never negative, so -1 can only mean "missing".

## Brute force: a list of keys in order of use

Keep the values in a dict and the keys in a list, least recent first:

```python
def get(self, key: int) -> int:
    if key not in self.values:
        return -1
    self.order.remove(key)  # O(n): find it, then shift everything after it
    self.order.append(key)
    return self.values[key]
```

`put` does the same, and evicts with `self.order.pop(0)`, also O(n). Another first try stamps each
key with the time of its last use, which makes `get` O(1), but then each eviction has to scan
every stamp to find the oldest: O(capacity) per `put` once the cache is full.

## The key insight: a hash map pointing into a doubly linked list

Look at what the order needs on each call: move one key, from wherever it is, to the "most
recent" end, and remove the key at the "least recent" end. A
[doubly linked list](#/algo/learn/data-structures/linked-lists) does both in O(1): a node that
knows its previous and next neighbours can be unlinked by joining them together. What a linked
list can't do is find a key, but the hash map can. So the map stores each key's **node**, not
its value:

```mermaid
flowchart LR
  subgraph map [Hash map]
    direction TB
    K5["key 5"]
    K8["key 8"]
  end
  H([head]) <--> N8["8: 80"] <--> N5["5: 50"] <--> T([tail])
  K8 -.-> N8
  K5 -.-> N5
  class H,T muted
```

`head` and `tail` are dummy nodes (sentinels) that are never removed. Every real node always has
a node on each side, so unlinking and appending never need to check for the ends of the list.
The least recently used node is always `head.next`, and the most recent is `tail.prev`.

Example 1 on the list:

```linkedlist
values: head 5:50 8:80 tail
dim: 0 3
null: false
caption: put(5, 50), put(8, 80): each new node goes in just before tail
---
values: head 8:80 5:50 tail
dim: 0 3
highlight: 2
null: false
caption: get(5): the map finds 5's node; unlink it and append it before tail
---
values: head 5:50 3:30 tail
dim: 0 3
highlight: 2
null: false
caption: put(3, 30): full, so evict head.next (8), then append 3
---
values: head 3:30 9:90 tail
dim: 0 3
highlight: 2
null: false
caption: get(3) moves 3 to the end; put(9, 90) evicts 5 and appends 9
```

## The solution

```solution
```

**Why it works.** The list always holds the cached entries in order of use, least recent next to
`head`: every use moves an entry next to `tail`, and nothing else reorders them. So `head.next`
is exactly the entry to evict. The map always holds the same keys as the list, because each
insert and each eviction updates both.

**What to watch for.** Each node stores its key as well as its value: an eviction starts from the
node (`head.next`) and needs the key to delete it from the map. On an update, change the value
in place and move the node; don't evict anything.

## Complexity

| Method | Time | Why |
|---|---|---|
| `get` | O(1) average | a hash lookup, then unlink and append: a few pointer changes |
| `put` | O(1) average | a hash lookup, at most one eviction, one append |

"Average" is the hash map's; the list operations are O(1) in the worst case. **Space:
O(capacity)**: one map entry and one node per cached key.

## Pitfalls and variations

- **Forgetting the key in the node.** Then eviction can unlink the node but can't remove it from
  the map, and the map grows past the capacity.
- **Evicting on an update.** `put` on a key that's present must not evict, even when the cache is
  full (Example 2).
- **Unlinking without sentinels.** Then removing the first or last node needs special cases, and
  they're the usual source of bugs under time pressure.
- **What the tests can catch.** The hidden tests reject the scan for the oldest stamp. The list of
  keys with `list.remove` is O(n) per call as well, but its scan runs in C, and at these sizes no
  time limit catches it reliably. An interviewer will.

**The library shortcut.** Python's `collections.OrderedDict` is a hash map with a linked list
inside: `move_to_end(key)` on every use and `popitem(last=False)` to evict give an LRU cache in a
few lines. Java's `LinkedHashMap` with access order and `removeEldestEntry` does the same. Many
interviewers accept it as a first answer and then ask you to build the list yourself, so know
both.

**Follow-up: an LFU cache**, which evicts the least frequently used key, oldest first among ties.
It keeps a doubly linked list per use count, plus the smallest count, and stays O(1).

**Follow-up: many threads.** Wrap each call in a lock, or split the keys across several caches
by hash so that threads rarely wait for each other. Real systems often settle for approximate
LRU: Redis samples a few keys and evicts the oldest of the sample, because exact LRU changes
pointers on every read.
