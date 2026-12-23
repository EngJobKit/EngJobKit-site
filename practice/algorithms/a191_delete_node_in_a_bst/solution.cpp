#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    // Deletes key from the subtree rooted at root and returns the subtree's new root (which
    // changes when root itself is the node deleted). The removed node is only unlinked: code
    // that owns the tree's memory would also free it with delete.
    TreeNode* deleteNode(TreeNode* root, int key) {
        if (!root) return nullptr;  // key isn't in the tree: nothing to delete
        if (key < root->val) {
            // Search the side the BST rule points to, and hang the returned subtree back.
            root->left = deleteNode(root->left, key);
        } else if (key > root->val) {
            root->right = deleteNode(root->right, key);
        } else if (!root->left) {
            // Found, with at most one child: that child (nullptr for a leaf) takes its place.
            return root->right;
        } else if (!root->right) {
            return root->left;
        } else {
            // Two children: the in-order successor (the smallest value on the right) fits
            // between the two subtrees. Copy its value here, then delete it from the right
            // subtree, where it has no left child.
            TreeNode* successor = root->right;
            while (successor->left) successor = successor->left;
            root->val = successor->val;
            root->right = deleteNode(root->right, successor->val);
        }
        return root;
    }
};
