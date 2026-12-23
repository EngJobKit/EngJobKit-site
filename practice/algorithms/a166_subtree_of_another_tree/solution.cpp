#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool isSubtree(TreeNode* root, TreeNode* subRoot) {
        // A copy of subRoot could start at any node of root, so try them all: this node, then
        // every node of the left subtree, then every node of the right subtree.
        if (!root) return false;  // ran off the tree without a match (subRoot is never empty)
        if (same(root, subRoot)) return true;
        // || stops at the first side that finds a match.
        return isSubtree(root->left, subRoot) || isSubtree(root->right, subRoot);
    }

private:
    // Are the trees at a and b identical? A lockstep walk that stops at the first difference.
    // The stack holds isSubtree's calls down to the current node plus same's calls below it,
    // so it is never deeper than root's height: fine for 1,000 levels.
    bool same(TreeNode* a, TreeNode* b) {
        if (!a && !b) return true;  // both ended here: the shapes agree
        if (!a || !b || a->val != b->val) return false;
        return same(a->left, b->left) && same(a->right, b->right);
    }
};
