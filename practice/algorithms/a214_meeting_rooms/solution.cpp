#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool canAttendMeetings(vector<vector<int>>& intervals) {
        // In order of start time, a clash always shows up between two neighbours: if a meeting
        // clashes with any earlier one, it clashes with the meeting just before it.
        // Sorting a copy leaves the caller's order alone.
        vector<vector<int>> meetings = intervals;
        sort(meetings.begin(), meetings.end(),
             [](const vector<int>& a, const vector<int>& b) { return a[0] < b[0]; });
        for (size_t i = 1; i < meetings.size(); i++) {
            // Strictly before: starting at the moment the previous meeting ends is fine.
            if (meetings[i][0] < meetings[i - 1][1]) return false;
        }
        return true;  // also covers zero or one meeting
    }
};
