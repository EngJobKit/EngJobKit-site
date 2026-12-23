#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int widthOfBinaryTree(TreeNode* root) {
        // Positions are numbered like a heap in an array: the children of position p are 2p and
        // 2p + 1. A level's width is its last position minus its first, plus one.
        int best = 0;
        // (node, position) pairs for one level, left to right. The tree has at least one node.
        vector<pair<TreeNode*, long long>> level = {{root, 0}};
        while (!level.empty()) {
            long long first = level.front().second;
            long long last = level.back().second;
            // The problem promises every width fits in an int.
            best = max(best, (int)(last - first + 1));
            vector<pair<TreeNode*, long long>> next;
            for (auto [node, pos] : level) {
                // Positions double on every level and would overflow after 63 levels (signed
                // overflow is undefined behaviour in C++). Renumbering each level from 0 keeps
                // them below twice the level's width, under 2^32.
                pos -= first;
                if (node->left) next.push_back({node->left, 2 * pos});
                if (node->right) next.push_back({node->right, 2 * pos + 1});
            }
            level = std::move(next);
        }
        return best;
    }
};
