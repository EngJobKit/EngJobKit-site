#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int numBusesToDestination(vector<vector<int>>& routes, int source, int target) {
        if (source == target) return 0;  // already there: no bus needed

        // Search over buses: two buses are neighbours when they share a stop. To find a bus's
        // neighbours, map every stop to the buses that stop there.
        unordered_map<int, vector<int>> busesAt;
        for (int bus = 0; bus < (int)routes.size(); bus++) {
            for (int stop : routes[bus]) busesAt[stop].push_back(bus);
        }

        // Breadth-first search by levels: `level` holds the buses first reachable with `rides`
        // rides. Level 1 is every bus through the source stop.
        vector<bool> taken(routes.size(), false);
        vector<int> level;
        if (auto it = busesAt.find(source); it != busesAt.end()) {
            for (int bus : it->second) {
                taken[bus] = true;
                level.push_back(bus);
            }
            busesAt.erase(it);
        }

        for (int rides = 1; !level.empty(); rides++) {
            vector<int> nextLevel;
            for (int bus : level) {
                for (int stop : routes[bus]) {
                    if (stop == target) return rides;  // get off here
                    // The first visit to a stop queues every bus through it; erase the list so it
                    // is read only once, which keeps the search linear in the input.
                    auto it = busesAt.find(stop);
                    if (it == busesAt.end()) continue;
                    for (int other : it->second) {
                        if (!taken[other]) {
                            taken[other] = true;
                            nextLevel.push_back(other);
                        }
                    }
                    busesAt.erase(it);
                }
            }
            level.swap(nextLevel);
        }
        return -1;  // no chain of buses reaches the target
    }
};
