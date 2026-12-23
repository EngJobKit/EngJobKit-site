#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<int> rightSideView(TreeNode* root) {
        vector<int> seen;
        // Breadth-first search: a queue hands the nodes out level by level, each level left to
        // right, as long as children are queued left before right.
        queue<TreeNode*> todo;
        if (root) todo.push(root);
        while (!todo.empty()) {
            // Here the queue holds exactly one whole level. Read its size once: the children
            // pushed below belong to the next level.
            const size_t size = todo.size();
            for (size_t i = 0; i < size; i++) {
                TreeNode* node = todo.front();
                todo.pop();
                if (i == size - 1) seen.push_back(node->val);  // the level's rightmost node
                if (node->left) todo.push(node->left);
                if (node->right) todo.push(node->right);
            }
        }
        return seen;
    }
};
