#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool containsDuplicate(vector<int>& nums) {
        // Every value met so far. "Have I seen x?" is an O(1) lookup in a hash set (on average),
        // which replaces the brute force's scan of the rest of the array. (A plain std::set is a
        // balanced tree: O(log n) per lookup.)
        unordered_set<int> seen;
        for (int x : nums) {
            // insert does the lookup too. It returns {iterator, inserted}, and inserted is false
            // when x was already there.
            if (!seen.insert(x).second) return true;  // the second copy of x: stop here
        }
        // Every insert succeeded, so each value was new when we met it: all are distinct.
        return false;
    }
};
