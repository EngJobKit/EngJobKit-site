## Understand the problem

Each key has a history. A value holds from the moment it is set until the next `set` on the same
key, so `get(key, t)` asks which value was holding at time t. In Example 1:

| Time asked | Sets on "color" at or before it | Returns |
|---|---|---|
| 4 | none | `""` |
| 5 | red at 5 | `"red"` |
| 9 | red at 5 | `"red"` |
| 10 | red at 5, blue at 10 | `"blue"` |

Cases worth saying out loud:

- **Exactly at a timestamp** returns that value: "at or before" includes it.
- **Before the key's first `set`**, or a key never set: `""`.
- **After the last `set`**: the last value, however far in the future.
- **Other keys** don't matter: in Example 2, `get("a", 2)` ignores `"b"` set at time 2.

## Brute force: walk back through the history

Keep each key's `(timestamp, value)` entries in a list, and walk back from the newest until one
is at or before the time asked:

```python
def get(self, key: str, timestamp: int) -> str:
    for t, v in reversed(self.history.get(key, [])):
        if t <= timestamp:
            return v
    return ""
```

`set` is O(1), but `get` is O(n) for a key with n entries, and asking about early times walks
the whole list every time. With 15,000 values on one key and 15,000 early `get` calls, that's
over 200 million steps.

## The key insight: the history is already sorted

The timestamps of `set` calls only grow, so each key's list is **sorted by timestamp** just from
appending. In a sorted list, "the largest timestamp at or before t" is a
[binary search](#/algo/learn/patterns/binary-search): find the first timestamp **after** t, and
the answer is the entry just before it. Searching for "first after" rather than "last at or
before" keeps the loop in the standard shape:

```python
lo, hi = 0, len(times)
while lo < hi:
    mid = (lo + hi) // 2
    if times[mid] <= timestamp:
        lo = mid + 1  # times[mid] is at or before: the first later one is to its right
    else:
        hi = mid  # times[mid] is later: it might be the first later one
# lo is the first index whose time is after timestamp (or len(times) if none is)
```

A key set at times 3, 7, 12, 18, 25 and 31, asked about time 20:

```array
label: times
values: 3 7 12 18 25 31
pointers: lo=0 mid=3 hi=6
caption: 18 <= 20, so the first later time is right of 3: lo = 4
---
label: times
values: 3 7 12 18 25 31
pointers: lo=4 mid=5 hi=6
dim: 0..3
caption: 31 > 20, so it might be the first later time: hi = 5
---
label: times
values: 3 7 12 18 25 31
pointers: lo=4 hi=5
dim: 0..3 5
caption: mid = 4: 25 > 20, so hi = 4
---
label: times
values: 3 7 12 18 25 31
pointers: lo=4
highlight: 3
caption: lo = hi = 4: 25 is the first later time, so the answer is 18's value
```

That is exactly what Python's `bisect_right` computes, so the solution calls it. The hash map
from key to history means only one key's list is searched.

## The solution

```solution
```

**Why it works.** Each key's timestamps are in increasing order, so `bisect_right` returns the
number of entries at or before the time asked. If that's 0, the key had no value yet. Otherwise
the last of those entries, at index `i - 1`, is the latest at or before it.

**What to watch for.** `self.times.get(key)` instead of `self.times[key]` with a `defaultdict`:
looking up a missing key in a `defaultdict` creates an empty entry for it, so a stream of `get`
calls on unknown keys would fill memory. Keeping timestamps and values in separate lists lets
`bisect` compare plain numbers.

## Complexity

| Method | Time | Why |
|---|---|---|
| `set` | O(1) amortized | two list appends and a hash lookup |
| `get` | O(log n) | a hash lookup and a binary search over the key's n entries |

**Space: O(total number of `set` calls)**, since every version is kept.

## Pitfalls and variations

- **`bisect_left` instead of `bisect_right`.** `bisect_left` finds the first timestamp at or
  after t. When t is exactly a timestamp, stepping back one returns the value **before** it:
  Example 1's `get("color", 10)` would return red.
- **Bisecting a list of tuples.** `bisect_right(entries, (timestamp,))` puts `(10,)` before
  `(10, "blue")`, and the exact match is lost again. Separate lists, or `key=` (Python 3.10 and
  later), avoid the trap.
- **What the tests can catch.** The hidden tests ask about early times on a long history, which
  rejects walking back from the newest entry.

**In Java,** a `TreeMap<Integer, String>` per key does the search for you: `floorEntry(t)`
returns the entry with the largest key at or below t, in O(log n). It also copes with timestamps
that arrive out of order.

**Follow-up: timestamps out of order.** Appending no longer keeps the list sorted. Use a sorted
structure per key (a `TreeMap`, or a sorted list with O(n) inserts), or sort lazily before the
first `get` after a batch of `set` calls.

**Follow-up: every value between two times.** Two binary searches, `bisect_left(times, t1)` and
`bisect_right(times, t2)`, give the slice in O(log n) plus the size of the answer.

**Where this shows up.** Databases that keep several versions of each row (multi-version
concurrency control) answer reads this way: a transaction that started at time t sees, for each
row, the latest version written at or before t.
