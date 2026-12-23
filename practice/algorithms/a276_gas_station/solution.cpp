#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int canCompleteCircuit(vector<int>& gas, vector<int>& cost) {
        int total = 0;  // the gain of the whole loop: negative means no start can work
        int tank = 0;   // gas in the tank, driving from the current candidate start
        int start = 0;
        for (int i = 0; i < (int)gas.size(); i++) {
            int gain = gas[i] - cost[i];
            total += gain;
            tank += gain;
            if (tank < 0) {
                // No start from `start` to i gets past station i: each of them was reached
                // with tank >= 0, and starting there empty is no better. Try i + 1.
                start = i + 1;
                tank = 0;
            }
        }
        // The last candidate starts right after the lowest point of the running sum.
        return total >= 0 ? start : -1;
    }
};
