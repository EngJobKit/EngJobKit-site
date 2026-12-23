#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<int> successfulPairs(vector<int>& spells, vector<int>& potions, long long success) {
        // Sort the potions once; for each spell the potions that work are a suffix.
        vector<int> sorted = potions;  // a copy: leave the caller's vector alone
        sort(sorted.begin(), sorted.end());
        int m = sorted.size();
        vector<int> result;
        result.reserve(spells.size());
        for (int s : spells) {
            // The weakest potion that works: success / s rounded up, in 64-bit integers.
            long long need = (success + s - 1) / s;
            // lower_bound finds the first potion >= need, so one exactly at the threshold counts.
            int first = lower_bound(sorted.begin(), sorted.end(), need) - sorted.begin();
            result.push_back(m - first);
        }
        return result;
    }
};
