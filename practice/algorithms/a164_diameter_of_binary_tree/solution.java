import java.util.*;

class Solution {
    // The longest path seen so far, in edges. A field, so the helper can update it; each test
    // gets a new Solution, and diameterOfBinaryTree resets it anyway.
    private int best;

    public int diameterOfBinaryTree(TreeNode root) {
        best = 0;
        height(root);
        return best;
    }

    // Returns the number of nodes on the longest downward path from node (0 for null), and
    // records the longest path that turns at node on the way. The recursion is as deep as the
    // tree is tall: fine for 1,000 levels.
    private int height(TreeNode node) {
        if (node == null) return 0;
        // Post-order: both subtrees are measured before the node itself.
        int left = height(node.left);
        int right = height(node.right);
        // The longest path turning here goes left edges down one side and right edges down the
        // other: a subtree of height h is h edges away from node.
        best = Math.max(best, left + right);
        // Only one side can continue up to the parent.
        return 1 + Math.max(left, right);
    }
}
