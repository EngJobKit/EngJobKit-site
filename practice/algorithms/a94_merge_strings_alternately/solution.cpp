#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    string mergeAlternately(string word1, string word2) {
        // One index walks both words together. At each step take word1's letter, then word2's,
        // skipping a word once it has run out. The loop runs until the longer word is used up.
        string merged;
        merged.reserve(word1.size() + word2.size());  // one allocation; push_back is O(1)
        const size_t steps = max(word1.size(), word2.size());
        for (size_t i = 0; i < steps; i++) {
            if (i < word1.size()) merged.push_back(word1[i]);
            if (i < word2.size()) merged.push_back(word2[i]);
        }
        return merged;
    }
};
