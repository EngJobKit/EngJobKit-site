#include <bits/stdc++.h>
using namespace std;

class Solution {
    // Where each value sits in inorder: the values are distinct, so a root's split point is
    // one lookup instead of a scan.
    unordered_map<int, int> position;
    // Post-order read backwards is: node, whole right subtree, whole left subtree. build()
    // creates nodes in that order, so the next node is always postorder[nextRoot], with
    // nextRoot moving from the end towards the start.
    int nextRoot = 0;

    // Builds the subtree made of the values inorder[lo..hi] (inclusive).
    TreeNode* build(const vector<int>& postorder, int lo, int hi) {
        if (lo > hi) return nullptr;  // no values left: an empty subtree
        int value = postorder[nextRoot--];
        TreeNode* node = new TreeNode(value);
        int mid = position[value];
        // Right first: postorder read backwards meets the right subtree before the left.
        node->right = build(postorder, mid + 1, hi);
        node->left = build(postorder, lo, mid - 1);
        return node;
    }

public:
    TreeNode* buildTree(vector<int>& inorder, vector<int>& postorder) {
        position.clear();
        position.reserve(inorder.size());
        for (int i = 0; i < (int)inorder.size(); i++) position[inorder[i]] = i;
        nextRoot = (int)postorder.size() - 1;
        return build(postorder, 0, (int)inorder.size() - 1);
    }
};
