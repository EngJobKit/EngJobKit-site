import java.util.*;

// Design in brief
// ---------------
// - data: key -> field name -> Field(value, expiresAt). Expiry is stored as an absolute time,
//   with infinity meaning "no TTL". Nothing is ever purged: an expired field stays in the map
//   and is simply ignored by live. One liveness rule, used by every read, means reads and
//   backups can never disagree about what exists.
// - A backup stores each field's REMAINING lifetime instead of its absolute expiry. Restoring
//   then restarts that remaining time from the restore moment, as the problem requires.

class InMemoryDB {
    // The field is alive while timestamp < expiresAt. A field set at 10 with ttl 5 has
    // expiresAt 15, so it is alive at 14 and gone at 15.
    // expiresAt is a double because infinity - timestamp is still infinity: fields without a TTL
    // stay without a TTL through a backup and a restore. Long.MAX_VALUE as "never" would become
    // an ordinary number in the subtraction. A double holds every int-sized time exactly.
    private record Field(String value, double expiresAt) {}

    // A field in a backup, with the lifetime it had left at backup time.
    private record SavedField(String value, double timeLeft) {}

    // One backup: key -> field name -> saved field.
    private record Backup(int timestamp, Map<String, Map<String, SavedField>> snapshot) {}

    private static final double NO_TTL = Double.POSITIVE_INFINITY;

    private Map<String, Map<String, Field>> data = new HashMap<>();
    // In call order. Timestamps strictly increase, so this list is already sorted by time and can
    // be binary searched. Restores never remove backups.
    private final List<Backup> backups = new ArrayList<>();

    public InMemoryDB() {
    }

    // -- helpers ------------------------------------------------------------------------
    // The one liveness filter: every read goes through it, nothing is purged eagerly.
    private TreeMap<String, Field> live(int timestamp, String key) {
        // A filtered copy: callers can loop over it freely, but to change data they must go
        // through `data`. A TreeMap, so the fields come out sorted by name.
        TreeMap<String, Field> alive = new TreeMap<>();
        Map<String, Field> fields = data.get(key);
        if (fields == null) return alive;
        for (Map.Entry<String, Field> e : fields.entrySet()) {
            if (timestamp < e.getValue().expiresAt()) alive.put(e.getKey(), e.getValue());
        }
        return alive;
    }

    private static String format(TreeMap<String, Field> fields) {
        // "name(value), ..." sorted by field name. An empty map joins to "".
        List<String> parts = new ArrayList<>();
        for (Map.Entry<String, Field> e : fields.entrySet()) {
            parts.add(e.getKey() + "(" + e.getValue().value() + ")");
        }
        return String.join(", ", parts);
    }

    private void put(String key, String name, Field field) {
        data.computeIfAbsent(key, k -> new HashMap<>()).put(name, field);
    }

    // -- Level 1 ------------------------------------------------------------------------
    /** Set the field, creating the key if needed and overwriting any existing value. */
    public void set(int timestamp, String key, String field, String value) {
        // A brand-new Field replaces the old one completely, so a plain set also clears any
        // earlier TTL.
        put(key, field, new Field(value, NO_TTL));
    }

    /** Return the field's value, or null if the key or field doesn't exist. */
    public String get(int timestamp, String key, String field) {
        // An expired field is just absent from live, so it reads as missing.
        Field found = live(timestamp, key).get(field);
        return found == null ? null : found.value();
    }

    /** Remove the field; return false if it doesn't exist. */
    public boolean delete(int timestamp, String key, String field) {
        // Test against live, not `data`: an expired field already counts as gone.
        if (!live(timestamp, key).containsKey(field)) return false;
        Map<String, Field> fields = data.get(key); // the real map: live's copy won't do here
        fields.remove(field);
        if (fields.isEmpty()) data.remove(key); // so that empty keys don't pile up
        return true;
    }

    // -- Level 2 ------------------------------------------------------------------------
    /** Return the key's fields as "field1(value1), field2(value2)", sorted by field name. */
    public String scan(int timestamp, String key) {
        return format(live(timestamp, key));
    }

    /** Like scan, limited to fields whose names start with prefix. */
    public String scanByPrefix(int timestamp, String key, String prefix) {
        // Filter for liveness first, then for the prefix.
        TreeMap<String, Field> matching = new TreeMap<>();
        for (Map.Entry<String, Field> e : live(timestamp, key).entrySet()) {
            if (e.getKey().startsWith(prefix)) matching.put(e.getKey(), e.getValue());
        }
        return format(matching);
    }

    // -- Level 3 ------------------------------------------------------------------------
    /** Set a field that is alive while timestamp < setAt + ttl, where setAt is this call's time. */
    public void setWithTtl(int timestamp, String key, String field, String value, int ttl) {
        // Same as set, plus an absolute expiry. Nothing else in the class needs to change: live
        // already honours expiresAt everywhere. Casting first makes the sum a double, so a huge
        // ttl can't overflow an int and make the field look expired.
        put(key, field, new Field(value, (double) timestamp + ttl));
    }

    // -- Level 4 ------------------------------------------------------------------------
    /** Save the whole database; return the number of keys with at least one live field. */
    public int backup(int timestamp) {
        Map<String, Map<String, SavedField>> snapshot = new HashMap<>();
        for (String key : data.keySet()) {
            // Remaining lifetime = expiresAt - now. These are new maps, so nothing in a snapshot
            // can be changed by later writes to the live database.
            Map<String, SavedField> saved = new HashMap<>();
            for (Map.Entry<String, Field> e : live(timestamp, key).entrySet()) {
                Field f = e.getValue();
                saved.put(e.getKey(), new SavedField(f.value(), f.expiresAt() - timestamp));
            }
            // Keys whose fields have all expired are neither saved nor counted.
            if (!saved.isEmpty()) snapshot.put(key, saved);
        }
        backups.add(new Backup(timestamp, snapshot));
        return snapshot.size();
    }

    /** Replace the database with the latest backup made at or before timestampToRestore. */
    public void restore(int timestamp, int timestampToRestore) {
        // Binary search for the position after the last backup with a timestamp at or before
        // timestampToRestore, so the one before it is the latest such backup. The problem
        // guarantees one exists.
        int lo = 0;
        int hi = backups.size();
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (backups.get(mid).timestamp() <= timestampToRestore) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        // Everything written since the backup is replaced. put builds new maps, so later writes
        // can never reach into the stored backup.
        data = new HashMap<>();
        Backup chosen = backups.get(lo - 1);
        for (Map.Entry<String, Map<String, SavedField>> e : chosen.snapshot().entrySet()) {
            for (Map.Entry<String, SavedField> f : e.getValue().entrySet()) {
                // The expiry is rebuilt from the RESTORE call's timestamp plus the remaining
                // lifetime the field had at backup time.
                SavedField saved = f.getValue();
                put(e.getKey(), f.getKey(), new Field(saved.value(), timestamp + saved.timeLeft()));
            }
        }
    }
}
