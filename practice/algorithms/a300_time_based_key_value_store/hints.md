**Hint 1.** First split the work by key: a [hash map](#/algo/learn/data-structures/hash-maps-and-sets)
from each key to its own history. Now `get` only has to search one key's list of
`(timestamp, value)` entries.

**Hint 2.** In what order does each key's list fill up? Timestamps grow with every `set`, so
appending keeps the list sorted by timestamp, with no sorting needed.

**Hint 3.** In a sorted list, "the largest timestamp at or before t" is a
[binary search](#/algo/learn/patterns/binary-search): find the first timestamp **after** t,
and step back one.

**Hint 4.** In Python, `i = bisect_right(times, t)` gives the position of the first timestamp
greater than t. If `i == 0`, every value came later: return `""`. Otherwise return
`values[i - 1]`. Keep the timestamps in a list of their own, so `bisect` compares numbers.
