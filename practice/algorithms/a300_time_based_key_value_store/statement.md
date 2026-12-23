Build a key-value store that keeps every version of every value, so you can ask what a key held
at any moment in the past. Write the class `TimeMap`:

- `TimeMap()` creates an empty store.
- `set(key, value, timestamp)` records that `key` was set to `value` at time `timestamp`. Earlier
  values of the key are kept.
- `get(key, timestamp)` returns the value the key held at time `timestamp`: the value from the
  `set` call on that key with the largest timestamp at or before `timestamp`. If the key was
  never set, or was only set after `timestamp`, it returns the empty string `""`.

Timestamps grow: every `set` call has a larger timestamp than all the `set` calls before it.
`get` may ask about any time.

Aim for O(log n) per `get`, where n is the number of values stored for the key.

**Example 1**

```
TimeMap()
set("color", "red", 5)
get("color", 5)          → "red"
get("color", 8)          → "red"
set("color", "blue", 10)
get("color", 9)          → "red"
get("color", 10)         → "blue"
get("color", 4)          → ""
```

At time 9 the latest value set at or before it is still red, from time 5. At time 4 the key had
not been set yet.

```grid
rowlabels: time value
5 10
red blue
highlight: 0,0 1,0
caption: get("color", 9): the latest time at or before 9 is 5, so red
```

**Example 2**

```
TimeMap()
set("a", "x", 1)
set("b", "y", 2)
set("a", "z", 3)
get("a", 2)              → "x"
get("b", 3)              → "y"
get("c", 3)              → ""
get("a", 100)            → "z"
```

Each key keeps its own history: at time 2, `"a"` still holds x, because z came at time 3. The key
`"c"` was never set.

**Constraints**

- `1 <= len(key), len(value) <= 100`, lowercase English letters and digits
- `1 <= timestamp <= 10^7`
- The timestamps of the `set` calls are strictly increasing.
- At most 30,000 calls in total.
