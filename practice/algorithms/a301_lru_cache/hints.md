**Hint 1.** A [hash map](#/algo/learn/data-structures/hash-maps-and-sets) answers `get` in O(1),
but it doesn't know which key was used least recently. What order do you need to keep, and which
operations on that order happen on every call?

**Hint 2.** Keep the keys in order of use. Every call moves one key to the "most recent" end, and
an eviction removes the key at the "least recent" end. A list can do both ends, but moving a key
out of the middle of a list is O(n).

**Hint 3.** A [doubly linked list](#/algo/learn/data-structures/linked-lists) removes a node from
anywhere in O(1), as long as you already have the node. So let the hash map store each key's
**node**, not just its value: the map finds the node, and the list moves it.

**Hint 4.** Put dummy nodes at both ends of the list so that no node is ever the first or last
real one, and linking needs no special cases. Store the key in each node too: when you evict the
node at the front, you need its key to delete it from the map.
