import java.util.*;

class Solution {
    public boolean isValidBST(TreeNode root) {
        // The bounds are longs: node values reach Integer.MIN_VALUE and Integer.MAX_VALUE, so
        // only a value outside the int range can mean "no bound" with strict comparisons.
        return valid(root, Long.MIN_VALUE, Long.MAX_VALUE);
    }

    // Is node's subtree a BST whose values all lie strictly between low and high? The
    // recursion is as deep as the tree: fine for 1,000 levels.
    private boolean valid(TreeNode node, long low, long high) {
        if (node == null) return true; // an empty subtree breaks no rule
        if (node.val <= low || node.val >= high) return false; // breaks an ancestor's bound
        // Left: also smaller than this node. Right: also larger. The other end is inherited.
        return valid(node.left, low, node.val) && valid(node.right, node.val, high);
    }
}
