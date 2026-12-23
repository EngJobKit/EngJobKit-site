#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int goodNodes(TreeNode* root) {
        // The root has no ancestors. Starting with its own value makes it compare equal, so it
        // is counted without a special case.
        return count(root, root->val);
    }

private:
    // Good nodes in node's subtree, where best is the largest value on the path from the root
    // down to node's parent. The recursion is as deep as the tree: fine for 1,000 levels.
    int count(TreeNode* node, int best) {
        if (!node) return 0;
        int good = node->val >= best ? 1 : 0;  // equal values count, hence >=
        best = max(best, node->val);           // the running maximum for the children's paths
        return good + count(node->left, best) + count(node->right, best);
    }
};
