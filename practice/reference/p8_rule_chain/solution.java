import java.util.*;
import java.util.function.Function;

// Design in brief
// ---------------
// - Every rule has one shape: a mode and the names it refers to. "Follow rule X" is an "all" of
//   one member, so plain and combined rules share one traversal.
// - Resolving is a depth-first search that keeps two things apart: `path` (names being resolved
//   right now, so meeting one again is a loop) and `done` (finished names, whose answer is reused).
// - Rules are never edited in place. Each change appends a new version with its timestamp, so
//   resolving in the past is the same search with a different lookup.

class RuleEngine {
    // mode is "pass" or "fail" when refs is empty, else "all" or "any". A record's fields can't be
    // reassigned, and nothing here changes a refs list, so old versions stay as they were.
    private record Rule(String mode, List<String> refs) {}

    // One entry in a rule's history. A null rule marks a deletion.
    private record Version(int timestamp, Rule rule) {}

    // The rules as they are now. A TreeMap keeps the names sorted, which is the order every
    // method that lists names has to return them in.
    private final TreeMap<String, Rule> rules = new TreeMap<>();
    private final Map<String, List<Version>> history = new HashMap<>(); // in time order

    public RuleEngine() {
    }

    // -- helpers ------------------------------------------------------------------------
    private static boolean isFinal(String result) {
        return result.equals("pass") || result.equals("fail");
    }

    private static Rule plain(String result) {
        return isFinal(result)
                ? new Rule(result, new ArrayList<>())
                : new Rule("all", new ArrayList<>(Arrays.asList(result)));
    }

    // `lookup` gives the rule with a name, or null if there is none. Passing it in is what lets
    // resolve and resolveAt share this search.
    private static String outcome(String name, Function<String, Rule> lookup,
            Map<String, String> done, Set<String> path) {
        if (done.containsKey(name)) return done.get(name);
        if (path.contains(name)) return "cycle"; // back to a rule we are still inside: a loop
        Rule rule = lookup.apply(name);
        if (rule == null) return "missing";
        if (rule.refs().isEmpty()) return rule.mode();
        path.add(name);
        // Evaluate every member before combining: even an "any" is invalid if one branch is broken.
        List<String> results = new ArrayList<>();
        for (String ref : rule.refs()) results.add(outcome(ref, lookup, done, path));
        path.remove(name); // `path` is only the active branch, not every rule visited so far
        String outcome;
        if (results.contains("cycle")) {
            outcome = "cycle";
        } else if (results.contains("missing")) {
            outcome = "missing";
        } else {
            // Only "pass" and "fail" are left. "all" fails on any "fail"; "any" needs one "pass".
            boolean passes = rule.mode().equals("all")
                    ? !results.contains("fail")
                    : results.contains("pass");
            outcome = passes ? "pass" : "fail";
        }
        done.put(name, outcome);
        return outcome;
    }

    private void store(int timestamp, String name, Rule rule) {
        // The only place that writes, so the current rules and the history always agree.
        if (rule == null) {
            rules.remove(name);
        } else {
            rules.put(name, rule);
        }
        history.computeIfAbsent(name, n -> new ArrayList<>()).add(new Version(timestamp, rule));
    }

    // Every name that `start` refers to, directly or through other rules. `start` itself is in
    // there only if it can reach itself.
    private Set<String> reachable(String start) {
        Set<String> seen = new HashSet<>();
        Deque<String> stack = new ArrayDeque<>(rules.get(start).refs());
        while (!stack.isEmpty()) {
            String name = stack.pop();
            // add returns false for a name that was already there, so loops end here.
            if (seen.add(name) && rules.containsKey(name)) {
                for (String ref : rules.get(name).refs()) stack.push(ref);
            }
        }
        return seen;
    }

    // -- Level 1 ------------------------------------------------------------------------
    /** Add a rule; return false if the name is taken or is "pass" or "fail". */
    public boolean addRule(int timestamp, String name, String result) {
        if (rules.containsKey(name) || isFinal(name)) return false;
        store(timestamp, name, plain(result));
        return true;
    }

    /** Replace a rule's result; return false for a missing rule. */
    public boolean setResult(int timestamp, String name, String result) {
        if (!rules.containsKey(name)) return false;
        store(timestamp, name, plain(result));
        return true;
    }

    /** Return "pass", "fail", "missing" or "cycle"; null if name isn't a rule. */
    public String resolve(int timestamp, String name) {
        if (!rules.containsKey(name)) return null;
        return outcome(name, rules::get, new HashMap<>(), new HashSet<>());
    }

    // -- Level 2 ------------------------------------------------------------------------
    /** Remove a rule; return false for a missing rule. */
    public boolean deleteRule(int timestamp, String name) {
        if (!rules.containsKey(name)) return false;
        store(timestamp, name, null);
        return true;
    }

    /** Return true if every rule refers only to existing rules. */
    public boolean isValid(int timestamp) {
        for (Rule rule : rules.values()) {
            for (String ref : rule.refs()) {
                if (!rules.containsKey(ref)) return false;
            }
        }
        return true;
    }

    /** Return true if every rule resolves to "pass". */
    public boolean isEligible(int timestamp) {
        // `done` is safe to share because the rules stay fixed during this check; starting from
        // every rule also covers components that aren't connected to each other.
        Map<String, String> done = new HashMap<>();
        for (String name : rules.keySet()) {
            if (!outcome(name, rules::get, done, new HashSet<>()).equals("pass")) return false;
        }
        return true;
    }

    /** Return the names of rules that are part of a loop, sorted, joined with ", ". */
    public String loopRules(int timestamp) {
        // On a loop means "can reach itself". Rules that only lead into a loop can't.
        List<String> found = new ArrayList<>();
        for (String name : rules.keySet()) {
            if (reachable(name).contains(name)) found.add(name);
        }
        return String.join(", ", found); // already sorted: that is how a TreeMap iterates
    }

    // -- Level 3 ------------------------------------------------------------------------
    /** Add an "all" or "any" rule over members; return false for invalid input. */
    public boolean addGroup(int timestamp, String name, String mode, String[] members) {
        if (rules.containsKey(name) || isFinal(name)) return false;
        if (!mode.equals("all") && !mode.equals("any")) return false;
        if (members.length == 0) return false;
        for (String member : members) {
            if (isFinal(member)) return false;
        }
        // Copied into a list of our own: Arrays.asList alone is only a view of the caller's array,
        // so a later change to that array would change the rule, and its history too.
        store(timestamp, name, new Rule(mode, new ArrayList<>(Arrays.asList(members))));
        return true;
    }

    // -- Level 4 ------------------------------------------------------------------------
    /** Return the other rules that depend on name, sorted, joined with ", ". */
    public String dependents(int timestamp, String name) {
        List<String> found = new ArrayList<>();
        for (String other : rules.keySet()) {
            if (!other.equals(name) && reachable(other).contains(name)) found.add(other);
        }
        return String.join(", ", found);
    }

    /** Return what resolve gave for name at time `at`; null if it wasn't a rule then. */
    public String resolveAt(int timestamp, String name, int at) {
        if (ruleAt(name, at) == null) return null;
        return outcome(name, wanted -> ruleAt(wanted, at), new HashMap<>(), new HashSet<>());
    }

    // The rule called `name` as it was at time `at`, or null if there was none.
    private Rule ruleAt(String name, int at) {
        List<Version> versions = history.getOrDefault(name, new ArrayList<>());
        // Histories are in time order, so binary search for the position after the last version
        // with timestamp <= at. `<=` includes a change made exactly at `at`.
        int lo = 0;
        int hi = versions.size();
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (versions.get(mid).timestamp() <= at) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        return lo == 0 ? null : versions.get(lo - 1).rule(); // null as well if it was deleted
    }
}
