import java.util.*;

// Design in brief
// ---------------
// - `base` is permanent storage. Each open transaction is a map "layer" stacked on top of it,
//   and a nested transaction is another layer on top of that.
// - A read looks through the layers from the innermost outwards and takes the first layer that
//   mentions the key. The base is the fallback.
// - Deleting inside a transaction cannot simply remove the key, because the key may exist in a
//   layer or in the base below. So the layer records a tombstone instead.
// - Only changes to `base` are logged in `history`, which makes getAt a binary search.
//   Whatever happens inside a transaction is invisible to getAt until the outermost commit.

class TransactionalKV {
    // Marks a key deleted inside a transaction. It is recognised by identity (==), never by
    // equals, and `new` guarantees an object of its own. So it can never be confused with a value
    // the user stored, even one with the same text, or with "this layer doesn't mention the key".
    private static final String TOMBSTONE = new String("<deleted>");

    // A permanent change to one key. A null value records a deletion.
    private record Change(int timestamp, String value) {}

    // What exists once every open transaction has committed.
    private final Map<String, String> base = new HashMap<>();
    private final List<Map<String, String>> layers = new ArrayList<>(); // innermost last
    // key -> its permanent changes, in time order.
    private final Map<String, List<Change>> history = new HashMap<>();

    public TransactionalKV() {
    }

    // -- helpers: reads go through lookup/view, writes through write --------------------
    private String lookup(String key) {
        for (int i = layers.size() - 1; i >= 0; i--) {
            // A tombstone must END the search, so that a value in a lower layer can never show
            // through a deletion above it. null here only means "not mentioned in this layer".
            String value = layers.get(i).get(key);
            if (value != null) return value == TOMBSTONE ? null : value;
        }
        return base.get(key);
    }

    private TreeMap<String, String> view() {
        // Everything visible right now, sorted by key. Start from the base, then apply the layers
        // from the outermost to the innermost, so inner layers override outer ones. Tombstones
        // are filtered out LAST: skipping them earlier would let a lower value survive a deletion.
        // count and listKeys both use this one view, so they cannot disagree with get.
        // This is a copy, so nothing done to it reaches the base.
        TreeMap<String, String> merged = new TreeMap<>(base);
        for (Map<String, String> layer : layers) merged.putAll(layer);
        merged.values().removeIf(value -> value == TOMBSTONE);
        return merged;
    }

    // Set (value) or delete (null) in the innermost layer, or permanently if none is open.
    private void write(int timestamp, String key, String value) {
        if (layers.isEmpty()) {
            applyToBase(timestamp, key, value);
        } else {
            // Inside a transaction a delete is recorded as a tombstone, not by removing the key.
            layers.get(layers.size() - 1).put(key, value == null ? TOMBSTONE : value);
        }
    }

    private void applyToBase(int timestamp, String key, String value) {
        // The only code that touches permanent storage, so also the only code that logs history.
        // remove tolerates a key that is not in the base: for example a key that was created and
        // deleted inside the same transaction still arrives here as a deletion.
        if (value == null) {
            base.remove(key);
        } else {
            base.put(key, value);
        }
        history.computeIfAbsent(key, k -> new ArrayList<>()).add(new Change(timestamp, value));
    }

    // -- Level 1 ------------------------------------------------------------------------
    /** Set or overwrite a key. */
    public void set(int timestamp, String key, String value) {
        write(timestamp, key, value);
    }

    /** Return the key's value, or null if it is missing. */
    public String get(int timestamp, String key) {
        return lookup(key);
    }

    /** Remove the key; return false if it doesn't exist. */
    public boolean delete(int timestamp, String key) {
        // null means "missing or already deleted at this nesting depth". It is a safe signal
        // because stored values are never null.
        if (lookup(key) == null) return false;
        write(timestamp, key, null);
        return true;
    }

    // -- Level 2 ------------------------------------------------------------------------
    /** Return how many keys currently hold value. */
    public int count(int timestamp, String value) {
        int matches = 0;
        for (String held : view().values()) {
            if (held.equals(value)) matches++; // equals here: this compares the text
        }
        return matches;
    }

    /** Return the keys starting with prefix, sorted ascending, as "k1, k2" ("" if none). */
    public String listKeys(int timestamp, String prefix) {
        List<String> keys = new ArrayList<>();
        for (String key : view().keySet()) { // a TreeMap iterates in key order
            if (key.startsWith(prefix)) keys.add(key);
        }
        return String.join(", ", keys);
    }

    // -- Level 3 ------------------------------------------------------------------------
    /** Open a transaction; transactions can nest. */
    public void begin(int timestamp) {
        // A new, empty layer. Nothing is copied, so begin is cheap however large the store is.
        layers.add(new HashMap<>());
    }

    /** Merge the innermost transaction into its parent (or permanent storage); false if none. */
    public boolean commit(int timestamp) {
        if (layers.isEmpty()) return false;
        Map<String, String> top = layers.remove(layers.size() - 1);
        if (!layers.isEmpty()) {
            // Inner commit: merge into the parent layer. Tombstones are merged too, so a delete
            // made here still hides the parent's value. Nothing is permanent yet.
            layers.get(layers.size() - 1).putAll(top);
        } else {
            // Outermost commit: the changes become permanent. Each one is logged at the COMMIT
            // timestamp, not at the time of the original set or delete.
            for (Map.Entry<String, String> e : top.entrySet()) {
                String value = e.getValue();
                applyToBase(timestamp, e.getKey(), value == TOMBSTONE ? null : value);
            }
        }
        return true;
    }

    /** Discard the innermost transaction's changes; return false if none is open. */
    public boolean rollback(int timestamp) {
        if (layers.isEmpty()) return false;
        // Dropping the layer discards its sets and deletes. Nothing from it ever reached the
        // base or the history, so there is nothing else to undo.
        layers.remove(layers.size() - 1);
        return true;
    }

    // -- Level 4 ------------------------------------------------------------------------
    /** Return the key's value in permanent storage right after all operations at timeAt. */
    public String getAt(int timestamp, String key, int timeAt) {
        List<Change> changes = history.getOrDefault(key, new ArrayList<>());
        // Binary search for the position after the last change with timestamp <= timeAt, so the
        // change just before it is the latest one at or before timeAt.
        int lo = 0;
        int hi = changes.size();
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (changes.get(mid).timestamp() <= timeAt) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        // Position 0 means nothing had happened to this key yet, so null. A recorded deletion is
        // also null.
        return lo == 0 ? null : changes.get(lo - 1).value();
    }
}
