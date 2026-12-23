import java.util.*;

class Solution {
    private final Map<String, PriorityQueue<String>> targets = new HashMap<>();
    private final LinkedList<String> route = new LinkedList<>();

    public List<String> findItinerary(String[][] tickets) {
        // targets.get(a) holds the destinations of the unused tickets out of a, smallest first.
        // A priority queue keeps repeated tickets as repeated entries.
        for (String[] t : tickets) {
            targets.computeIfAbsent(t[0], k -> new PriorityQueue<>()).add(t[1]);
        }
        visit("JFK");
        return route;
    }

    private void visit(String airport) {
        // Keep leaving by the smallest unused ticket; each call returns only when its walk is stuck.
        PriorityQueue<String> out = targets.get(airport);
        while (out != null && !out.isEmpty()) visit(out.poll());
        // Every ticket out of here is used: this airport comes after everything still to be added,
        // so the route is built from the end. addFirst saves reversing it afterwards.
        route.addFirst(airport);
    }
}
