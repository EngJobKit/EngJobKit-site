#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool canPlaceFlowers(vector<int>& flowerbed, int n) {
        // Greedy: walk left to right and plant in every plot that can take a flower. Planting as
        // early as possible never costs a flower later, so this plants the most flowers possible.
        int planted = 0;
        // Whether the plot to the left holds a flower, counting the ones we plant on the way.
        // Keeping it in a variable means the caller's vector isn't changed.
        bool leftFull = false;  // the left edge of the bed counts as empty
        const int last = (int)flowerbed.size() - 1;
        for (int i = 0; i <= last; i++) {
            bool rightFull = i < last && flowerbed[i + 1] == 1;  // the right edge is empty
            if (flowerbed[i] == 0 && !leftFull && !rightFull) {
                planted++;
                if (planted >= n) return true;  // enough already: no need to look further
                leftFull = true;  // the new flower is the next plot's left neighbor
            } else {
                leftFull = flowerbed[i] == 1;
            }
        }
        // Reached when the walk ends short of n, or when n == 0 and nothing was planted.
        return planted >= n;
    }
};
