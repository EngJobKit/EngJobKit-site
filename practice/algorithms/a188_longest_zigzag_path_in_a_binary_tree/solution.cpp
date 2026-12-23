#include <bits/stdc++.h>
using namespace std;

class Solution {
    int best = 0;

    // Returns {goLeft, goRight} for node: the longest zigzag that starts at node with a step to
    // the left, and the longest that starts with a step to the right (0 if that child is
    // missing). The recursion is as deep as the tree, which is fine for 1,000 levels.
    pair<int, int> walk(TreeNode* node) {
        int goLeft = 0, goRight = 0;
        // Post-order: both children's answers are needed first.
        if (node->left) {
            // After stepping left, the path must turn right at the child: the child's goRight
            // is the best way to carry on.
            goLeft = 1 + walk(node->left).second;
        }
        if (node->right) {
            goRight = 1 + walk(node->right).first;
        }
        // Every zigzag starts at some node going one way or the other.
        best = max({best, goLeft, goRight});
        return {goLeft, goRight};
    }

public:
    int longestZigZag(TreeNode* root) {
        best = 0;
        if (root) walk(root);
        return best;
    }
};
