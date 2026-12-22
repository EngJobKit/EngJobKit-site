import java.util.*;

// Design in brief
// ---------------
// All state lives in two maps: `files` (name -> StoredFile, with size and owner) and `users`
// (user id -> User, with capacity and bytes used). The admin is a real user with unlimited
// capacity from Level 1, so a plain addFile is just "add on behalf of admin". Level 3's
// per-user capacity then needs no special cases and no rewrite of Level 1 and 2.
// Every change to the set of files goes through add / remove, which keep each user's `used`
// total in step with `files`. Merge and restore are then simple loops over those two helpers.

class FileStore {
    // The owner of files added with plain addFile.
    private static final String ADMIN = "admin";
    // "No limit". Half of Long.MAX_VALUE rather than all of it, so that adding to it (a merge
    // adds two capacities) doesn't overflow to a negative number.
    private static final long UNLIMITED = Long.MAX_VALUE / 2;

    // size is in bytes; owner is a key of `users`. Files never change once added, so a record fits.
    private record StoredFile(int size, String owner) {}

    // One saved file in a backup.
    private record SavedFile(String name, int size) {}

    private static final class User {
        long capacity; // UNLIMITED for admin
        long used = 0; // total size of this user's files; only add / remove change it

        User(long capacity) {
            this.capacity = capacity;
        }
    }

    // name -> file. Names are unique across ALL users, not just within one user.
    private final Map<String, StoredFile> files = new HashMap<>();
    private final Map<String, User> users = new HashMap<>();
    // user id -> that user's latest backup. At most one per user.
    private final Map<String, List<SavedFile>> backups = new HashMap<>();

    public FileStore() {
        // The admin exists from the start, so there is never a "no owner" case to handle.
        users.put(ADMIN, new User(UNLIMITED));
    }

    // -- helpers: every file add and delete goes through add / remove, so `used` can't drift --
    private boolean add(String name, int size, String owner) {
        User user = users.get(owner);
        // Refuse a name that is already taken or a file that would not fit. The limit is
        // inclusive: using exactly `capacity` bytes is fine, one byte more is not.
        // `used` is a long, so the sum is computed in 64 bits and can't wrap around.
        if (files.containsKey(name) || user.used + size > user.capacity) return false;
        // Both checks passed, so only now change any state: a refusal leaves everything as it was.
        files.put(name, new StoredFile(size, owner));
        user.used += size;
        return true;
    }

    private int remove(String name) {
        // Callers check that the file exists. Returning the size lets deleteFile report it
        // and lets mergeUser re-add the file under its new owner.
        StoredFile file = files.remove(name);
        users.get(file.owner()).used -= file.size();
        return file.size();
    }

    private List<String> ownedBy(String userId) {
        // Returns a new list, so callers can add and remove files while looping over it. Doing
        // that while looping over `files` itself throws ConcurrentModificationException.
        List<String> names = new ArrayList<>();
        for (Map.Entry<String, StoredFile> e : files.entrySet()) {
            if (e.getValue().owner().equals(userId)) names.add(e.getKey());
        }
        return names;
    }

    private int remaining(String userId) {
        // Bytes the user can still add. The cast is safe for real users; the cap is for the
        // admin, whose "unlimited" doesn't fit in an int.
        User user = users.get(userId);
        return (int) Math.min(user.capacity - user.used, Integer.MAX_VALUE);
    }

    // -- Level 1 ------------------------------------------------------------------------
    /** Add a file; return false if a file with that name already exists. */
    public boolean addFile(int timestamp, String name, int size) {
        // Same code path as Level 3's addFileBy, with the owner fixed to the admin.
        return add(name, size, ADMIN);
    }

    /** Return the file's size, or null if it doesn't exist. */
    public Integer getFileSize(int timestamp, String name) {
        StoredFile file = files.get(name);
        // The return type is Integer, not int, because only the boxed type can hold null. That
        // keeps "no such file" (null) apart from "an empty file" (0).
        return file == null ? null : file.size();
    }

    /** Delete the file and return its size, or null if it doesn't exist. */
    public Integer deleteFile(int timestamp, String name) {
        if (!files.containsKey(name)) return null; // check first: remove assumes the file exists
        return remove(name);
    }

    // -- Level 2 ------------------------------------------------------------------------
    /** Return the n largest files starting with prefix as "name(size), ...", or "" if none. */
    public String getNLargest(int timestamp, String prefix, int n) {
        List<Map.Entry<String, StoredFile>> matching = new ArrayList<>();
        for (Map.Entry<String, StoredFile> e : files.entrySet()) {
            if (e.getKey().startsWith(prefix)) matching.add(e);
        }
        // Size descending (note b before a), then name ascending. Integer.compare rather than
        // subtraction, which can overflow and return the wrong sign.
        matching.sort((a, b) -> {
            int bySize = Integer.compare(b.getValue().size(), a.getValue().size());
            return bySize != 0 ? bySize : a.getKey().compareTo(b.getKey());
        });
        // Math.min copes with n larger than the match count, and joining nothing gives "".
        List<String> parts = new ArrayList<>();
        for (int i = 0; i < Math.min(n, matching.size()); i++) {
            parts.add(matching.get(i).getKey() + "(" + matching.get(i).getValue().size() + ")");
        }
        return String.join(", ", parts);
    }

    // -- Level 3 ------------------------------------------------------------------------
    /** Create a user with a byte capacity; return false if the user exists. */
    public boolean addUser(int timestamp, String userId, int capacity) {
        if (users.containsKey(userId)) return false;
        users.put(userId, new User(capacity));
        return true;
    }

    /** Add a file owned by userId and return their remaining capacity, or null. */
    public Integer addFileBy(int timestamp, String userId, String name, int size) {
        // null covers every failure: unknown user, name already taken, or not enough capacity.
        // `||` short-circuits, so add is never called for an unknown user.
        if (!users.containsKey(userId) || !add(name, size, userId)) return null;
        return remaining(userId);
    }

    /** Move source's files and capacity to target, delete source, return target's remaining. */
    public Integer mergeUser(int timestamp, String targetId, String sourceId) {
        // Compare ids with equals: == on strings tests whether they are the same object.
        if (targetId.equals(sourceId) || !users.containsKey(targetId)
                || !users.containsKey(sourceId)) {
            return null;
        }
        // Add the capacity first, so every file below is guaranteed to fit.
        users.get(targetId).capacity += users.get(sourceId).capacity;
        // ownedBy returns a snapshot list, so removing files while looping over it is safe.
        for (String name : ownedBy(sourceId)) {
            // Remove and re-add, rather than just relabelling the owner, so remove and add
            // update BOTH users' `used` totals.
            // Always succeeds: the name was just freed and the capacity was added above.
            add(name, remove(name), targetId);
        }
        users.remove(sourceId);
        backups.remove(sourceId); // a merge doesn't carry the source's backup over
        return remaining(targetId);
    }

    // -- Level 4 ------------------------------------------------------------------------
    /** Snapshot the user's files, replacing any earlier backup; return the file count. */
    public Integer backupUser(int timestamp, String userId) {
        if (!users.containsKey(userId)) return null;
        // Copy the names and sizes into a list of their own: files deleted or added later must
        // not change the backup. put replaces any earlier backup.
        List<SavedFile> saved = new ArrayList<>();
        for (String name : ownedBy(userId)) saved.add(new SavedFile(name, files.get(name).size()));
        backups.put(userId, saved);
        return saved.size();
    }

    /** Replace the user's files with their latest backup; return the number restored. */
    public Integer restoreUser(int timestamp, String userId) {
        if (!users.containsKey(userId)) return null;
        // Two phases. First delete ALL of the user's current files: that frees their capacity,
        // and frees names that are about to come back from the backup.
        for (String name : ownedBy(userId)) remove(name);
        // Then re-add from the backup. add can still refuse a file, for example when another
        // user has taken its name since, so count only the ones that went in.
        // With no backup this just empties the user's files and returns 0.
        int restored = 0;
        for (SavedFile file : backups.getOrDefault(userId, new ArrayList<>())) {
            if (add(file.name(), file.size(), userId)) restored++;
        }
        return restored;
    }
}
