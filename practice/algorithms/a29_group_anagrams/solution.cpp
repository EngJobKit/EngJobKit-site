#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<vector<string>> groupAnagrams(vector<string>& strs) {
        // Give every word a key that is the same exactly for its anagrams, then let a map do the
        // grouping in one pass: no word is ever compared with another word. The key is an array
        // of counts, which has an order (<) but no std::hash, so this is a map: a lookup costs
        // O(log groups) key comparisons. An unordered_map would need a hand-written hash.
        map<array<int, 26>, vector<string>> groups;
        for (const string& word : strs) {
            // The key: how many times each letter a..z appears. Counting is O(word length),
            // cheaper than sorting the letters (O(m log m)), which would also make a valid key.
            array<int, 26> counts{};  // the {} matters: without it the counts start as garbage
            for (char ch : word) counts[ch - 'a']++;
            groups[counts].push_back(word);  // [] creates an empty group for a new key
        }
        // Each map value is one complete group (they come out in key order; any order is fine).
        vector<vector<string>> result;
        result.reserve(groups.size());
        // auto&, not const auto&: moving a group out saves copying all of its strings.
        for (auto& [counts, group] : groups) result.push_back(std::move(group));
        return result;
    }
};
