#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int carFleet(int target, vector<int>& position, vector<int>& speed) {
        int n = position.size();
        // Only the cars ahead can slow a car down, so go from the car nearest the destination
        // backwards. Pairs sort by their first member, the position.
        vector<pair<int, int>> cars(n);
        for (int i = 0; i < n; i++) cars[i] = {position[i], speed[i]};
        sort(cars.begin(), cars.end(), greater<>());  // nearest the destination first

        int fleets = 0;
        double ahead = 0;  // when the fleet just ahead arrives: the latest arrival so far
        for (auto [pos, spd] : cars) {
            double solo = double(target - pos) / spd;  // hours on an empty road
            if (solo > ahead) {
                // It can't reach the fleet ahead before the destination: a new fleet.
                fleets++;
                ahead = solo;
            }
            // Otherwise it catches up, at the destination at the latest, and joins that fleet.
            // Equal fractions give equal doubles, so "exactly at the destination" works.
        }
        return fleets;
    }
};
