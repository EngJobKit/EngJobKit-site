#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<int> topKFrequent(vector<int>& nums, int k) {
        // Step 1: count each value in one pass (value -> count). [] creates a missing count as 0,
        // which is just what counting needs.
        unordered_map<int, int> counts;
        for (int x : nums) counts[x]++;

        // Step 2: bucket sort by count. A count is a whole number from 1 to nums.size(), so
        // buckets[c] can hold the values that appear exactly c times: no comparisons needed.
        int n = nums.size();
        vector<vector<int>> buckets(n + 1);
        for (const auto& [value, count] : counts) buckets[count].push_back(value);

        // Walk from the highest possible count down, collecting values until there are k.
        vector<int> top;
        for (int count = n; count >= 1; count--) {
            for (int value : buckets[count]) {
                top.push_back(value);
                if ((int)top.size() == k) return top;
            }
        }
        return top;  // only reached if k is larger than the number of distinct values
    }
};
