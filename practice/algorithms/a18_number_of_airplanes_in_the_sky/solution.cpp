#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int countOfAirplanes(vector<vector<int>>& airplanes) {
        // Only takeoffs and landings change the number of planes in the sky, so turn every
        // flight into two events, {time, change}: +1 when it takes off, -1 when it lands.
        vector<pair<int, int>> events;
        events.reserve(2 * airplanes.size());
        for (const vector<int>& flight : airplanes) {
            int takeoff = flight[0], landing = flight[1];
            events.push_back({takeoff, 1});
            events.push_back({landing, -1});
        }

        // Sweep the events in time order. Pairs compare by first, then by second, so at equal
        // times {t, -1} sorts before {t, 1}: a plane landing at t leaves the sky before one taking
        // off at t is counted, and the count never reads higher than it really was.
        sort(events.begin(), events.end());

        int inSky = 0, most = 0;
        for (const auto& event : events) {
            inSky += event.second;
            most = max(most, inSky);
        }
        return most;
    }
};
