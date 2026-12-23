#include <bits/stdc++.h>
using namespace std;

class Trie {
    // The nodes live in one vector and refer to each other by index: no allocation per node,
    // and nothing to free by hand when the trie goes away.
    struct Node {
        array<int, 26> children{};  // by letter; 0 means no edge (nothing points back to the root)
        bool isWord = false;        // true if an inserted word ends exactly here
    };
    vector<Node> nodes;  // nodes[0] is the root: the empty prefix, which every word starts with

    // The node for the prefix s, or -1 if no inserted word starts with s.
    int walk(const string& s) const {
        int node = 0;
        for (char ch : s) {
            node = nodes[node].children[ch - 'a'];
            if (node == 0) return -1;  // a missing edge: no word continues with this letter
        }
        return node;
    }

public:
    Trie() : nodes(1) {}

    void insert(string word) {
        int node = 0;
        for (char ch : word) {
            int c = ch - 'a';
            // Follow the path earlier words made, and extend it where it stops.
            if (nodes[node].children[c] == 0) {
                nodes[node].children[c] = nodes.size();
                nodes.push_back(Node{});
            }
            node = nodes[node].children[c];
        }
        nodes[node].isWord = true;
    }

    bool search(string word) {
        int node = walk(word);
        // The path must end where a word ends, not just pass through on its way to a longer one.
        return node != -1 && nodes[node].isWord;
    }

    // Every node lies on the path to some word's end, so reaching the node is enough.
    bool startsWith(string prefix) { return walk(prefix) != -1; }
};
