#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int minMutation(string startGene, string endGene, vector<string>& bank) {
        if (startGene == endGene) return 0;  // nothing to change
        unordered_set<string> unseen(bank.begin(), bank.end());  // valid genes not reached yet
        if (!unseen.count(endGene)) return -1;  // the last mutation must produce a valid gene
        unseen.erase(startGene);  // it may be in the bank; never come back to it

        // Breadth-first search by levels: level k holds the genes exactly k mutations away. A
        // gene leaves unseen when first reached, so it joins only the lowest level.
        vector<string> level{startGene};
        int mutations = 0;
        while (!level.empty()) {
            mutations++;
            vector<string> nextLevel;
            for (string gene : level) {  // a copy: we change its letters in place below
                // Only 8 * 3 = 24 possible mutations: generate them and keep the valid ones.
                for (size_t i = 0; i < gene.size(); i++) {
                    char current = gene[i];
                    for (char letter : {'A', 'C', 'G', 'T'}) {
                        if (letter == current) continue;
                        gene[i] = letter;
                        if (unseen.erase(gene)) {  // valid, and reached for the first time
                            if (gene == endGene) return mutations;
                            nextLevel.push_back(gene);
                        }
                    }
                    gene[i] = current;  // put it back before changing the next position
                }
            }
            level = std::move(nextLevel);
        }
        return -1;  // every reachable gene explored without producing endGene
    }
};
