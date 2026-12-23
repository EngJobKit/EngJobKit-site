#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<vector<int>> findDifference(vector<int>& nums1, vector<int>& nums2) {
        // A set answers "is x in this array?" in O(1) on average, and keeps each value once.
        // The range constructor builds each set from the whole array in one pass.
        unordered_set<int> set1(nums1.begin(), nums1.end());
        unordered_set<int> set2(nums2.begin(), nums2.end());
        return {missingFrom(set1, set2), missingFrom(set2, set1)};
    }

private:
    // The values of from that other lacks, in any order (an unordered_set has none).
    vector<int> missingFrom(const unordered_set<int>& from, const unordered_set<int>& other) {
        vector<int> result;
        for (int x : from) {
            if (!other.count(x)) result.push_back(x);
        }
        return result;
    }
};
