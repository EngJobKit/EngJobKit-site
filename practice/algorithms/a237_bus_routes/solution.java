import java.util.*;

class Solution {
    public int numBusesToDestination(int[][] routes, int source, int target) {
        if (source == target) return 0; // already there: no bus needed

        // Search over buses: two buses are neighbours when they share a stop. To find a bus's
        // neighbours, map every stop to the buses that stop there.
        Map<Integer, List<Integer>> busesAt = new HashMap<>();
        for (int bus = 0; bus < routes.length; bus++) {
            for (int stop : routes[bus]) {
                busesAt.computeIfAbsent(stop, k -> new ArrayList<>()).add(bus);
            }
        }

        // Breadth-first search by levels: `level` holds the buses first reachable with `rides`
        // rides. Level 1 is every bus through the source stop.
        boolean[] taken = new boolean[routes.length];
        List<Integer> level = new ArrayList<>();
        List<Integer> atSource = busesAt.remove(source);
        if (atSource != null) {
            for (int bus : atSource) {
                taken[bus] = true;
                level.add(bus);
            }
        }

        for (int rides = 1; !level.isEmpty(); rides++) {
            List<Integer> nextLevel = new ArrayList<>();
            for (int bus : level) {
                for (int stop : routes[bus]) {
                    if (stop == target) return rides; // get off here
                    // The first visit to a stop queues every bus through it; remove the list so
                    // it is read only once, which keeps the search linear in the input.
                    List<Integer> others = busesAt.remove(stop);
                    if (others == null) continue;
                    for (int other : others) {
                        if (!taken[other]) {
                            taken[other] = true;
                            nextLevel.add(other);
                        }
                    }
                }
            }
            level = nextLevel;
        }
        return -1; // no chain of buses reaches the target
    }
}
