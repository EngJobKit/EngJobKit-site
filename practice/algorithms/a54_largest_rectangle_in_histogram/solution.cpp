#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int largestRectangleArea(vector<int>& heights) {
        // The best rectangle is as tall as the shortest bar in it. So for each bar, find the widest
        // rectangle of exactly that height: it reaches to the nearest shorter bar on each side.
        int n = heights.size();
        int best = 0;
        // Positions of bars whose rectangle can still grow to the right. Their heights never
        // decrease from bottom to top, because a shorter bar pops every taller one.
        vector<int> growing;  // a vector used as a stack: back() is the top
        for (int i = 0; i <= n; i++) {
            // The extra bar of height 0 at position n pops all the bars that are left.
            int h = i < n ? heights[i] : 0;
            while (!growing.empty() && heights[growing.back()] > h) {
                int height = heights[growing.back()];
                growing.pop_back();
                // Bar i is the first shorter bar on the right. On the left it's the new top of the
                // stack: any bars between the two were taller, and were popped earlier.
                int left = growing.empty() ? -1 : growing.back();  // -1: reaches the start
                best = max(best, height * (i - left - 1));  // the bars strictly between left and i
            }
            growing.push_back(i);
        }
        return best;
    }
};
