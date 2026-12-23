#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool increasingTriplet(vector<int>& nums) {
        // first: the smallest value so far. second: the smallest value so far that has a smaller
        // value somewhere before it. INT_MAX stands for "not set yet"; a real INT_MAX in the
        // input is harmless, because x <= second sends it to second, never to "found".
        int first = INT_MAX, second = INT_MAX;
        for (int x : nums) {
            if (x <= first) {
                first = x;  // a new smallest value; it may sit after second, which is fine
            } else if (x <= second) {
                second = x;  // first < x: a pair ending at x, with a lower end than before
            } else {
                return true;  // second < x, and something before second was smaller
            }
        }
        // <= in both tests keeps equal values out: 2, 2, 2 is not increasing.
        return false;
    }
};
