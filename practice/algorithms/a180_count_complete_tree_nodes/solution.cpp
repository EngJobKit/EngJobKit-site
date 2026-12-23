#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int countNodes(TreeNode* root) {
        if (!root) return 0;
        // In a complete tree the leftmost path is the longest one and the rightmost path the
        // shortest. Count the nodes on each (levels, not edges).
        int leftHeight = 0;
        for (TreeNode* node = root; node; node = node->left) leftHeight++;
        int rightHeight = 0;
        for (TreeNode* node = root; node; node = node->right) rightHeight++;
        // Equal paths mean the last level is full: the tree is perfect, with 2^h - 1 nodes.
        // h is at most about 16 here, so the shift can't overflow an int.
        if (leftHeight == rightHeight) return (1 << leftHeight) - 1;
        // Otherwise at least one subtree is perfect and answers after walking its two paths,
        // so only one branch goes deep: O(log n) calls of O(log n) work each.
        return 1 + countNodes(root->left) + countNodes(root->right);
    }
};
