#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    TreeNode* invertTree(TreeNode* root) {
        // An empty tree is its own mirror image. This is also the base case below every leaf.
        if (!root) return nullptr;
        // Mirror both subtrees, then attach each on the opposite side. Both results go into
        // variables before either pointer changes. Assigning root->left first and then calling
        // invertTree(root->left) would mirror the wrong subtree and lose the other one.
        TreeNode* left = invertTree(root->left);
        TreeNode* right = invertTree(root->right);
        root->left = right;
        root->right = left;
        // The tree was changed in place: the root is still the root.
        return root;
    }
};
