#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int shortestDistance(vector<string>& wordsDict, string word1, string word2) {
        // The closest pair has no other copy of either word between them (that copy would make
        // a closer pair), so only consecutive occurrences need comparing. One pass, remembering
        // just the index of the most recent word1 or word2.
        const int n = (int)wordsDict.size();
        int last = -1;  // -1: neither word seen yet
        int best = n;   // larger than any real distance
        for (int i = 0; i < n; i++) {
            const string& word = wordsDict[i];  // a reference: no copy of the word
            if (word == word1 || word == word2) {
                // Check last first: wordsDict[-1] is out of bounds, which is undefined behaviour.
                if (last != -1 && wordsDict[last] != word) {
                    best = min(best, i - last);  // the other word, just before this one
                }
                // Either way this occurrence becomes the latest: it is at least as close to
                // everything still to come as the older one.
                last = i;
            }
        }
        return best;
    }
};
