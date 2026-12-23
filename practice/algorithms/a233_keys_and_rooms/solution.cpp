#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool canVisitAllRooms(vector<vector<int>>& rooms) {
        // The keys make a directed graph: room i -> room j when room i holds key j. The rooms we
        // can open are exactly the rooms reachable from room 0, so search from it.
        vector<bool> seen(rooms.size(), false);
        seen[0] = true;  // room 0 is unlocked
        vector<int> stack{0};  // rooms to search: an explicit stack, no recursion needed
        size_t opened = 1;
        while (!stack.empty()) {
            int room = stack.back();
            stack.pop_back();
            for (int key : rooms[room]) {
                if (!seen[key]) {  // a new room: mark it now, so it is pushed only once
                    seen[key] = true;
                    opened++;
                    stack.push_back(key);
                }
            }
        }
        return opened == rooms.size();
    }
};
