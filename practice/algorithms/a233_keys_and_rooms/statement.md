There are `n` rooms, numbered `0` to `n - 1`. Room `0` is unlocked; every other room is locked.
Each room may contain keys: `rooms[i]` lists the keys lying in room `i`, and key `j` unlocks room
`j`. Once you have a key you can keep it, and you can go back and forth between any rooms you have
opened.

Starting in room 0, return `True` if you can get into every room, and `False` otherwise.

**Example 1**

```
Input:  rooms = [[2], [], [3, 1], []]
Output: True
```

Room 0 holds the key to room 2, and room 2 holds the keys to rooms 3 and 1. An arrow below means
"holds the key to".

```mermaid
flowchart LR
  r0((0)) --> r2((2))
  r2 --> r3((3))
  r2 --> r1((1))
```

**Example 2**

```
Input:  rooms = [[1, 2], [0], [1], [4], [3]]
Output: False
```

Rooms 0, 1 and 2 hold keys only to each other. Rooms 3 and 4 hold each other's keys, so neither
can ever be opened.

```mermaid
flowchart LR
  r0((0)) --> r1((1))
  r0 --> r2((2))
  r1 --> r0
  r2 --> r1
  r3((3)):::bad --> r4((4)):::bad
  r4 --> r3
```

**Example 3**

```
Input:  rooms = [[0, 1], [1], [2]]
Output: False
```

The only key to room 2 is locked inside room 2.

**Constraints**

- `2 <= len(rooms) <= 10^4`
- `0 <= len(rooms[i])`, and there are at most `2 * 10^4` keys in all
- Every key `j` satisfies `0 <= j < len(rooms)`. The same key can appear more than once.
