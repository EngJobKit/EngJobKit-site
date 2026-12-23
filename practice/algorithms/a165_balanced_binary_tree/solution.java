import java.util.*;

class Solution {
    // -1 is never a real height, so it can carry "this subtree is unbalanced" back up the tree.
    private static final int UNBALANCED = -1;

    public boolean isBalanced(TreeNode root) {
        return height(root) != UNBALANCED;
    }

    // The height of node's subtree, or UNBALANCED if any node in it is lopsided. The recursion
    // is as deep as the tree is tall: fine for 1,000 levels.
    private int height(TreeNode node) {
        if (node == null) return 0; // an empty subtree is balanced and has height 0
        // Post-order: measure both subtrees first, so each node is visited once.
        int left = height(node.left);
        if (left == UNBALANCED) return UNBALANCED; // stop early: the right side can't fix it
        int right = height(node.right);
        if (right == UNBALANCED) return UNBALANCED;
        // Both are real heights here. Comparing -1 with an empty sibling's 0 would have passed.
        if (Math.abs(left - right) > 1) return UNBALANCED;
        return 1 + Math.max(left, right);
    }
}
