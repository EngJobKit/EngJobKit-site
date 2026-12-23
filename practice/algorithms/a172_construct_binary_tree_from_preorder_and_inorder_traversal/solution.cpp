#include <bits/stdc++.h>
using namespace std;

class Solution {
    // Where each value sits in inorder: the values are distinct, so a root's split point is
    // one lookup instead of a scan.
    unordered_map<int, int> position;
    // Pre-order lists a node, then its whole left subtree, then its whole right subtree.
    // build() creates nodes in that same order, so the next node is always preorder[nextRoot].
    int nextRoot = 0;

    // Builds the subtree made of the values inorder[lo..hi] (inclusive).
    TreeNode* build(const vector<int>& preorder, int lo, int hi) {
        if (lo > hi) return nullptr;  // no values left: an empty subtree
        int value = preorder[nextRoot++];
        TreeNode* node = new TreeNode(value);
        int mid = position[value];
        // Left first: pre-order lists the whole left subtree before the right one.
        node->left = build(preorder, lo, mid - 1);
        node->right = build(preorder, mid + 1, hi);
        return node;
    }

public:
    TreeNode* buildTree(vector<int>& preorder, vector<int>& inorder) {
        position.clear();
        position.reserve(inorder.size());
        for (int i = 0; i < (int)inorder.size(); i++) position[inorder[i]] = i;
        nextRoot = 0;
        return build(preorder, 0, (int)inorder.size() - 1);
    }
};
