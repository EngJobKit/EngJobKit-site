## Understand the problem

Keys never run out and opening a room never costs anything, so there is no strategy to it: once a
room can be opened, it might as well be, and its keys only add options. The question is simply
**which rooms can ever be opened**.

Draw an arrow from room `i` to room `j` when room `i` holds key `j`. This is a *directed*
[graph](#/algo/learn/data-structures/graphs): holding the key to a room doesn't mean that room
holds yours. A room can be opened exactly when there is a path of arrows to it from room 0, so the
answer is "does a search from room 0 reach every room?"

Cases to notice:

- **A key inside its own room** (Example 3) is useless: you need to be in the room to pick it up.
- **Rooms that hold each other's keys** (rooms 3 and 4 in Example 2) are useless together if
  nobody else has either key.
- **Duplicate keys and keys to rooms already open** must not send the search round again.
- **Room 0 is always open**, whether or not anyone holds its key.

## Brute force

Simulate it: go through the rooms in order, and from every room that is open, take all the keys.
Repeat until a whole pass finds no new key.

It is correct, but one pass can open just one room when the keys point backwards. Here room 0
holds key 4, room 4 holds key 3, room 3 key 2, and room 2 key 1 (highlighted: open):

```array
label: pass 1
values: 0 1 2 3 4
highlight: 0 3 4
caption: room 0 gives key 4; at the end of the pass, room 4 gives key 3
---
label: pass 2
values: 0 1 2 3 4
highlight: 0 2 3 4
caption: room 3 was opened after the pass went by: only now does it give key 2
---
label: pass 3
values: 0 1 2 3 4
highlight: 0 1 2 3 4
caption: room 2 gives key 1. A fourth pass finds nothing new
```

With n rooms and K keys, a chain like this needs about n passes of O(n + K) each, so **O(n · (n +
K))**. For 10,000 rooms hiding a backwards chain of 1,000, that is about 10 million steps.

## The key insight: follow each new key at once

The wasted work is all the passes over rooms that have nothing new. Instead, when a key opens a new
room, put that room on a to-do list straight away, and only ever take keys from rooms on the list.
That is a [depth-first search](#/algo/learn/patterns/graph-traversal) from room 0 with an explicit
stack (or a breadth-first search with a queue: either reaches the same rooms). A `seen` list makes
sure each room goes on the list once, however many copies of its key turn up.

On Example 1, `rooms = [[2], [], [3, 1], []]`:

```array
label: stack
values: 0
direction: vertical
caption: start: room 0 is open. opened = 1
---
label: stack
values: 2
direction: vertical
caption: pop 0: key 2 opens room 2. opened = 2
---
label: stack
values: 3 1
direction: vertical
caption: pop 2: keys 3 and 1 open rooms 3 and 1. opened = 4
---
label: stack
values: 3
direction: vertical
caption: pop 1: no keys
---
label: stack
values: _
direction: vertical
caption: pop 3: no keys. Stack empty, opened = 4 = len(rooms): True
```

Every room is pushed at most once and every key is looked at once, when its room is popped, so the
whole search is O(n + K).

## The solution

```solution
```

**Why it is correct.** Every room pushed was opened with a key from a room already opened, so
`opened` never counts a room that can't be reached. And every reachable room is found: if a room
can be reached, some room before it on the path holds its key, and when that room is popped, the
key is read and the room is pushed (unless it already was). So `opened == len(rooms)` exactly when
every room can be opened.

What to watch for:

- **Mark a room when it is pushed, not when it is popped.** Marking on pop lets a room be pushed
  once per copy of its key; the answer stays right, but the stack can grow to the number of keys.
- **Count, don't rescan.** Comparing a counter with `len(rooms)` at the end avoids a final
  `all(seen)` pass (which is also fine, at O(n)).
- **Recursion.** A recursive DFS goes as deep as the longest chain of keys, up to `n` calls. That
  exceeds Python's default limit of about 1,000 and can overflow Java's and C++'s stacks too; the
  explicit stack has no such limit.

## Complexity

With n rooms and K keys in total:

- **Time: O(n + K).** Each room is pushed and popped at most once, and each key is read once, when
  its room is popped.
- **Space: O(n)** for `seen` and the stack, which never holds a room twice.

## Pitfalls and variations

- **Repeated passes until nothing changes**: correct, but O(n · (n + K)) on a backwards chain, as
  above. The hidden tests reject it.
- **Treating the keys as undirected edges**: in Example 2, room 4 holds key 3, but that doesn't
  give room 3 a way to open room 4. Undirected, Example 2 would still be False here, but `[[], [0]]`
  would wrongly become True.
- **A set of opened rooms plus a list scan** (`if key not in opened_list`) makes each check O(n),
  so O(n · K) in all. Use a boolean list or a set.
- **Which rooms stay locked?** Return the indices `i` with `not seen[i]` after the search.
- **The fewest rooms to enter** before a given room opens: use BFS by levels instead of DFS, as in
  [BFS by levels](#/algo/learn/patterns/bfs-by-levels-and-shortest-paths).
- **Keys that are used up** when a door is opened make the order matter, and the problem becomes a
  search over states (which rooms are open, which keys are held) rather than over rooms.
- The same "search from one node, count what you reach" idea, run from every unvisited node,
  counts the pieces of an undirected graph:
  [Number of Connected Components in an Undirected Graph](#/algo/problem/a228_number_of_connected_components_in_an_undirected_graph).
