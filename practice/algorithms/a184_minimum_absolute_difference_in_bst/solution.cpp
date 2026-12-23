#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int getMinimumDifference(TreeNode* root) {
        int best = INT_MAX;
        // The previous value in sorted order, or -1 before the first one (values are >= 0).
        int prev = -1;
        inorder(root, prev, best);
        return best;
    }

private:
    // An in-order walk visits a BST's values in sorted order, and in sorted order the closest
    // pair is always two neighbours: compare each value with the one visited just before it.
    void inorder(TreeNode* node, int& prev, int& best) {
        if (!node) return;
        inorder(node->left, prev, best);
        if (prev >= 0) best = min(best, node->val - prev);
        prev = node->val;
        inorder(node->right, prev, best);
    }
};
