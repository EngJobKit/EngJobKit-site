#include <bits/stdc++.h>
using namespace std;

class BSTIterator {
    // The nodes not yet returned whose left subtrees are done; the top (the back) is the
    // smallest. It holds at most one root-to-leaf path, so its size is at most the height.
    vector<TreeNode*> stack;

    // Walk down a subtree's left edge: its last node is the subtree's smallest value.
    void pushLeft(TreeNode* node) {
        for (; node; node = node->left) stack.push_back(node);
    }

public:
    BSTIterator(TreeNode* root) { pushLeft(root); }

    int next() {
        TreeNode* node = stack.back();  // the smallest value not yet returned
        stack.pop_back();
        // Its right subtree comes next, smallest first. With none, the next value is already
        // on the stack: the nearest ancestor whose left subtree this node was in.
        pushLeft(node->right);
        return node->val;
    }

    bool hasNext() { return !stack.empty(); }  // only looks; doesn't move the walk
};
