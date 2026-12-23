#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<string> topKFrequent(vector<string>& words, int k) {
        // Step 1: count each word in one pass ([] starts a new word at 0).
        unordered_map<string, int> counts;
        for (const string& w : words) counts[w]++;

        // Step 2: entries (-count, word). A pair compares its first members, then its second, so
        // the smallest entry is the word with the highest count, and among equal counts the
        // alphabetically first: the answer's order.
        using Entry = pair<int, string>;
        vector<Entry> entries;
        entries.reserve(counts.size());
        for (const auto& [word, count] : counts) entries.emplace_back(-count, word);

        // Step 3: a min-heap (greater<> puts the smallest on top). Built from the whole vector,
        // priority_queue heapifies it in O(m); then each pop gives the next word in O(log m).
        priority_queue<Entry, vector<Entry>, greater<Entry>> heap(greater<Entry>(), std::move(entries));
        vector<string> top;
        top.reserve(k);
        for (int i = 0; i < k; i++) {
            top.push_back(heap.top().second);
            heap.pop();
        }
        return top;
    }
};
