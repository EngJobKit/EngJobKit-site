import java.util.*;

class Solution {
    // How many nodes above the current one have each running sum (root down to them). The keys
    // are longs: a sum of up to 1,000 values of 10^9 doesn't fit in an int, and an int sum that
    // wraps around can produce false matches.
    private final Map<Long, Integer> prefixCounts = new HashMap<>();
    private int target;

    public int pathSum(TreeNode root, int targetSum) {
        prefixCounts.clear();
        prefixCounts.put(0L, 1); // the empty prefix, so paths starting at the root count
        target = targetSum;
        return dfs(root, 0L);
    }

    private int dfs(TreeNode node, long running) {
        if (node == null) return 0;
        running += node.val;
        // Paths ending here: one per earlier prefix that leaves exactly the target. Look up
        // before adding this node's own sum.
        int found = prefixCounts.getOrDefault(running - target, 0);
        // Visible to this node's descendants only: added on the way down, removed on the way up.
        prefixCounts.merge(running, 1, Integer::sum);
        found += dfs(node.left, running) + dfs(node.right, running);
        // Returning null from merge removes the key, so only the current path's sums stay.
        prefixCounts.merge(running, -1, (a, b) -> a + b == 0 ? null : a + b);
        return found;
    }
}
