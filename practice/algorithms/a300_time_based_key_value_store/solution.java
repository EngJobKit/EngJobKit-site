import java.util.*;

class TimeMap {
    // For each key, its timestamps and values side by side. Timestamps grow with every set
    // call, so appending keeps each key's timestamps sorted.
    private final Map<String, List<Integer>> times = new HashMap<>();
    private final Map<String, List<String>> values = new HashMap<>();

    public TimeMap() {}

    public void set(String key, String value, int timestamp) {
        times.computeIfAbsent(key, k -> new ArrayList<>()).add(timestamp);
        values.computeIfAbsent(key, k -> new ArrayList<>()).add(value);
    }

    public String get(String key, int timestamp) {
        List<Integer> t = times.get(key);
        if (t == null) return "";
        // Binary search for the first timestamp after the one asked for: lo ends there.
        int lo = 0, hi = t.size();
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (t.get(mid) <= timestamp) lo = mid + 1;
            else hi = mid;
        }
        // The entry just before it is the latest at or before the requested time, if any.
        return lo > 0 ? values.get(key).get(lo - 1) : "";
    }
}
