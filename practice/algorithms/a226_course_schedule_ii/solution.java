import java.util.*;

class Solution {
    public int[] findOrder(int numCourses, int[][] prerequisites) {
        // Kahn's algorithm: keep taking a course whose prerequisites have all been taken.
        // unlocks[b] lists the courses that need b, and missing[a] counts the prerequisites of a
        // not taken yet. One entry per course, so courses that appear in no pair are covered too.
        List<List<Integer>> unlocks = new ArrayList<>();
        for (int c = 0; c < numCourses; c++) unlocks.add(new ArrayList<>());
        int[] missing = new int[numCourses];
        for (int[] pair : prerequisites) {
            unlocks.get(pair[1]).add(pair[0]);
            missing[pair[0]]++;
        }

        // The courses with nothing missing can be taken right away.
        ArrayDeque<Integer> ready = new ArrayDeque<>();
        for (int c = 0; c < numCourses; c++) {
            if (missing[c] == 0) ready.add(c);
        }
        int[] order = new int[numCourses];
        int taken = 0;
        while (!ready.isEmpty()) {
            int course = ready.poll();
            order[taken++] = course; // every prerequisite of course is already in order
            // Taking course can only make the courses it unlocks ready, so only check those.
            for (int next : unlocks.get(course)) {
                if (--missing[next] == 0) ready.add(next);
            }
        }

        // A course on a cycle, or after one, never reaches 0 missing, so it is never taken.
        // Then no complete order exists: return an empty array rather than the partial one.
        return taken == numCourses ? order : new int[0];
    }
}
