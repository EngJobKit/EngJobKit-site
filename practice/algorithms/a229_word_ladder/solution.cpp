#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int ladderLength(string beginWord, string endWord, vector<string>& wordList) {
        if (find(wordList.begin(), wordList.end(), endWord) == wordList.end()) {
            return 0;  // every word after beginWord must be listed, endWord included
        }
        int n = beginWord.size();

        // Two words differ in exactly one letter when they match the same pattern with a '*' in
        // that position: "cold" and "cord" both match "co*d". File every word under each of its
        // n patterns; a word's neighbors are then the other words in its n buckets.
        unordered_map<string, vector<string>> byPattern;
        for (const string& word : wordList) {
            for (int i = 0; i < n; i++) byPattern[pattern(word, i)].push_back(word);
        }

        // Breadth-first search by levels: level k holds the words whose shortest ladder has k
        // words. A word is marked seen when first found, so it joins only the lowest level.
        unordered_set<string> seen{beginWord};
        vector<string> level{beginWord};
        int length = 1;
        while (!level.empty()) {
            length++;  // the words found now are one step further away
            vector<string> nextLevel;
            for (const string& word : level) {
                for (int i = 0; i < n; i++) {
                    auto it = byPattern.find(pattern(word, i));
                    if (it == byPattern.end()) continue;
                    for (const string& next : it->second) {
                        if (next == endWord) return length;
                        if (seen.insert(next).second) nextLevel.push_back(next);
                    }
                    // Once expanded, all of the bucket's words are seen: never scan it again.
                    byPattern.erase(it);
                }
            }
            level = std::move(nextLevel);
        }
        return 0;  // the levels ran out before reaching endWord: no ladder
    }

private:
    // The word with position i replaced by '*'.
    static string pattern(string word, int i) {
        word[i] = '*';
        return word;
    }
};
