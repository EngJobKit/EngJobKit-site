#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int lowestCommonAncestor(TreeNode* root, int p, int q) {
        // p and q are both in the tree, so the search from the root returns their ancestor.
        return find(root, p, q)->val;
    }

private:
    // Returns nullptr if neither p nor q is under node, the node holding p or q if only one
    // of them is, and their lowest common ancestor if both are.
    TreeNode* find(TreeNode* node, int p, int q) {
        // Stop at a missing child, or at p or q itself: if the other one is below, this node
        // is the answer anyway (a node is its own ancestor).
        if (!node || node->val == p || node->val == q) return node;
        // Post-order: hear from both subtrees before deciding about this node.
        TreeNode* left = find(node->left, p, q);
        TreeNode* right = find(node->right, p, q);
        // One value on each side: the paths to p and q split here.
        if (left && right) return node;
        // Otherwise pass up whatever was found below (possibly nothing).
        return left ? left : right;
    }
};
