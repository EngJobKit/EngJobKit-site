class Entry:
    """One cached key and value, linked to its neighbours in order of use."""

    def __init__(self, key: int = 0, value: int = 0) -> None:
        self.key = key  # kept so that evicting an entry can also delete it from the map
        self.value = value
        self.prev: Entry | None = None
        self.next: Entry | None = None


class LRUCache:
    def __init__(self, capacity: int) -> None:
        self.capacity = capacity
        # key -> its entry: get and put find an entry in O(1).
        self.entries: dict[int, Entry] = {}
        # A doubly linked list of the entries in order of use, least recent first. Two dummy
        # entries mark its ends and are never removed, so every real entry always has a
        # neighbour on both sides, and linking and unlinking need no special cases.
        self.head = Entry()  # before the least recently used
        self.tail = Entry()  # after the most recently used
        self.head.next = self.tail
        self.tail.prev = self.head

    def get(self, key: int) -> int:
        entry = self.entries.get(key)
        if entry is None:
            return -1
        self._move_to_end(entry)  # reading a key counts as using it
        return entry.value

    def put(self, key: int, value: int) -> None:
        entry = self.entries.get(key)
        if entry is not None:
            # An update: the same entry, with a new value, and now the most recently used.
            entry.value = value
            self._move_to_end(entry)
            return
        if len(self.entries) == self.capacity:
            # Full: evict the least recently used entry, the one right after head.
            oldest = self.head.next
            self._unlink(oldest)
            del self.entries[oldest.key]
        entry = Entry(key, value)
        self.entries[key] = entry
        self._append(entry)

    def _unlink(self, entry: Entry) -> None:
        # O(1) because the entry knows both neighbours: join them to each other.
        entry.prev.next = entry.next
        entry.next.prev = entry.prev

    def _append(self, entry: Entry) -> None:
        # Insert just before tail, as the most recently used.
        last = self.tail.prev
        last.next = entry
        entry.prev = last
        entry.next = self.tail
        self.tail.prev = entry

    def _move_to_end(self, entry: Entry) -> None:
        self._unlink(entry)
        self._append(entry)
