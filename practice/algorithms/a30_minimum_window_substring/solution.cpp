#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    string minWindow(string s, string t) {
        // need[c]: how many more c's the window needs. Positive = still missing, 0 = exactly
        // enough, negative = spare copies (or a character t doesn't contain at all). English
        // letters have codes below 128, so an array indexed by the character replaces a hash
        // map. (For arbitrary bytes use 256 counts and index with unsigned char: a plain char
        // can be negative.)
        array<int, 128> need{};  // the {} sets every count to 0
        for (char c : t) need[c]++;
        // The total of the positive need values: the window covers t exactly when it is 0.
        // Tracking it saves comparing every count at every step.
        int missing = (int)t.size();
        // The sizes as ints: s.size() is unsigned, and mixing the two in comparisons is a trap.
        const int n = (int)s.size();
        int bestStart = 0, bestLen = n + 1;  // longer than any real window means "none yet"
        int left = 0;
        for (int right = 0; right < n; right++) {
            // Grow: s[right] enters the window.
            if (need[s[right]] > 0) missing--;  // a character we still needed, not a spare
            need[s[right]]--;
            // Shrink while the window still covers t; each of these windows is a candidate.
            // Both pointers only move forwards, so the whole loop is O(n).
            while (missing == 0) {
                if (right - left + 1 < bestLen) {
                    bestStart = left;
                    bestLen = right - left + 1;
                }
                need[s[left]]++;  // s[left] leaves the window
                if (need[s[left]] > 0) missing++;  // it was needed: the window no longer covers t
                left++;
            }
        }
        // Copy the substring once at the end, and only if a window was found.
        return bestLen <= n ? s.substr(bestStart, bestLen) : "";
    }
};
