#include <bits/stdc++.h>
using namespace std;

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
    // One transaction's changes. A key maps to its new value, or to nullopt, the tombstone: "this
    // transaction deleted it". A key that isn't in the map at all is a third case: "this layer
    // doesn't mention the key". So always use find on a layer. layer[key] would add a nullopt for
    // an unknown key, and that is a deletion.
    using Layer = unordered_map<string, optional<string>>;

    map<string, string> base; // what exists once every open transaction has committed
    vector<Layer> layers; // open transactions, innermost last
    // key -> (timestamp, value) in time order, for permanent changes only. nullopt records a
    // deletion.
    unordered_map<string, vector<pair<int, optional<string>>>> history;

    // -- helpers: reads go through lookup/view, writes through write --------------------
    optional<string> lookup(const string& key) const {
        for (auto layer = layers.rbegin(); layer != layers.rend(); ++layer) {
            // Return whatever the layer says, value or tombstone. A tombstone must END the
            // search, so that a value in a lower layer can never show through a deletion above it.
            auto it = layer->find(key);
            if (it != layer->end()) return it->second;
        }
        auto it = base.find(key);
        if (it == base.end()) return nullopt;
        return it->second;
    }

    map<string, string> view() const {
        // Everything visible right now, sorted by key. Start from a copy of the base, then apply
        // the layers from the outermost to the innermost, so inner layers override outer ones. A
        // tombstone erases what the layers below it put there, and a layer further in can still
        // add the key back.
        // count and listKeys both use this one view, so they cannot disagree with get.
        map<string, string> merged = base;
        for (const Layer& layer : layers) {
            for (const auto& [key, value] : layer) {
                if (value) {
                    merged[key] = *value;
                } else {
                    merged.erase(key);
                }
            }
        }
        return merged;
    }

    // Set (value) or delete (nullopt) in the innermost layer, or permanently if none is open.
    void write(int timestamp, const string& key, const optional<string>& value) {
        if (layers.empty()) {
            applyToBase(timestamp, key, value);
        } else {
            // Inside a transaction a delete is recorded as a tombstone, not by erasing the key.
            layers.back()[key] = value;
        }
    }

    void applyToBase(int timestamp, const string& key, const optional<string>& value) {
        // The only code that touches permanent storage, so also the only code that logs history.
        // erase tolerates a key that is not in the base: for example a key that was created and
        // deleted inside the same transaction still arrives here as a deletion.
        if (value) {
            base[key] = *value;
        } else {
            base.erase(key);
        }
        history[key].emplace_back(timestamp, value);
    }

public:
    TransactionalKV() {
    }

    // -- Level 1 ------------------------------------------------------------------------
    // Set or overwrite a key.
    void set(int timestamp, string key, string value) {
        write(timestamp, key, value);
    }

    // Return the key's value, or nullopt if it is missing.
    optional<string> get(int timestamp, string key) {
        return lookup(key);
    }

    // Remove the key; return false if it doesn't exist.
    bool delete_(int timestamp, string key) {
        // nullopt means "missing or already deleted at this nesting depth". An optional holding
        // "" still counts as a value, so a key set to the empty string can be deleted.
        if (!lookup(key)) return false;
        write(timestamp, key, nullopt);
        return true;
    }

    // -- Level 2 ------------------------------------------------------------------------
    // Return how many keys currently hold value.
    int count(int timestamp, string value) {
        int matches = 0;
        for (const auto& [key, held] : view()) {
            if (held == value) matches++;
        }
        return matches;
    }

    // Return the keys starting with prefix, sorted ascending, as "k1, k2" ("" if none).
    string listKeys(int timestamp, string prefix) {
        // Collect first, then join. Testing `out.empty()` to decide on the comma would go wrong
        // if a key could be the empty string.
        vector<string> keys;
        for (const auto& [key, value] : view()) { // a map iterates in key order
            if (key.starts_with(prefix)) keys.push_back(key);
        }
        string out;
        for (size_t i = 0; i < keys.size(); i++) {
            if (i > 0) out += ", ";
            out += keys[i];
        }
        return out;
    }

    // -- Level 3 ------------------------------------------------------------------------
    // Open a transaction; transactions can nest.
    void begin(int timestamp) {
        // A new, empty layer. Nothing is copied, so begin is cheap however large the store is.
        layers.emplace_back();
    }

    // Merge the innermost transaction into its parent (or permanent storage); false if none.
    bool commit(int timestamp) {
        if (layers.empty()) return false;
        // Move the layer out before popping it. A reference to back() would dangle afterwards.
        Layer top = std::move(layers.back());
        layers.pop_back();
        for (const auto& [key, value] : top) {
            // With the layer popped, write does the right thing in both cases.
            // Inner commit: it writes to the parent layer. Tombstones go there too, so a delete
            // made here still hides the parent's value. Nothing is permanent yet.
            // Outermost commit: the changes become permanent. Each one is logged at the COMMIT
            // timestamp, not at the time of the original set or delete.
            write(timestamp, key, value);
        }
        return true;
    }

    // Discard the innermost transaction's changes; return false if none is open.
    bool rollback(int timestamp) {
        if (layers.empty()) return false;
        // Dropping the layer discards its sets and deletes. Nothing from it ever reached the
        // base or the history, so there is nothing else to undo.
        layers.pop_back();
        return true;
    }

    // -- Level 4 ------------------------------------------------------------------------
    // Return the key's value in permanent storage right after all operations at timeAt.
    optional<string> getAt(int timestamp, string key, int timeAt) {
        auto it = history.find(key);
        if (it == history.end()) return nullopt;
        const auto& changes = it->second; // a reference, so the history isn't copied
        // upper_bound finds the first change with timestamp > timeAt, so the one just before it is
        // the latest change at or before timeAt. If there is none before it, nothing had happened
        // to this key yet, so nullopt. A recorded deletion is also nullopt.
        auto next = upper_bound(changes.begin(), changes.end(), timeAt,
                                [](int time, const auto& change) { return time < change.first; });
        if (next == changes.begin()) return nullopt;
        return prev(next)->second;
    }
};
