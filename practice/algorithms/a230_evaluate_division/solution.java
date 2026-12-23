import java.util.*;

class Solution {
    public double[] calcEquation(String[][] equations, double[] values, String[][] queries) {
        // A weighted graph: graph[a][b] is the value of a / b. Each fact gives an edge both ways,
        // since a / b = v also says b / a = 1 / v.
        Map<String, Map<String, Double>> graph = new HashMap<>();
        for (int i = 0; i < equations.length; i++) {
            String a = equations[i][0], b = equations[i][1];
            graph.computeIfAbsent(a, k -> new HashMap<>()).put(b, values[i]);
            graph.computeIfAbsent(b, k -> new HashMap<>()).put(a, 1 / values[i]);
        }

        double[] answers = new double[queries.length];
        for (int j = 0; j < queries.length; j++) {
            answers[j] = ratio(graph, queries[j][0], queries[j][1]);
        }
        return answers;
    }

    // start / goal, or -1.0 if the facts don't determine it.
    private double ratio(Map<String, Map<String, Double>> graph, String start, String goal) {
        // A variable no equation mentions: nothing is known about it, not even x / x.
        if (!graph.containsKey(start) || !graph.containsKey(goal)) return -1.0;

        // BFS from start, carrying for every variable x reached the value of start / x.
        // Moving along an edge x -> y multiplies by x / y. The facts are consistent, so every
        // path gives the same product, and each variable needs visiting only once.
        Map<String, Double> found = new HashMap<>();
        found.put(start, 1.0);
        ArrayDeque<String> queue = new ArrayDeque<>();
        queue.add(start);
        while (!queue.isEmpty()) {
            String x = queue.poll();
            if (x.equals(goal)) return found.get(x);
            for (Map.Entry<String, Double> edge : graph.get(x).entrySet()) {
                String y = edge.getKey();
                if (!found.containsKey(y)) {
                    found.put(y, found.get(x) * edge.getValue());
                    queue.add(y);
                }
            }
        }
        return -1.0; // goal is in a different group: no chain of facts links the two
    }
}
