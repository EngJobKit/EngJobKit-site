#include <bits/stdc++.h>
using namespace std;

class Solution {
    void write(TreeNode* node, string& out) {
        if (!out.empty()) out += ',';
        // The marker pins down the shape: without it [1, 2] and [1, null, 2] look the same.
        if (!node) {
            out += '#';
            return;
        }
        out += to_string(node->val);
        write(node->left, out);
        write(node->right, out);
    }

    // Consumes exactly one subtree's tokens, starting at data[pos], in the order write() wrote
    // them, and leaves pos just past them.
    TreeNode* read(const string& data, size_t& pos) {
        size_t end = data.find(',', pos);
        if (end == string::npos) end = data.size();
        string token = data.substr(pos, end - pos);
        pos = end + 1;
        if (token == "#") return nullptr;
        TreeNode* node = new TreeNode(stoi(token));
        node->left = read(data, pos);  // the left subtree was written first
        node->right = read(data, pos);
        return node;
    }

public:
    // Pre-order values with '#' for every missing child, comma-separated:
    // [6, -3, 10, null, 7, 9] becomes "6,-3,#,7,#,#,10,9,#,#,#".
    string serialize(TreeNode* root) {
        string out;
        write(root, out);
        return out;
    }

    TreeNode* deserialize(const string& data) {
        size_t pos = 0;
        return read(data, pos);
    }

    // What the tests call: they can only check that the tree comes back unchanged.
    TreeNode* roundTrip(TreeNode* root) {
        return deserialize(serialize(root));
    }
};
