#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool wordBreak(string s, vector<string>& wordDict) {
        // O(1) average lookups instead of scanning a vector.
        unordered_set<string> words(wordDict.begin(), wordDict.end());
        // Only these lengths can possibly be words. A std::set iterates in increasing order.
        set<int> lengths;
        for (const string& word : words) lengths.insert(word.size());
        int n = s.size();

        // ok[i] is true when the rest of the string, from i on, splits into words. Whatever words
        // came before position i, this is the only question left, so one index is the state.
        vector<bool> ok(n + 1, false);
        ok[n] = true;  // the empty rest is a complete split: the base case

        // Each ok[i] depends only on later positions, so fill from the end towards the front.
        for (int i = n - 1; i >= 0; i--) {
            for (int length : lengths) {
                int j = i + length;
                if (j > n) break;  // sorted: this length and all longer ones run past the end
                // The letters i to j - 1 are a word and the rest after them splits: then the rest
                // from i splits. Checking ok[j] first skips building the substring (a new string)
                // when the rest is hopeless. substr takes a start and a length, not an end.
                if (ok[j] && words.contains(s.substr(i, length))) {
                    ok[i] = true;
                    break;  // one way is enough
                }
            }
        }
        return ok[0];
    }
};
