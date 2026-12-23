#include <bits/stdc++.h>
using namespace std;

class Solution {
    // path: the values from the root down to node's parent, shared by the whole walk.
    // remaining: what the path from node down to a leaf still has to add up to.
    void walk(TreeNode* node, int remaining, vector<int>& path, vector<vector<int>>& paths) {
        if (!node) return;
        path.push_back(node->val);  // choose
        remaining -= node->val;
        if (!node->left && !node->right) {
            // Only a leaf ends a path. push_back copies `path`, which keeps changing.
            if (remaining == 0) paths.push_back(path);
        } else {
            walk(node->left, remaining, path, paths);
            walk(node->right, remaining, path, paths);
        }
        // Undo before returning, so the parent's other child starts from the parent's path.
        path.pop_back();
    }

public:
    vector<vector<int>> pathSum(TreeNode* root, int targetSum) {
        vector<vector<int>> paths;
        vector<int> path;
        walk(root, targetSum, path, paths);
        return paths;
    }
};
