#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    string removeStars(string s) {
        // The letters still there, in order. A star always removes the one added most recently,
        // so a string works as the stack: push_back and pop_back are O(1) at its end.
        string kept;
        kept.reserve(s.size());
        for (char c : s) {
            if (c == '*') {
                kept.pop_back();  // the input promises a letter to remove
            } else {
                kept.push_back(c);
            }
        }
        return kept;
    }
};
