#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int pathSum(TreeNode* root, int targetSum) {
        prefixCounts.clear();
        prefixCounts[0] = 1;  // the empty prefix, so paths starting at the root count
        target = targetSum;
        return dfs(root, 0);
    }

private:
    // How many nodes above the current one have each running sum (root down to them).
    // long long: a sum of up to 1,000 values of 10^9 doesn't fit in an int, and an int sum
    // that wraps around can produce false matches.
    unordered_map<long long, int> prefixCounts;
    long long target = 0;

    int dfs(TreeNode* node, long long running) {
        if (!node) return 0;
        running += node->val;
        // Paths ending here: one per earlier prefix that leaves exactly the target. find()
        // instead of [] so the lookup doesn't insert empty entries; look up before adding
        // this node's own sum.
        auto it = prefixCounts.find(running - target);
        int found = it == prefixCounts.end() ? 0 : it->second;
        // Visible to this node's descendants only: added on the way down, removed on the way up.
        prefixCounts[running]++;
        found += dfs(node->left, running) + dfs(node->right, running);
        // Drop the key once no ancestor has this sum, so only the current path's sums stay.
        if (--prefixCounts[running] == 0) prefixCounts.erase(running);
        return found;
    }
};
