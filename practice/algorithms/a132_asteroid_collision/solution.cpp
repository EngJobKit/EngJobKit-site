#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<int> asteroidCollision(vector<int>& asteroids) {
        // The survivors so far, left to right: some left-movers, then some right-movers. A vector
        // used as a stack (back() is the top) is also the answer when the loop ends.
        vector<int> survivors;
        for (int rock : asteroids) {
            bool alive = true;
            // Only a rock moving left can hit anything. It meets the survivors nearest first,
            // which is the top of the stack, for as long as they are moving right.
            while (alive && rock < 0 && !survivors.empty() && survivors.back() > 0) {
                int top = survivors.back();
                if (top <= -rock) survivors.pop_back();  // the top is no bigger: it explodes
                if (top >= -rock) alive = false;  // the top is no smaller: the rock explodes
            }
            if (alive) survivors.push_back(rock);
        }
        return survivors;
    }
};
