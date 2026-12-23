#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int firstMissingPositive(vector<int>& nums) {
        int n = nums.size();
        // The answer is in 1..n + 1, so only values 1..n matter. Use the array as a hash set:
        // move each value v in 1..n to index v - 1 (a cyclic sort).
        for (int i = 0; i < n; i++) {
            // Stop when nums[i] is out of range or its home already holds it (in place, or a
            // duplicate: checking the home slot is what stops duplicates looping forever).
            // The range check comes first, so nums[i] - 1 is always a valid index.
            while (nums[i] >= 1 && nums[i] <= n && nums[nums[i] - 1] != nums[i]) {
                swap(nums[i], nums[nums[i] - 1]);  // both references are bound before swapping
            }
        }
        // nums[v - 1] == v for every v in 1..n that appears; the first gap is the answer.
        for (int i = 0; i < n; i++) {
            if (nums[i] != i + 1) return i + 1;
        }
        return n + 1;  // the array holds exactly 1..n
    }
};
