#include <bits/stdc++.h>
using namespace std;

// Design in brief
// ---------------
// - data: key -> field name -> Field{value, expiresAt}. Expiry is stored as an absolute time,
//   with infinity meaning "no TTL". Nothing is ever purged: an expired field stays in the map
//   and is simply ignored by live. One liveness rule, used by every read, means reads and
//   backups can never disagree about what exists.
// - A backup stores each field's REMAINING lifetime instead of its absolute expiry. Restoring
//   then restarts that remaining time from the restore moment, as the problem requires.

class InMemoryDB {
    struct Field {
        string value;
        // The field is alive while timestamp < expiresAt. A field set at 10 with ttl 5 has
        // expiresAt 15, so it is alive at 14 and gone at 15.
        // A double because infinity - timestamp is still infinity: fields without a TTL stay
        // without a TTL through a backup and a restore. LLONG_MAX as "never" would become an
        // ordinary number in the subtraction. A double holds every int-sized time exactly.
        double expiresAt = INFINITY;
    };
    using Fields = map<string, Field>; // a map, so fields come out sorted by name

    // A field in a backup, with the lifetime it had left at backup time.
    struct SavedField {
        string value;
        double timeLeft;
    };
    using Snapshot = unordered_map<string, map<string, SavedField>>; // key -> name -> field

    unordered_map<string, Fields> data;
    // (timestamp, snapshot) in call order. Timestamps strictly increase, so this is already
    // sorted by time and can be binary searched. Restores never remove backups.
    vector<pair<int, Snapshot>> backups;

    // -- helpers ------------------------------------------------------------------------
    // The one liveness filter: every read goes through it, nothing is purged eagerly.
    Fields live(int timestamp, const string& key) const {
        // A filtered copy: callers can loop over it freely, but to change data they must go
        // through `data`.
        Fields alive;
        auto it = data.find(key); // not data[key], which would add an empty key on every read
        if (it == data.end()) return alive;
        for (const auto& [name, f] : it->second) {
            if (timestamp < f.expiresAt) alive.emplace(name, f);
        }
        return alive;
    }

    static string format(const Fields& fields) {
        // "name(value), ..." sorted by field name. An empty map gives "".
        string out;
        for (const auto& [name, f] : fields) {
            if (!out.empty()) out += ", ";
            out += name + "(" + f.value + ")";
        }
        return out;
    }

public:
    InMemoryDB() {
    }

    // -- Level 1 ------------------------------------------------------------------------
    // Set the field, creating the key if needed and overwriting any existing value.
    void set(int timestamp, string key, string field, string value) {
        // Here operator[] is what we want: it creates the key if it is new.
        // A brand-new Field replaces the old one completely, so a plain set also clears any
        // earlier TTL: the new Field has expiresAt = INFINITY.
        data[key][field] = Field{value};
    }

    // Return the field's value, or nullopt if the key or field doesn't exist.
    optional<string> get(int timestamp, string key, string field) {
        // An expired field is just absent from live, so it reads as missing.
        // The copy needs a name: an iterator into live(...) itself would dangle, because that
        // temporary is destroyed at the end of the line.
        Fields fields = live(timestamp, key);
        auto it = fields.find(field);
        if (it == fields.end()) return nullopt;
        return it->second.value;
    }

    // Remove the field; return false if it doesn't exist.
    bool delete_(int timestamp, string key, string field) {
        // Test against live, not `data`: an expired field already counts as gone.
        if (!live(timestamp, key).contains(field)) return false;
        Fields& fields = data.at(key); // a reference to the real fields, not a copy
        fields.erase(field);
        if (fields.empty()) data.erase(key); // so that empty keys don't pile up
        return true;
    }

    // -- Level 2 ------------------------------------------------------------------------
    // Return the key's fields as "field1(value1), field2(value2)", sorted by field name.
    string scan(int timestamp, string key) {
        return format(live(timestamp, key));
    }

    // Like scan, limited to fields whose names start with prefix.
    string scanByPrefix(int timestamp, string key, string prefix) {
        Fields matching = live(timestamp, key); // filter for liveness first, then for the prefix
        erase_if(matching, [&](const auto& entry) { return !entry.first.starts_with(prefix); });
        return format(matching);
    }

    // -- Level 3 ------------------------------------------------------------------------
    // Set a field that is alive while timestamp < setAt + ttl, where setAt is this call's time.
    void setWithTtl(int timestamp, string key, string field, string value, int ttl) {
        // Same as set, plus an absolute expiry. Nothing else in the class needs to change: live
        // already honours expiresAt everywhere. Converting first makes the sum a double, so a
        // huge ttl can't overflow an int.
        data[key][field] = Field{value, (double)timestamp + ttl};
    }

    // -- Level 4 ------------------------------------------------------------------------
    // Save the whole database; return the number of keys with at least one live field.
    int backup(int timestamp) {
        Snapshot snapshot;
        for (const auto& [key, fields] : data) {
            for (const auto& [name, f] : live(timestamp, key)) {
                // Remaining lifetime = expiresAt - now. snapshot[key] is only created when there
                // is a live field to save, so keys whose fields have all expired are neither
                // saved nor counted.
                snapshot[key][name] = SavedField{f.value, f.expiresAt - timestamp};
            }
        }
        int saved = snapshot.size();
        backups.emplace_back(timestamp, std::move(snapshot)); // moved: no need for a second copy
        return saved;
    }

    // Replace the database with the latest backup made at or before timestampToRestore.
    void restore(int timestamp, int timestampToRestore) {
        // upper_bound finds the first backup made after timestampToRestore, so the one before it
        // is the latest at or before that time. The problem guarantees one exists.
        auto next = upper_bound(backups.begin(), backups.end(), timestampToRestore,
                                [](int time, const auto& backup) { return time < backup.first; });
        const Snapshot& snapshot = prev(next)->second; // a reference: only read, never changed
        // Everything written since the backup is replaced. The strings are copied into new
        // Fields, so later writes can never reach into the stored backup.
        data.clear();
        for (const auto& [key, fields] : snapshot) {
            for (const auto& [name, saved] : fields) {
                // The expiry is rebuilt from the RESTORE call's timestamp plus the remaining
                // lifetime the field had at backup time.
                data[key][name] = Field{saved.value, timestamp + saved.timeLeft};
            }
        }
    }
};
