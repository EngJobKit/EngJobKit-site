#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool containsNearbyDuplicate(vector<int>& nums, int k) {
        // The values at the (up to) k indices just before i: the only ones close enough to pair
        // with nums[i].
        unordered_set<int> window;
        for (int i = 0; i < (int)nums.size(); i++) {
            // insert returns {iterator, inserted}; inserted is false when the value is already
            // there: an equal value at most k indices back.
            if (!window.insert(nums[i]).second) return true;
            // Slide: the value at i - k is too far from i + 1, the next index to be checked.
            // The window's values are all distinct, so this erases exactly that one element.
            // With k = 0 it erases nums[i] straight away.
            if (i >= k) window.erase(nums[i - k]);
        }
        return false;
    }
};
