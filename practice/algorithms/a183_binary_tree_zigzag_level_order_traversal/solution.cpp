#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<vector<int>> zigzagLevelOrder(TreeNode* root) {
        vector<vector<int>> levels;
        // Plain breadth-first search, level by level; the zigzag is applied to each level's
        // values afterwards, so the order nodes are queued in never changes.
        queue<TreeNode*> todo;
        if (root) todo.push(root);
        while (!todo.empty()) {
            // Read the size once: the children added inside the loop belong to the next round.
            const size_t size = todo.size();
            vector<int> level;
            level.reserve(size);
            for (size_t i = 0; i < size; i++) {
                TreeNode* node = todo.front();
                todo.pop();
                level.push_back(node->val);
                if (node->left) todo.push(node->left);
                if (node->right) todo.push(node->right);
            }
            // Odd levels (1, 3, 5, ...) read right to left.
            if (levels.size() % 2 == 1) reverse(level.begin(), level.end());
            levels.push_back(std::move(level));
        }
        return levels;
    }
};
