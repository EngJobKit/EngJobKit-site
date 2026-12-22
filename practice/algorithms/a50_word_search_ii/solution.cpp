#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<string> findWords(vector<vector<string>>& board, vector<string>& words) {
        buildTrie(words);
        found.clear();
        for (int r = 0; r < (int)board.size(); r++) {
            for (int c = 0; c < (int)board[0].size(); c++) {
                if (child(0, board[r][c][0]) != 0) explore(board, words, r, c, 0);
            }
        }
        return found;
    }

private:
    // The nodes live in one vector and refer to each other by index, which is faster than a
    // separate allocation per node and needs no cleaning up.
    struct TrieNode {
        array<int, 26> children{};  // by letter; 0 means no edge (nothing points to the root)
        int childCount = 0;         // how many are in use, to see at once when none is left
        int word = -1;              // the index of the word that ends here, or -1
    };
    vector<TrieNode> nodes;
    vector<string> found;

    int child(int node, char letter) const {
        // '#' marks a cell on the current walk. It is never a letter of a word.
        return letter == '#' ? 0 : nodes[node].children[letter - 'A'];
    }

    // Step onto (r, c), whose letter is a child of `parent`, and walk on from there. The walk on
    // the board and the walk down the trie move together: `parent` stands for the letters before
    // this cell, and `node` for the letters including it.
    void explore(vector<vector<string>>& board, const vector<string>& words, int r, int c,
                 int parent) {
        char letter = board[r][c][0];
        int node = child(parent, letter);
        if (nodes[node].word != -1) {
            found.push_back(words[nodes[node].word]);
            nodes[node].word = -1;  // found once is enough: don't report it again
        }
        board[r][c][0] = '#';  // choose: this cell is in use for the rest of the walk
        const int rows = board.size(), cols = board[0].size();
        for (auto [dr, dc] : {pair{1, 0}, {-1, 0}, {0, 1}, {0, -1}}) {
            int nr = r + dr, nc = c + dc;
            bool inside = nr >= 0 && nr < rows && nc >= 0 && nc < cols;
            // Go on only where some word goes on. This one check stands in for comparing the
            // walk with every word that shares its beginning.
            if (inside && child(node, board[nr][nc][0]) != 0) explore(board, words, nr, nc, node);
        }
        board[r][c][0] = letter;  // un-choose
        // Every word below this node has been found, so cut it off: later walks must not come
        // down here again. The parent may then be empty too, and is cut in its turn.
        if (nodes[node].childCount == 0) {
            nodes[parent].children[letter - 'A'] = 0;
            nodes[parent].childCount--;
        }
    }

    // All the words in one trie: words with a common beginning share its nodes.
    void buildTrie(const vector<string>& words) {
        nodes.assign(1, TrieNode{});  // node 0 is the root, the empty beginning
        for (int w = 0; w < (int)words.size(); w++) {
            int node = 0;
            for (char ch : words[w]) {
                int letter = ch - 'A';
                if (nodes[node].children[letter] == 0) {
                    nodes[node].children[letter] = nodes.size();
                    nodes[node].childCount++;
                    nodes.push_back(TrieNode{});
                }
                node = nodes[node].children[letter];
            }
            nodes[node].word = w;  // saves rebuilding the word from the walk when it's found
        }
    }
};
