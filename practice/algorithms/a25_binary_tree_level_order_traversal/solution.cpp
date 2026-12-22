#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<vector<int>> levelOrder(TreeNode* root) {
        vector<vector<int>> levels;
        // A queue hands nodes back in the order they went in. Taking a node from the front and
        // adding its children at the back visits the tree level by level, left to right
        // (breadth-first search). An empty tree starts with an empty queue and returns {}.
        queue<TreeNode*> todo;
        if (root) todo.push(root);
        while (!todo.empty()) {
            // Here the queue holds exactly one whole level: all of the level above has been
            // taken out, and none of this level's children have been added yet.
            vector<int> level;
            // Read the size once, before the loop: the queue grows inside it, and the children
            // added below wait for the next round. (i < todo.size() would run on into them.)
            const size_t size = todo.size();
            for (size_t i = 0; i < size; i++) {
                TreeNode* node = todo.front();
                todo.pop();  // pop() returns nothing, so the node is read with front() first
                level.push_back(node->val);
                // Left before right keeps each level in left-to-right order. Missing children
                // are never queued.
                if (node->left) todo.push(node->left);
                if (node->right) todo.push(node->right);
            }
            levels.push_back(std::move(level));  // hand the values over instead of copying them
        }
        return levels;
    }
};
