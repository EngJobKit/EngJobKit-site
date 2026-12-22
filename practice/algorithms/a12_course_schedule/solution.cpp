#include <bits/stdc++.h>
using namespace std;

class Solution {
    // The three states a course goes through during the depth-first search.
    enum class State {
        Unvisited,  // not reached yet
        Visiting,  // on the current search path: its search has started but not finished
        Done  // fully explored, and no cycle is reachable from it
    };

public:
    bool canFinish(int numCourses, vector<vector<int>>& prerequisites) {
        // The courses form a directed graph with an arrow b -> a for each pair [a, b]: "take b
        // before a". Every course can be finished exactly when this graph has no cycle.
        // One list per course (not a map of the courses that appear in a pair), so courses
        // without prerequisites are covered too.
        vector<vector<int>> unlocks(numCourses);
        for (const vector<int>& pair : prerequisites) {
            int course = pair[0], prereq = pair[1];
            unlocks[prereq].push_back(course);
        }

        vector<State> state(numCourses, State::Unvisited);

        // The graph may be in several disconnected pieces: start a search from every course
        // that no earlier search has reached.
        for (int course = 0; course < numCourses; course++) {
            if (state[course] == State::Unvisited && hasCycle(course, unlocks, state)) return false;
        }
        return true;
    }

private:
    // Explores everything reachable from course; true if that includes a cycle. Both vectors are
    // passed by reference: the calls must share one state, and copying the graph per call would
    // make the search quadratic.
    bool hasCycle(int course, const vector<vector<int>>& unlocks, vector<State>& state) {
        state[course] = State::Visiting;
        for (int next : unlocks[course]) {
            // An arrow back onto the current path closes a loop.
            if (state[next] == State::Visiting) return true;
            if (state[next] == State::Unvisited && hasCycle(next, unlocks, state)) return true;
            // Done: explored before and cycle-free. Reaching it again by another route is not a
            // cycle, and it needs no second look (this memo keeps the search linear).
        }
        state[course] = State::Done;
        return false;
    }
};
