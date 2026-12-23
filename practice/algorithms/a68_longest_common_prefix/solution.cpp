#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    string longestCommonPrefix(vector<string>& strs) {
        // The answer is a prefix of every string, so it is strs[0][0..j) for some j. Find j by
        // reading the strings column by column: column j belongs to the prefix only if every
        // string has a character at j and they are all the same.
        const string& first = strs[0];
        for (size_t j = 0; j < first.size(); j++) {
            for (size_t i = 1; i < strs.size(); i++) {
                const string& word = strs[i];
                // Two ways the prefix ends: this word has run out (check that first, so we never
                // read past its end), or it has a different character here.
                if (j == word.size() || word[j] != first[j]) return first.substr(0, j);
            }
        }
        // Every column of strs[0] matched in every string: all of strs[0] is the prefix.
        return first;
    }
};
