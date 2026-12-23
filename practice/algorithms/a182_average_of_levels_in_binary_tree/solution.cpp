#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<double> averageOfLevels(TreeNode* root) {
        vector<double> averages;
        // Breadth-first search, one level per round of the outer loop.
        queue<TreeNode*> todo;
        if (root) todo.push(root);
        while (!todo.empty()) {
            // The queue holds exactly one whole level here. Read its size before the loop:
            // the children added inside it belong to the next round.
            const size_t count = todo.size();
            // A long long, not an int: two values near 2^31 already overflow an int sum.
            long long total = 0;
            for (size_t i = 0; i < count; i++) {
                TreeNode* node = todo.front();
                todo.pop();
                total += node->val;
                if (node->left) todo.push(node->left);
                if (node->right) todo.push(node->right);
            }
            // Divide as doubles: total / count on two integers would drop the fraction.
            averages.push_back(static_cast<double>(total) / count);
        }
        return averages;
    }
};
