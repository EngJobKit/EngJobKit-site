#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool isValidBST(TreeNode* root) {
        // The bounds are long long: node values reach INT_MIN and INT_MAX, so only a value
        // outside the int range can mean "no bound" with strict comparisons.
        return valid(root, LLONG_MIN, LLONG_MAX);
    }

private:
    // Is node's subtree a BST whose values all lie strictly between low and high? The
    // recursion is as deep as the tree: fine for 1,000 levels.
    bool valid(TreeNode* node, long long low, long long high) {
        if (!node) return true;  // an empty subtree breaks no rule
        if (node->val <= low || node->val >= high) return false;  // breaks an ancestor's bound
        // Left: also smaller than this node. Right: also larger. The other end is inherited.
        return valid(node->left, low, node->val) && valid(node->right, node->val, high);
    }
};
