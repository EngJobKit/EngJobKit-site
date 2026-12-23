#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int compress(vector<string>& chars) {
        // Two indices over the same vector: read scans the input group by group, and write is
        // where the next character of the output goes. A group of c characters compresses to at
        // most c characters, so write never passes read and nothing is overwritten unread.
        int write = 0, read = 0;
        const int n = (int)chars.size();
        while (read < n) {
            const string ch = chars[read];  // a copy: chars[write] may be overwritten below
            const int start = read;
            while (read < n && chars[read] == ch) read++;  // find the end of this group
            const int count = read - start;

            chars[write++] = ch;
            if (count > 1) {
                // One entry per digit: 12 is "1", "2".
                for (char digit : to_string(count)) chars[write++] = string(1, digit);
            }
        }
        // The first write entries are the compressed form; the rest doesn't matter.
        return write;
    }
};
