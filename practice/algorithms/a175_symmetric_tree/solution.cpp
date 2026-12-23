#include <bits/stdc++.h>
using namespace std;

class Solution {
    // Is the tree at a the mirror image of the tree at b?
    bool isMirror(TreeNode* a, TreeNode* b) {
        if (!a && !b) return true;
        if (!a || !b) return false;
        // A mirror swaps sides: compare the outer pair (a->left, b->right) and the inner pair
        // (a->right, b->left). && stops at the first mismatch.
        return a->val == b->val && isMirror(a->left, b->right) && isMirror(a->right, b->left);
    }

public:
    bool isSymmetric(TreeNode* root) {
        // An empty tree is its own mirror image; otherwise its two halves must mirror each other.
        return !root || isMirror(root->left, root->right);
    }
};
