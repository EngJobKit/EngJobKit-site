#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<int> distanceK(TreeNode* root, int target, int k) {
        // A node's neighbours are its children and its parent, but a TreeNode only links down.
        // Step 1: record every node's parent (BFS from the root), which makes the tree an
        // undirected graph, and find the node holding target.
        unordered_map<TreeNode*, TreeNode*> parent{{root, nullptr}};
        TreeNode* start = root;
        queue<TreeNode*> todo;
        todo.push(root);
        while (!todo.empty()) {
            TreeNode* node = todo.front();
            todo.pop();
            if (node->val == target) start = node;
            for (TreeNode* child : {node->left, node->right}) {
                if (child) {
                    parent[child] = node;
                    todo.push(child);
                }
            }
        }

        // Step 2: BFS from the target, one ring per round. After round d, `level` holds the
        // nodes exactly d edges away. `seen` keeps the search from stepping back where it came
        // from.
        unordered_set<TreeNode*> seen{start};
        vector<TreeNode*> level{start};
        for (int d = 0; d < k && !level.empty(); d++) {
            vector<TreeNode*> next;
            for (TreeNode* node : level) {
                for (TreeNode* nb : {node->left, node->right, parent[node]}) {
                    // insert(...).second is false when nb was already seen.
                    if (nb && seen.insert(nb).second) next.push_back(nb);
                }
            }
            level = std::move(next);
        }
        vector<int> out;
        for (TreeNode* node : level) out.push_back(node->val);
        return out;
    }
};
