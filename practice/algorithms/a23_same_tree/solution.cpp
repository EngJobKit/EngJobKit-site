#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool isSameTree(TreeNode* p, TreeNode* q) {
        // Walk both trees in lockstep, always comparing the nodes in the same position.

        // Both missing: two empty (sub)trees are the same. Every successful comparison ends
        // here, below the leaves.
        if (!p && !q) return true;
        // Exactly one missing: the shapes differ at this position. This check must come
        // before reading p->val or q->val: following a null pointer is undefined behaviour.
        if (!p || !q) return false;
        // Both present: the values must match...
        if (p->val != q->val) return false;
        // ...and so must both pairs of subtrees. && skips the right subtrees when the left
        // ones differ, so the walk stops at the first difference it finds.
        return isSameTree(p->left, q->left) && isSameTree(p->right, q->right);
    }
};
