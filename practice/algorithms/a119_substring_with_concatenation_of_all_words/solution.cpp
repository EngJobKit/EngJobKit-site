#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<int> findSubstring(string s, vector<string>& words) {
        const int w = (int)words[0].size(), k = (int)words.size(), n = (int)s.size();
        unordered_map<string, int> need;  // copies of each word a match contains
        for (const string& word : words) need[word]++;
        vector<int> result;
        // Starts with the same remainder mod w share their cut points, so each offset is one
        // sliding window over a sequence of whole words.
        for (int offset = 0; offset < w; offset++) {
            unordered_map<string, int> have;  // the words in the window
            int count = 0;  // how many words the window holds
            int left = offset;
            for (int right = offset; right + w <= n; right += w) {
                string word = s.substr(right, w);
                auto it = need.find(word);  // find, not need[word], which would insert it
                if (it == need.end()) {
                    // No match can contain this piece: empty the window and restart after it.
                    have.clear();
                    count = 0;
                    left = right + w;
                    continue;
                }
                have[word]++;
                count++;
                // One copy too many: drop words from the left until this word fits again.
                while (have[word] > it->second) {
                    have[s.substr(left, w)]--;
                    count--;
                    left += w;
                }
                // k words, none above its need: since both totals are k, every count is exact.
                if (count == k) {
                    result.push_back(left);
                    // Drop the first word so the window can move on (matches may overlap).
                    have[s.substr(left, w)]--;
                    count--;
                    left += w;
                }
            }
        }
        return result;
    }
};
