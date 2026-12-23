#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    string decodeString(string s) {
        // Decode everything into one output string. A group's text is complete only at its ']',
        // and by then every group inside it has already been written out in full. So at '['
        // remember where the group's text starts and how many times to write it; at ']' the
        // text is out.substr(start), which is there once already: add k - 1 more copies.
        string out;
        vector<pair<size_t, int>> opened;  // for each open '[': (start in out, count k)
        int k = 0;  // the count being read, digit by digit ("12[" has two digits)
        for (char c : s) {
            if (isdigit(static_cast<unsigned char>(c))) {
                k = k * 10 + (c - '0');
            } else if (c == '[') {
                opened.push_back({out.size(), k});
                k = 0;  // ready for the next count
            } else if (c == ']') {
                auto [start, times] = opened.back();  // the last group opened closes first
                opened.pop_back();
                if (times > 1) {  // a count of 1 leaves the text as it is
                    string text = out.substr(start);
                    for (int copy = 1; copy < times; copy++) out += text;
                }
            } else {
                out += c;  // a letter goes straight to the output
            }
        }
        return out;
    }
};
