import java.util.*;

// Design in brief
// ---------------
// - Each metric keeps its events sorted by event time, so any window is a suffix found by
//   binary search. Queries only read: a short window must not remove anything.
// - Retention is the one thing that deletes. Every access goes through held, which first drops
//   what has expired, so expiry can be lazy without anyone being able to tell.
// - Ids for recordUnique are kept apart from the events, so they outlive them.

class MetricTracker {
    private record Event(int time, int value) {}

    private final Map<String, List<Event>> events = new HashMap<>(); // sorted by event time
    private final Map<String, Integer> retention = new HashMap<>();
    private final Set<String> seenIds = new HashSet<>();

    public MetricTracker() {
    }

    // -- helpers ------------------------------------------------------------------------
    // How many events happened at or before `time`, which is also the index of the first event
    // after it. Collections.binarySearch won't do: with equal times it may land on any of them.
    private static int countUpTo(List<Event> events, int time) {
        int lo = 0;
        int hi = events.size();
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (events.get(mid).time() <= time) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        return lo;
    }

    // The metric's events that still exist at `now`, oldest first. This is the stored list itself,
    // not a copy, so callers must only read it.
    private List<Event> held(String metric, int now) {
        List<Event> list = events.get(metric);
        if (list == null) return new ArrayList<>();
        Integer keep = retention.get(metric); // null if never set; unboxing it then would throw
        if (keep != null) {
            // Retention is exclusive at the cutoff: discard events at or before now - keep.
            // Since the list is sorted, binary search finds the expired prefix in one step.
            // subList is a view, so clearing it removes those events from the list itself.
            list.subList(0, countUpTo(list, now - keep)).clear();
        }
        return list;
    }

    private List<Integer> values(String metric, int now, int window) {
        List<Event> list = held(metric, now);
        // The query window is (now - window, now]; exclude an event exactly on its left edge.
        int start = countUpTo(list, now - window);
        List<Integer> values = new ArrayList<>();
        for (Event event : list.subList(start, list.size())) values.add(event.value());
        return values;
    }

    private void insert(String metric, int eventTime, int value) {
        // Inserting after every event at or before eventTime keeps the order when a late event
        // belongs in the middle. An event that happens now goes at the end.
        List<Event> list = events.computeIfAbsent(metric, m -> new ArrayList<>());
        list.add(countUpTo(list, eventTime), new Event(eventTime, value));
    }

    // -- Level 1 ------------------------------------------------------------------------
    /** Record an event now; return how many events are held for the metric. */
    public int record_(int timestamp, String metric, int value) {
        insert(metric, timestamp, value);
        return held(metric, timestamp).size();
    }

    /** Return how many of the metric's events are in the window. */
    public int count(int timestamp, String metric, int window) {
        return values(metric, timestamp, window).size();
    }

    /** Return the mean value in the window, rounded down, or null if it is empty. */
    public Integer average(int timestamp, String metric, int window) {
        List<Integer> values = values(metric, timestamp, window);
        if (values.isEmpty()) return null;
        // A long, because three values of 10^9 already overflow an int. The mean itself fits.
        long sum = 0;
        for (int value : values) sum += value;
        // Integer division drops the fraction, which rounds down because values are never negative.
        return (int) (sum / values.size());
    }

    // -- Level 2 ------------------------------------------------------------------------
    /** Return the smallest value in the window, or null if it is empty. */
    public Integer minimum(int timestamp, String metric, int window) {
        List<Integer> values = values(metric, timestamp, window);
        return values.isEmpty() ? null : Collections.min(values); // min throws on an empty list
    }

    /** Return the largest value in the window, or null if it is empty. */
    public Integer maximum(int timestamp, String metric, int window) {
        List<Integer> values = values(metric, timestamp, window);
        return values.isEmpty() ? null : Collections.max(values);
    }

    // One line of the ranking.
    private record Busy(String metric, int total) {}

    /** Return up to n busiest metrics as "api(3), db(1)", most events first, then name. */
    public String topMetrics(int timestamp, int n, int window) {
        List<Busy> ranked = new ArrayList<>();
        // Dropping expired events shortens a metric's list but doesn't add or remove any map
        // entry, so it is safe while looping over the keys.
        for (String metric : events.keySet()) {
            int total = values(metric, timestamp, window).size();
            if (total > 0) ranked.add(new Busy(metric, total));
        }
        ranked.sort((a, b) -> a.total() != b.total()
                ? Integer.compare(b.total(), a.total())
                : a.metric().compareTo(b.metric()));
        List<String> parts = new ArrayList<>();
        for (int i = 0; i < Math.min(n, ranked.size()); i++) {
            parts.add(ranked.get(i).metric() + "(" + ranked.get(i).total() + ")");
        }
        return String.join(", ", parts);
    }

    // -- Level 3 ------------------------------------------------------------------------
    /** Return the nearest-rank pth percentile in the window, or null. */
    public Integer percentile(int timestamp, String metric, int window, int p) {
        List<Integer> values = values(metric, timestamp, window); // our own copy, safe to sort
        if (values.isEmpty() || p < 1 || p > 100) return null;
        Collections.sort(values);
        int rank = (p * values.size() + 99) / 100; // p * k / 100 rounded up, without doubles
        return values.get(rank - 1); // ranks count from 1
    }

    /** Record an event that happened at eventTime; return false if it can't be kept. */
    public boolean recordAt(int timestamp, String metric, int eventTime, int value) {
        Integer keep = retention.get(metric);
        // Reject future events and events that would be expired immediately on the next read.
        if (eventTime > timestamp || (keep != null && eventTime <= timestamp - keep)) return false;
        insert(metric, eventTime, value);
        return true;
    }

    // -- Level 4 ------------------------------------------------------------------------
    /** Discard events once they are retention old; return false if retention <= 0. */
    public boolean setRetention(int timestamp, String metric, int retention) {
        if (retention <= 0) return false;
        // Apply the OLD setting up to now first: what expired under it must not come back
        // just because the new one is longer.
        held(metric, timestamp);
        this.retention.put(metric, retention); // `this.`: the parameter hides the field
        held(metric, timestamp);
        return true;
    }

    /** Record an event unless eventId was already used; return whether it was recorded. */
    public boolean recordUnique(int timestamp, String eventId, String metric, int value) {
        // Keep ids independently of retained events: expiry must not make an id reusable.
        // add returns false if the id was already there.
        if (!seenIds.add(eventId)) return false;
        record_(timestamp, metric, value);
        return true;
    }
}
