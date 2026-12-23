#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    void flatten(TreeNode* root) {
        // Walk the chain of right children; at each node with a left subtree, splice that subtree
        // in between the node and its right subtree. Every splice keeps the pre-order the same.
        for (TreeNode* node = root; node; node = node->right) {
            if (!node->left) continue;
            // The left subtree's rightmost node has no right child, so whatever hangs there
            // comes last in the left subtree's pre-order.
            TreeNode* last = node->left;
            while (last->right) last = last->right;
            last->right = node->right;  // the right subtree follows the left one, as before
            node->right = node->left;   // the left subtree moves over
            node->left = nullptr;       // or the old left child is reachable twice
        }
    }
};
