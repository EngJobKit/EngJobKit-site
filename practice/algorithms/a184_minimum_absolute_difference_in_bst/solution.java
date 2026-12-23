import java.util.*;

class Solution {
    private int best;
    private Integer prev; // the previous value in sorted order; null until the first one

    public int getMinimumDifference(TreeNode root) {
        best = Integer.MAX_VALUE;
        prev = null;
        inorder(root);
        return best;
    }

    // An in-order walk visits a BST's values in sorted order, and in sorted order the closest
    // pair is always two neighbours: compare each value with the one visited just before it.
    private void inorder(TreeNode node) {
        if (node == null) return;
        inorder(node.left);
        if (prev != null) best = Math.min(best, node.val - prev);
        prev = node.val;
        inorder(node.right);
    }
}
