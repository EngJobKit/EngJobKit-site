#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<vector<string>> suggestedProducts(vector<string>& products, string searchWord) {
        // In sorted order, the products that start with a prefix form one block, and the block
        // begins where the prefix itself would be inserted (lower_bound). So the suggestions
        // for a prefix are the (up to) three products from that point that start with it.
        vector<string> sorted = products;  // a copy: don't reorder the caller's vector
        sort(sorted.begin(), sorted.end());  // string's < is lexicographic
        vector<vector<string>> suggestions;
        auto start = sorted.begin();
        string prefix;
        for (char c : searchWord) {
            prefix += c;
            // A longer prefix sorts at or after a shorter one, so search only from `start` on.
            start = lower_bound(start, sorted.end(), prefix);
            vector<string> three;
            for (auto it = start; it != sorted.end() && three.size() < 3; ++it) {
                // compare(0, n, prefix) == 0: the first n characters equal the prefix. Once one
                // product lacks the prefix, none after it has it either.
                if (it->compare(0, prefix.size(), prefix) != 0) break;
                three.push_back(*it);
            }
            suggestions.push_back(std::move(three));
        }
        return suggestions;
    }
};
