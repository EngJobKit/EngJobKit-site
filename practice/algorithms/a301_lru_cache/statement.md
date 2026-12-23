Build a fixed-size cache that, when it is full and a new key arrives, throws out the key that has
gone unused the longest: the **least recently used** (LRU) key. Write the class `LRUCache`:

- `LRUCache(capacity)` creates an empty cache that holds at most `capacity` keys.
- `get(key)` returns the value stored for `key`, or `-1` if the key is not in the cache.
- `put(key, value)` stores `value` for `key`. If the key is already in the cache, its value is
  replaced. If it isn't and the cache is full, the least recently used key is removed first to
  make room.

Both `get` and `put` count as using the key: a `get` that finds the key, and every `put`, make
that key the most recently used. A `get` that misses changes nothing.

**Both methods must run in O(1) average time.**

**Example 1**

```
LRUCache(2)
put(5, 50)
put(8, 80)
get(5)      → 50
put(3, 30)
get(8)      → -1
get(3)      → 30
put(9, 90)
get(5)      → -1
get(3)      → 30
get(9)      → 90
```

`get(5)` makes 5 more recent than 8, so `put(3, 30)` evicts 8. By the time 9 arrives, 3 was used
after 5, so 5 is the one evicted.

```array
label: keys
values: 8 5
indices: false
caption: after get(5), least recent first: 8 is now the least recently used
---
label: keys
values: 5 3
indices: false
highlight: 1
caption: put(3, 30): 8 is evicted, and 3 becomes the most recent
```

**Example 2**

```
LRUCache(2)
put(4, 7)
put(6, 1)
put(4, 9)
put(2, 5)
get(4)      → 9
get(6)      → -1
get(2)      → 5
```

`put(4, 9)` updates key 4 rather than adding a key, and makes it the most recent. So when 2
arrives, 6 is the least recently used and is evicted.

**Example 3**

```
LRUCache(1)
put(7, 3)
get(7)      → 3
put(8, 4)
get(7)      → -1
get(8)      → 4
```

With room for one key, every new key evicts the one before.

**Constraints**

- `1 <= capacity <= 3000`
- `0 <= key <= 10^4`
- `0 <= value <= 10^5`
- At most 30,000 calls in total.
