import java.util.*;

class Solution {
    // The three states a course goes through during the depth-first search.
    private enum State {
        UNVISITED, // not reached yet
        VISITING, // on the current search path: its search has started but not finished
        DONE // fully explored, and no cycle is reachable from it
    }

    public boolean canFinish(int numCourses, int[][] prerequisites) {
        // The courses form a directed graph with an arrow b -> a for each pair [a, b]: "take b
        // before a". Every course can be finished exactly when this graph has no cycle.
        // One list per course (not a map of the courses that appear in a pair), so courses
        // without prerequisites are covered too.
        List<List<Integer>> unlocks = new ArrayList<>();
        for (int course = 0; course < numCourses; course++) unlocks.add(new ArrayList<>());
        for (int[] pair : prerequisites) {
            int course = pair[0], prereq = pair[1];
            unlocks.get(prereq).add(course);
        }

        State[] state = new State[numCourses];
        Arrays.fill(state, State.UNVISITED); // a new array of objects starts out all null

        // The graph may be in several disconnected pieces: start a search from every course
        // that no earlier search has reached.
        for (int course = 0; course < numCourses; course++) {
            if (state[course] == State.UNVISITED && hasCycle(course, unlocks, state)) return false;
        }
        return true;
    }

    /** Explores everything reachable from course; true if that includes a cycle. */
    private boolean hasCycle(int course, List<List<Integer>> unlocks, State[] state) {
        state[course] = State.VISITING;
        for (int next : unlocks.get(course)) {
            // An arrow back onto the current path closes a loop.
            if (state[next] == State.VISITING) return true;
            if (state[next] == State.UNVISITED && hasCycle(next, unlocks, state)) return true;
            // DONE: explored before and cycle-free. Reaching it again by another route is not a
            // cycle, and it needs no second look (this memo keeps the search linear).
        }
        state[course] = State.DONE;
        return false;
    }
}
