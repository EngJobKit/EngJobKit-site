#include <bits/stdc++.h>
using namespace std;

class Solution {
    // The sum of the numbers on the root-to-leaf paths through node, where number is the value of
    // the digits from the root down to node's parent.
    int walk(TreeNode* node, int number) {
        if (!node) return 0;  // a missing child ends no path
        // Appending a digit: 20 followed by 3 is 20 * 10 + 3 = 203. Every prefix is at most the
        // leaf's number, which is at most the answer, so an int never overflows here.
        number = number * 10 + node->val;
        // Only a leaf ends a path; a node with one child holds just a prefix.
        if (!node->left && !node->right) return number;
        return walk(node->left, number) + walk(node->right, number);
    }

public:
    int sumNumbers(TreeNode* root) {
        return walk(root, 0);
    }
};
