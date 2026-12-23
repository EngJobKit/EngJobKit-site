#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool uniqueOccurrences(vector<int>& arr) {
        // Step 1: one pass gives every value's count ([] starts a new key at 0).
        unordered_map<int, int> counts;
        for (int x : arr) counts[x]++;

        // Step 2: Contains Duplicate on the counts, one per distinct value. insert(...).second
        // is false when the count is already in the set: an earlier value occurs as often.
        unordered_set<int> seenCounts;
        for (const auto& [value, c] : counts) {
            if (!seenCounts.insert(c).second) return false;
        }
        return true;
    }
};
