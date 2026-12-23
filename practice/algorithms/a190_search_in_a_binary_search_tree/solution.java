import java.util.*;

class Solution {
    public TreeNode searchBST(TreeNode root, int val) {
        TreeNode node = root;
        // Walk down from the root until the node holding val, or until null when val isn't in
        // the tree.
        while (node != null && node.val != val) {
            // The BST rule: smaller values are in the left subtree, larger ones in the right.
            // One comparison picks the side, and the other subtree is never visited.
            node = val < node.val ? node.left : node.right;
        }
        // The node itself, with its subtree attached (null if absent).
        return node;
    }
}
