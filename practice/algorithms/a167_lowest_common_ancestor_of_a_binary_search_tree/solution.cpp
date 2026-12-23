#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int lowestCommonAncestor(TreeNode* root, int p, int q) {
        // Invariant: both p and q are in node's subtree, so node is always a common ancestor;
        // walk down until it is the lowest one. p and q are guaranteed to be in the tree, so
        // the loop always returns before node becomes nullptr.
        TreeNode* node = root;
        while (true) {
            if (p < node->val && q < node->val) {
                node = node->left;  // both smaller: both are in the left subtree
            } else if (p > node->val && q > node->val) {
                node = node->right;  // both larger: both are in the right subtree
            } else {
                // They split here, or one of them is this node: no node below holds both.
                return node->val;
            }
        }
    }
};
