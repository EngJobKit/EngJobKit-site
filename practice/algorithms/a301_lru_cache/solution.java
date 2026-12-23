import java.util.*;

class LRUCache {
    // One cached key and value, linked to its neighbours in order of use.
    private static final class Entry {
        int key, value; // the key, so that evicting an entry can also remove it from the map
        Entry prev, next;

        Entry(int key, int value) {
            this.key = key;
            this.value = value;
        }
    }

    private final int capacity;
    private final Map<Integer, Entry> entries = new HashMap<>();
    // A doubly linked list in order of use, least recent first. The two dummy ends are never
    // removed, so every real entry has a neighbour on both sides.
    private final Entry head = new Entry(0, 0); // before the least recently used
    private final Entry tail = new Entry(0, 0); // after the most recently used

    public LRUCache(int capacity) {
        this.capacity = capacity;
        head.next = tail;
        tail.prev = head;
    }

    public int get(int key) {
        Entry entry = entries.get(key);
        if (entry == null) return -1;
        moveToEnd(entry); // reading a key counts as using it
        return entry.value;
    }

    public void put(int key, int value) {
        Entry entry = entries.get(key);
        if (entry != null) {
            entry.value = value; // an update, and now the most recently used
            moveToEnd(entry);
            return;
        }
        if (entries.size() == capacity) {
            Entry oldest = head.next; // full: evict the least recently used
            unlink(oldest);
            entries.remove(oldest.key);
        }
        entry = new Entry(key, value);
        entries.put(key, entry);
        append(entry);
    }

    private void unlink(Entry entry) {
        entry.prev.next = entry.next;
        entry.next.prev = entry.prev;
    }

    private void append(Entry entry) { // just before tail: the most recently used
        entry.prev = tail.prev;
        entry.next = tail;
        tail.prev.next = entry;
        tail.prev = entry;
    }

    private void moveToEnd(Entry entry) {
        unlink(entry);
        append(entry);
    }
}
