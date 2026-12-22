#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int characterReplacement(string s, int k) {
        // A window works if we keep its most frequent letter and change the rest:
        // length - top count <= k.
        array<int, 26> count{};  // letters A..Z in the window s[left..right]; {} zeroes them
        // The highest count any letter has reached in the window so far. It is never lowered:
        // a window longer than the best needs some letter to appear more than maxFreq times,
        // and at that moment maxFreq is updated to an exact count.
        int maxFreq = 0;
        int left = 0, best = 0;
        for (int right = 0; right < (int)s.size(); right++) {
            int c = s[right] - 'A';
            count[c]++;
            maxFreq = max(maxFreq, count[c]);  // only c's count went up
            if (right - left + 1 - maxFreq > k) {
                // Too many changes for a longer window: slide instead of growing (left and
                // right both move one step), so the length stays at the best found so far.
                count[s[left] - 'A']--;
                left++;
            }
            best = max(best, right - left + 1);
        }
        return best;
    }
};
