#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int maxLevelSum(TreeNode* root) {
        // Start below any possible sum, not at 0: in a tree of negative values every level sums
        // to less than 0, and one of them is still the answer.
        long long bestSum = LLONG_MIN;
        int bestLevel = 0;
        // Breadth-first search with a queue visits the tree level by level.
        queue<TreeNode*> todo;
        todo.push(root);  // the tree has at least one node
        for (int level = 1; !todo.empty(); level++) {
            // The queue holds exactly one whole level here. Read its size once: the children
            // added below belong to the next round.
            const size_t size = todo.size();
            // An int would do (at most 10^4 values of at most 10^5 in size: |sum| <= 10^9),
            // but a long long costs nothing and leaves no doubt.
            long long levelSum = 0;
            for (size_t i = 0; i < size; i++) {
                TreeNode* node = todo.front();
                todo.pop();
                levelSum += node->val;
                if (node->left) todo.push(node->left);
                if (node->right) todo.push(node->right);
            }
            // Strictly greater: on a tie the earlier (smaller) level, found first, is kept.
            if (levelSum > bestSum) {
                bestSum = levelSum;
                bestLevel = level;
            }
        }
        return bestLevel;
    }
};
