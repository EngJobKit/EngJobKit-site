#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int diameterOfBinaryTree(TreeNode* root) {
        int best = 0;  // the longest path seen so far, in edges
        height(root, best);
        return best;
    }

private:
    // Returns the number of nodes on the longest downward path from node (0 for nullptr), and
    // records in best the longest path that turns at node. The recursion is as deep as the tree
    // is tall: fine for 1,000 levels.
    int height(TreeNode* node, int& best) {
        if (!node) return 0;
        // Post-order: both subtrees are measured before the node itself.
        int left = height(node->left, best);
        int right = height(node->right, best);
        // The longest path turning here goes left edges down one side and right edges down the
        // other: a subtree of height h is h edges away from node.
        best = max(best, left + right);
        // Only one side can continue up to the parent.
        return 1 + max(left, right);
    }
};
