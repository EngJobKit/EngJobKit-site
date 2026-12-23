#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    string alienOrder(vector<string>& words) {
        // The letters are 'a' to 'z', so arrays indexed by letter stand in for maps and sets.
        // Every letter that appears is a node, even one no comparison mentions.
        array<bool, 26> present{};
        for (const string& word : words) {
            for (char c : word) present[c - 'a'] = true;
        }

        // before[a][b]: a must come before b, an arrow a -> b. The matrix ignores a fact that
        // several pairs repeat, so each arrow is counted once in missing.
        array<array<bool, 26>, 26> before{};
        array<int, 26> missing{};  // letters that must come first and aren't placed yet

        // Neighbouring words are enough: if every neighbouring pair is in order, so is the list.
        for (size_t i = 0; i + 1 < words.size(); i++) {
            const string& first = words[i];
            const string& second = words[i + 1];
            size_t len = min(first.size(), second.size());
            size_t j = 0;
            while (j < len && first[j] == second[j]) j++;
            if (j == len) {
                // One word is a prefix of the other. The shorter one comes first in every
                // alphabet, so a word followed by its own proper prefix can't be sorted.
                if (first.size() > second.size()) return "";
                continue;
            }
            // The first difference is the only fact this pair gives.
            int a = first[j] - 'a', b = second[j] - 'a';
            if (!before[a][b]) {
                before[a][b] = true;
                missing[b]++;
            }
        }

        // Kahn's algorithm: place any letter with nothing left to wait for.
        int letters = 0;
        queue<int> ready;
        for (int c = 0; c < 26; c++) {
            if (!present[c]) continue;
            letters++;
            if (missing[c] == 0) ready.push(c);
        }
        string order;
        while (!ready.empty()) {
            int a = ready.front();
            ready.pop();
            order += char('a' + a);
            for (int b = 0; b < 26; b++) {
                if (before[a][b] && --missing[b] == 0) ready.push(b);
            }
        }
        // A letter on a cycle always waits for another letter on it, so it is never placed.
        return (int)order.size() == letters ? order : "";
    }
};
