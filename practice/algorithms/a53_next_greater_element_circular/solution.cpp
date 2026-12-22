#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<int> nextGreaterElements(vector<int>& nums) {
        int n = nums.size();
        vector<int> answer(n, -1);  // positions that are never popped keep -1: nothing is greater
        // Positions still waiting for a greater number. Their values never increase from bottom to
        // top, because a new number first pops everything smaller than itself.
        vector<int> waiting;  // a vector used as a stack: back() is the top
        // Two trips round the circle: the second lets the numbers at the start answer the
        // positions near the end.
        for (int i = 0; i < 2 * n; i++) {
            int x = nums[i % n];
            while (!waiting.empty() && nums[waiting.back()] < x) {
                answer[waiting.back()] = x;  // x is the first greater number it has met
                waiting.pop_back();
            }
            if (i < n) waiting.push_back(i);  // each position waits once: only trip one pushes
        }
        return answer;
    }
};
