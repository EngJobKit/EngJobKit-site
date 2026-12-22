#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int lengthOfLongestSubstring(string s) {
        // A sliding window s[start..end] that never contains a repeated character.
        // lastSeen remembers where each character last appeared (anywhere, not only inside the
        // window), so on a repeat we can jump start straight past the earlier copy. The input is
        // ASCII (codes 0 to 127), so an array indexed by the character replaces a hash map.
        array<int, 128> lastSeen;
        lastSeen.fill(-1);  // -1: not seen yet
        int start = 0;
        int best = 0;
        for (int end = 0; end < (int)s.size(); end++) {
            char c = s[end];
            // Only a copy at or after start is inside the window. An older one ("abba": the
            // first a, seen again at the end) is already outside, and start must not go back.
            if (lastSeen[c] >= start) start = lastSeen[c] + 1;
            lastSeen[c] = end;
            best = max(best, end - start + 1);  // + 1: start == end is one character
        }
        return best;
    }
};
