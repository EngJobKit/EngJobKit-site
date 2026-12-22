#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int scheduleCourse(vector<vector<int>>& courses) {
        // Earliest deadline first: any set of courses that can be taken on time can be taken in
        // lastDay order, so decide course by course in that order. Sort a copy: courses is a
        // reference, and sorting it would reorder the caller's vector.
        vector<vector<int>> byLastDay = courses;
        // The comparator takes its arguments by const reference (by value, every comparison would
        // copy two vectors) and must be strict: with <= the sort is undefined behaviour.
        sort(byLastDay.begin(), byLastDay.end(),
             [](const vector<int>& a, const vector<int>& b) { return a[1] < b[1]; });

        // The durations of the courses taken so far. priority_queue is a max-heap by default, so
        // the longest is on top.
        priority_queue<int> taken;
        int day = 0;  // the day on which the courses taken so far finish

        for (const vector<int>& course : byLastDay) {
            int duration = course[0], lastDay = course[1];
            taken.push(duration);
            day += duration;
            if (day > lastDay) {  // late (finishing exactly on lastDay is fine)
                // Drop the longest course taken so far, which may be this one. The count is the
                // same as before this course, every remaining course finishes no later than
                // before, and the total is as small as it can be for that count. One drop is
                // enough: the longest is at least as long as this course, so we finish no later
                // than the previous finishing day, which met an earlier deadline.
                day -= taken.top();
                taken.pop();  // pop returns nothing, so read top first
            }
        }
        return taken.size();
    }
};
