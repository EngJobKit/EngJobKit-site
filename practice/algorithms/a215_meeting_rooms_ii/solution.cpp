#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int minMeetingRooms(vector<vector<int>>& intervals) {
        // Book the meetings in order of start time, the way the day unfolds. Sorting a copy
        // leaves the caller's order alone.
        vector<vector<int>> meetings = intervals;
        sort(meetings.begin(), meetings.end());

        // One entry per room: the time its latest meeting ends. greater<int> makes it a
        // min-heap, so the room that frees up first is on top, and it is the only room a new
        // meeting needs to look at.
        priority_queue<int, vector<int>, greater<int>> rooms;
        for (const vector<int>& meeting : meetings) {
            int start = meeting[0], end = meeting[1];
            if (!rooms.empty() && rooms.top() <= start) {
                rooms.pop();  // the earliest room is free by now: reuse it
            }
            rooms.push(end);  // either the reused room or a new one, busy until `end`
        }
        return rooms.size();  // rooms are reused, never closed
    }
};
