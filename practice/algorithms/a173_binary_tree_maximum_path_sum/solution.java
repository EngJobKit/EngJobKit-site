import java.util.*;

class Solution {
    private int best;

    public int maxPathSum(TreeNode root) {
        // Any single node is a path; starting at 0 would be wrong when every value is negative.
        best = root.val;
        gain(root);
        return best;
    }

    // The largest sum of a path that starts at node and only goes down (it may be node alone).
    // Also updates best with the best path whose highest node is node.
    private int gain(TreeNode node) {
        if (node == null) return 0;
        // A branch with a negative best sum would only lower the total: count it as 0.
        int left = Math.max(gain(node.left), 0);
        int right = Math.max(gain(node.right), 0);
        // The best path whose highest point is node bends here: up one side, down the other.
        best = Math.max(best, node.val + left + right);
        // The parent can extend only one side: a path can't fork.
        return node.val + Math.max(left, right);
    }
}
