#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    string replaceWords(vector<string>& dictionary, string sentence) {
        buildTrie(dictionary);
        // Each word is replaced on its own. The words are separated by single spaces.
        stringstream words(sentence);
        string word, out;
        while (words >> word) {
            if (!out.empty()) out += ' ';
            out += shorten(word);
        }
        return out;
    }

private:
    // The nodes live in one vector and refer to each other by index, which is faster than a
    // separate allocation per node and needs no cleaning up.
    struct TrieNode {
        array<int, 26> children{};  // by letter; 0 means no edge (nothing points to the top)
        bool isRoot = false;        // true if a dictionary root ends here
    };
    vector<TrieNode> nodes;

    // All the roots in one trie: roots with a common beginning share its nodes.
    void buildTrie(const vector<string>& roots) {
        nodes.assign(1, TrieNode{});  // node 0, the top, stands for the empty prefix
        for (const string& root : roots) {
            int node = 0;
            for (char ch : root) {
                int letter = ch - 'a';
                if (nodes[node].children[letter] == 0) {
                    nodes[node].children[letter] = nodes.size();
                    nodes.push_back(TrieNode{});
                }
                node = nodes[node].children[letter];
            }
            nodes[node].isRoot = true;
        }
    }

    // The shortest root that `word` starts with, or `word` itself if there is none.
    string shorten(const string& word) {
        int node = 0;
        for (size_t i = 0; i < word.size(); i++) {
            node = nodes[node].children[word[i] - 'a'];
            if (node == 0) return word;  // no root starts with these letters
            // The walk meets prefixes from short to long, so the first root is the shortest.
            // Stop here: a longer root further down must not replace it.
            if (nodes[node].isRoot) return word.substr(0, i + 1);
        }
        return word;  // the word ran out before any root was complete
    }
};
