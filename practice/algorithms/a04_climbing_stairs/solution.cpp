#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int climbStairs(int n) {
        // The last move onto stair i came from stair i - 1 (a 1-step) or stair i - 2 (a 2-step),
        // so ways(i) = ways(i - 1) + ways(i - 2). Base cases: ways(0) = 1 (already at the top is
        // one complete way) and ways(1) = 1.
        //
        // Filling the values from the ground up, each one needs only the two before it, so two
        // variables replace the whole table: O(n) time, O(1) space.
        int before = 1, current = 1;  // ways(i - 2) and ways(i - 1), starting with ways(0), ways(1)
        for (int i = 2; i <= n; i++) {
            // Work out ways(i) before either variable changes. Nothing past ways(n) is computed:
            // ways(45) is the last value that fits in an int, and ways(46) would overflow.
            int next = before + current;
            before = current;
            current = next;
        }
        return current;  // ways(n); for n = 1 the loop never runs and this is ways(1) = 1
    }
};
