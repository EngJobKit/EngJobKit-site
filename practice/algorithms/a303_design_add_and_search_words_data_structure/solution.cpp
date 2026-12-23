#include <bits/stdc++.h>
using namespace std;

class WordDictionary {
    // The nodes live in one vector and refer to each other by index; 0 (the root) never
    // appears as a child, so it doubles as "no edge".
    struct Node {
        array<int, 26> children{};
        bool isWord = false;  // true if an added word ends exactly here
    };
    vector<Node> nodes;

    // True if some added word below `node` spells out word[i..], with '.' matching any letter.
    bool match(int node, const string& word, size_t i) const {
        // A letter leaves no choice: follow its edge, in a loop.
        while (i < word.size() && word[i] != '.') {
            node = nodes[node].children[word[i] - 'a'];
            if (node == 0) return false;
            i++;
        }
        // Used up: only a word that ends here counts, not one passing through.
        if (i == word.size()) return nodes[node].isWord;
        // A dot: try every child, and stop at the first that leads to a match.
        for (int child : nodes[node].children) {
            if (child != 0 && match(child, word, i + 1)) return true;
        }
        return false;
    }

public:
    WordDictionary() : nodes(1) {}

    void addWord(string word) {
        // An ordinary trie insert: follow the existing path and extend it where it stops.
        int node = 0;
        for (char ch : word) {
            int c = ch - 'a';
            if (nodes[node].children[c] == 0) {
                nodes[node].children[c] = nodes.size();
                nodes.push_back(Node{});
            }
            node = nodes[node].children[c];
        }
        nodes[node].isWord = true;
    }

    bool search(string word) { return match(0, word, 0); }
};
