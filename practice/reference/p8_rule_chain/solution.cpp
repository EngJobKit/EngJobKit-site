#include <bits/stdc++.h>
using namespace std;

// Design in brief
// ---------------
// - Every rule has one shape: a mode and the names it refers to. "Follow rule X" is an "all" of
//   one member, so plain and combined rules share one traversal.
// - Resolving is a depth-first search that keeps two things apart: `path` (names being resolved
//   right now, so meeting one again is a loop) and `done` (finished names, whose answer is reused).
// - Rules are never edited in place. Each change appends a new version with its timestamp, so
//   resolving in the past is the same search with a different lookup.

class RuleEngine {
    struct Rule {
        string mode; // "pass" or "fail" when refs is empty, else "all" or "any"
        vector<string> refs = {};
    };

    // Gives the rule with a name, or nullptr if there is none. Passing one of these in is what
    // lets resolve and resolveAt share one search. It returns a pointer into `rules` or `history`
    // rather than a copy; nothing changes either of them while a search is running.
    using Lookup = function<const Rule*(const string&)>;

    // The rules as they are now. A map keeps the names sorted, which is the order every method
    // that lists names has to return them in.
    map<string, Rule> rules;
    // name -> (timestamp, rule) in time order. nullopt marks a deletion.
    unordered_map<string, vector<pair<int, optional<Rule>>>> history;

    // -- helpers ------------------------------------------------------------------------
    static bool isFinal(const string& result) {
        return result == "pass" || result == "fail";
    }

    static Rule plain(const string& result) {
        return isFinal(result) ? Rule{result} : Rule{"all", {result}};
    }

    // `done` and `path` are references: every level of the recursion works on the same two.
    static string outcome(const string& name, const Lookup& lookup,
                          unordered_map<string, string>& done, unordered_set<string>& path) {
        auto known = done.find(name);
        if (known != done.end()) return known->second;
        if (path.contains(name)) return "cycle"; // back to a rule we are still inside: a loop
        const Rule* rule = lookup(name);
        if (!rule) return "missing";
        if (rule->refs.empty()) return rule->mode;
        path.insert(name);
        // Evaluate every member before combining: even an "any" is invalid if one branch is broken.
        unordered_set<string> results;
        for (const string& ref : rule->refs) results.insert(outcome(ref, lookup, done, path));
        path.erase(name); // `path` is only the active branch, not every rule visited so far
        string result;
        if (results.contains("cycle")) {
            result = "cycle";
        } else if (results.contains("missing")) {
            result = "missing";
        } else {
            // Only "pass" and "fail" are left. "all" fails on any "fail"; "any" needs one "pass".
            bool passes =
                rule->mode == "all" ? !results.contains("fail") : results.contains("pass");
            result = passes ? "pass" : "fail";
        }
        done[name] = result;
        return result;
    }

    // The lookup for "now".
    Lookup current() const {
        return [this](const string& name) -> const Rule* {
            auto it = rules.find(name);
            return it == rules.end() ? nullptr : &it->second;
        };
    }

    void store(int timestamp, const string& name, const optional<Rule>& rule) {
        // The only place that writes, so the current rules and the history always agree.
        if (rule) {
            rules[name] = *rule;
        } else {
            rules.erase(name);
        }
        history[name].emplace_back(timestamp, rule);
    }

    // Every name that `start` refers to, directly or through other rules. `start` itself is in
    // there only if it can reach itself.
    unordered_set<string> reachable(const string& start) const {
        unordered_set<string> seen;
        vector<string> stack = rules.at(start).refs;
        while (!stack.empty()) {
            string name = stack.back(); // a copy: pop_back destroys the original
            stack.pop_back();
            if (!seen.insert(name).second) continue; // seen before, so loops end here
            auto it = rules.find(name);
            if (it != rules.end()) {
                stack.insert(stack.end(), it->second.refs.begin(), it->second.refs.end());
            }
        }
        return seen;
    }

    static string join(const vector<string>& names) {
        string out;
        for (size_t i = 0; i < names.size(); i++) {
            if (i > 0) out += ", ";
            out += names[i];
        }
        return out;
    }

public:
    RuleEngine() {
    }

    // -- Level 1 ------------------------------------------------------------------------
    // Add a rule; return false if the name is taken or is "pass" or "fail".
    bool addRule(int timestamp, string name, string result) {
        if (rules.contains(name) || isFinal(name)) return false;
        store(timestamp, name, plain(result));
        return true;
    }

    // Replace a rule's result; return false for a missing rule.
    bool setResult(int timestamp, string name, string result) {
        if (!rules.contains(name)) return false;
        store(timestamp, name, plain(result));
        return true;
    }

    // Return "pass", "fail", "missing" or "cycle"; nullopt if name isn't a rule.
    optional<string> resolve(int timestamp, string name) {
        if (!rules.contains(name)) return nullopt;
        unordered_map<string, string> done;
        unordered_set<string> path;
        return outcome(name, current(), done, path);
    }

    // -- Level 2 ------------------------------------------------------------------------
    // Remove a rule; return false for a missing rule.
    bool deleteRule(int timestamp, string name) {
        if (!rules.contains(name)) return false;
        store(timestamp, name, nullopt);
        return true;
    }

    // Return true if every rule refers only to existing rules.
    bool isValid(int timestamp) {
        for (const auto& [name, rule] : rules) {
            for (const string& ref : rule.refs) {
                if (!rules.contains(ref)) return false;
            }
        }
        return true;
    }

    // Return true if every rule resolves to "pass".
    bool isEligible(int timestamp) {
        // `done` is safe to share because the rules stay fixed during this check; starting from
        // every rule also covers components that aren't connected to each other.
        unordered_map<string, string> done;
        unordered_set<string> path; // empty again after each call
        for (const auto& [name, rule] : rules) {
            if (outcome(name, current(), done, path) != "pass") return false;
        }
        return true;
    }

    // Return the names of rules that are part of a loop, sorted, joined with ", ".
    string loopRules(int timestamp) {
        // On a loop means "can reach itself". Rules that only lead into a loop can't.
        vector<string> found;
        for (const auto& [name, rule] : rules) {
            if (reachable(name).contains(name)) found.push_back(name);
        }
        return join(found); // already sorted: that is how a map iterates
    }

    // -- Level 3 ------------------------------------------------------------------------
    // Add an "all" or "any" rule over members; return false for invalid input.
    bool addGroup(int timestamp, string name, string mode, const vector<string>& members) {
        if (rules.contains(name) || isFinal(name)) return false;
        if (mode != "all" && mode != "any") return false;
        if (members.empty()) return false;
        for (const string& member : members) {
            if (isFinal(member)) return false;
        }
        store(timestamp, name, Rule{mode, members});
        return true;
    }

    // -- Level 4 ------------------------------------------------------------------------
    // Return the other rules that depend on name, sorted, joined with ", ".
    string dependents(int timestamp, string name) {
        vector<string> found;
        for (const auto& [other, rule] : rules) {
            if (other != name && reachable(other).contains(name)) found.push_back(other);
        }
        return join(found);
    }

    // Return what resolve gave for name at time `at`; nullopt if it wasn't a rule then.
    optional<string> resolveAt(int timestamp, string name, int at) {
        Lookup lookup = [this, at](const string& wanted) -> const Rule* {
            auto it = history.find(wanted);
            if (it == history.end()) return nullptr;
            const auto& versions = it->second;
            // Histories are in time order, so upper_bound finds the first version later than `at`.
            // The one before it is in force, including a change made exactly at `at`.
            auto next = upper_bound(versions.begin(), versions.end(), at,
                                    [](int time, const auto& v) { return time < v.first; });
            if (next == versions.begin()) return nullptr;
            const optional<Rule>& rule = prev(next)->second;
            return rule ? &*rule : nullptr; // nullopt: it had been deleted by then
        };
        if (!lookup(name)) return nullopt;
        unordered_map<string, string> done;
        unordered_set<string> path;
        return outcome(name, lookup, done, path);
    }
};
