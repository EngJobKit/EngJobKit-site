#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool hasPathSum(TreeNode* root, int targetSum) {
        // No node, no root-to-leaf path: an empty tree fails even a target of 0.
        if (!root) return false;
        // What the rest of the path, below this node, still has to add up to.
        int remaining = targetSum - root->val;
        // Only a leaf ends a path, so this is the one place the check happens.
        if (!root->left && !root->right) return remaining == 0;
        // Values can be negative, so no early cut-off. || stops at the first path found.
        return hasPathSum(root->left, remaining) || hasPathSum(root->right, remaining);
    }
};
