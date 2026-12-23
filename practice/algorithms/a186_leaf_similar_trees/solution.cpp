#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool leafSimilar(TreeNode* root1, TreeNode* root2) {
        // One explicit stack per tree, each walked depth-first, left to right. Take one leaf
        // from each at a time and stop at the first difference.
        vector<TreeNode*> stack1, stack2;
        if (root1) stack1.push_back(root1);
        if (root2) stack2.push_back(root2);
        while (true) {
            int a = nextLeaf(stack1);
            int b = nextLeaf(stack2);
            if (a != b) return false;  // different leaves, or one tree ran out first
            if (a == -1) return true;  // both ran out together
        }
    }

private:
    // Walks on until the next leaf and returns its value, or -1 when the tree has no more
    // leaves (values are never negative). The stack keeps the pending right subtrees: O(h).
    int nextLeaf(vector<TreeNode*>& stack) {
        while (!stack.empty()) {
            TreeNode* node = stack.back();
            stack.pop_back();
            if (!node->left && !node->right) return node->val;
            // Right first, so the left child is popped first.
            if (node->right) stack.push_back(node->right);
            if (node->left) stack.push_back(node->left);
        }
        return -1;
    }
};
