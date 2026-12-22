#include <bits/stdc++.h>
using namespace std;

// Design in brief
// ---------------
// All state lives in two maps: `files` (name -> File, with size and owner) and `users`
// (user id -> User, with capacity and bytes used). The admin is a real user with unlimited
// capacity from Level 1, so a plain addFile is just "add on behalf of admin". Level 3's
// per-user capacity then needs no special cases and no rewrite of Level 1 and 2.
// Every change to the set of files goes through add / remove, which keep each user's `used`
// total in step with `files`. Merge and restore are then simple loops over those two helpers.

class FileStore {
    // The owner of files added with plain addFile.
    inline static const string ADMIN = "admin";
    // "No limit". Half of LLONG_MAX rather than all of it, so that adding to it (a merge adds
    // two capacities) doesn't overflow, which is undefined behaviour for signed numbers.
    static constexpr long long UNLIMITED = LLONG_MAX / 2;

    struct File {
        int size; // in bytes
        string owner; // a key of `users`
    };

    struct User {
        long long capacity; // UNLIMITED for admin
        long long used = 0; // total size of this user's files; only add / remove change it
    };

    // name -> File. Names are unique across ALL users, not just within one user.
    unordered_map<string, File> files;
    unordered_map<string, User> users;
    // user id -> (name, size) of each file in that user's latest backup. At most one per user.
    unordered_map<string, vector<pair<string, int>>> backups;

    // -- helpers: every file add and delete goes through add / remove, so `used` can't drift --
    bool add(const string& name, int size, const string& owner) {
        // A reference: without the & this would be a copy, and `used` would change on the copy.
        User& user = users.at(owner);
        // Refuse a name that is already taken or a file that would not fit. The limit is
        // inclusive: using exactly `capacity` bytes is fine, one byte more is not.
        // `used` is 64-bit, so the sum can't overflow an int.
        if (files.contains(name) || user.used + size > user.capacity) return false;
        // Both checks passed, so only now change any state: a refusal leaves everything as it was.
        files[name] = File{size, owner};
        user.used += size;
        return true;
    }

    int remove(const string& name) {
        // Callers check that the file exists. Returning the size lets deleteFile report it
        // and lets mergeUser re-add the file under its new owner.
        auto it = files.find(name);
        int size = it->second.size; // read before the erase, which destroys the File
        users.at(it->second.owner).used -= size;
        files.erase(it);
        return size;
    }

    vector<string> ownedBy(const string& userId) const {
        // Returns copies of the names, so callers can add and remove files while looping over
        // them. Changing `files` inside a loop over `files` would invalidate the loop's iterator.
        vector<string> names;
        for (const auto& [name, file] : files) {
            if (file.owner == userId) names.push_back(name);
        }
        return names;
    }

    int remaining(const string& userId) const {
        // Bytes the user can still add. The cast is safe for real users; the cap is for the
        // admin, whose "unlimited" doesn't fit in an int.
        const User& user = users.at(userId);
        return (int)min<long long>(user.capacity - user.used, INT_MAX);
    }

public:
    FileStore() {
        // The admin exists from the start, so there is never a "no owner" case to handle.
        users[ADMIN] = User{UNLIMITED};
    }

    // -- Level 1 ------------------------------------------------------------------------
    // Add a file; return false if a file with that name already exists.
    bool addFile(int timestamp, string name, int size) {
        // Same code path as Level 3's addFileBy, with the owner fixed to the admin.
        return add(name, size, ADMIN);
    }

    // Return the file's size, or nullopt if it doesn't exist.
    optional<int> getFileSize(int timestamp, string name) {
        // find, not files[name]: operator[] would add an empty file for an unknown name.
        auto it = files.find(name);
        if (it == files.end()) return nullopt;
        return it->second.size;
    }

    // Delete the file and return its size, or nullopt if it doesn't exist.
    optional<int> deleteFile(int timestamp, string name) {
        if (!files.contains(name)) return nullopt; // check first: remove assumes the file exists
        return remove(name);
    }

    // -- Level 2 ------------------------------------------------------------------------
    // Return the n largest files starting with prefix as "name(size), ...", or "" if none.
    string getNLargest(int timestamp, string prefix, int n) {
        // (-size, name): negating the size lets the default pair order, which is ascending,
        // give size descending, then name ascending.
        vector<pair<int, string>> matching;
        for (const auto& [name, file] : files) {
            if (name.starts_with(prefix)) matching.emplace_back(-file.size, name);
        }
        sort(matching.begin(), matching.end());
        // min copes with n larger than the match count, and with no matches the result is "".
        string out;
        for (int i = 0; i < min<int>(n, matching.size()); i++) {
            if (i > 0) out += ", ";
            out += matching[i].second + "(" + to_string(-matching[i].first) + ")";
        }
        return out;
    }

    // -- Level 3 ------------------------------------------------------------------------
    // Create a user with a byte capacity; return false if the user exists.
    bool addUser(int timestamp, string userId, int capacity) {
        // emplace inserts only if the key is new, and `second` says whether it did.
        return users.emplace(userId, User{capacity}).second;
    }

    // Add a file owned by userId and return their remaining capacity, or nullopt.
    optional<int> addFileBy(int timestamp, string userId, string name, int size) {
        // nullopt covers every failure: unknown user, name already taken, or not enough capacity.
        // `||` short-circuits, so add is never called for an unknown user.
        if (!users.contains(userId) || !add(name, size, userId)) return nullopt;
        return remaining(userId);
    }

    // Move source's files and capacity to target, delete source, return target's remaining.
    optional<int> mergeUser(int timestamp, string targetId, string sourceId) {
        if (targetId == sourceId || !users.contains(targetId) || !users.contains(sourceId)) {
            return nullopt;
        }
        // Add the capacity first, so every file below is guaranteed to fit.
        users.at(targetId).capacity += users.at(sourceId).capacity;
        // ownedBy returns a snapshot, so removing files while looping over it is safe.
        for (const string& name : ownedBy(sourceId)) {
            // Remove and re-add, rather than just relabelling the owner, so remove and add
            // update BOTH users' `used` totals.
            // Always succeeds: the name was just freed and the capacity was added above.
            int size = remove(name);
            add(name, size, targetId);
        }
        users.erase(sourceId);
        backups.erase(sourceId); // a merge doesn't carry the source's backup over
        return remaining(targetId);
    }

    // -- Level 4 ------------------------------------------------------------------------
    // Snapshot the user's files, replacing any earlier backup; return the file count.
    optional<int> backupUser(int timestamp, string userId) {
        if (!users.contains(userId)) return nullopt;
        // Copy the names and sizes, not pointers into `files`: files deleted or added later must
        // not change the backup. Assigning replaces any earlier backup.
        vector<pair<string, int>> saved;
        for (const string& name : ownedBy(userId)) saved.emplace_back(name, files.at(name).size);
        backups[userId] = saved;
        return saved.size();
    }

    // Replace the user's files with their latest backup; return the number restored.
    optional<int> restoreUser(int timestamp, string userId) {
        if (!users.contains(userId)) return nullopt;
        // Two phases. First delete ALL of the user's current files: that frees their capacity,
        // and frees names that are about to come back from the backup.
        for (const string& name : ownedBy(userId)) remove(name);
        // With no backup this just empties the user's files and returns 0.
        auto backup = backups.find(userId);
        if (backup == backups.end()) return 0;
        // Then re-add from the backup. add can still refuse a file, for example when another
        // user has taken its name since, so count only the ones that went in.
        int restored = 0;
        for (const auto& [name, size] : backup->second) {
            if (add(name, size, userId)) restored++;
        }
        return restored;
    }
};
