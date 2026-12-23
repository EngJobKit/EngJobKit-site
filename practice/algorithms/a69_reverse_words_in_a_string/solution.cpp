#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    string reverseWords(string s) {
        // A std::string is mutable, so this works in place on s itself: O(1) extra space.

        // Step 1: reverse everything. The words are now in the right order, each spelled
        // backwards: "make it so" -> "os ti ekam".
        reverse(s.begin(), s.end());

        // Step 2: copy each word forward to `write`, with exactly one space before every word
        // but the first, and reverse it back as soon as it is copied. `write` never passes
        // `read`, so nothing is overwritten before it has been read.
        size_t n = s.size(), write = 0, read = 0;
        while (read < n) {
            if (s[read] == ' ') {
                read++;  // extra spaces are simply skipped
                continue;
            }
            if (write > 0) s[write++] = ' ';  // the single separator before this word
            size_t start = write;
            while (read < n && s[read] != ' ') s[write++] = s[read++];
            reverse(s.begin() + start, s.begin() + write);  // fix this word's spelling
        }

        // Everything from `write` on is leftover characters: cut them off.
        s.resize(write);
        return s;
    }
};
