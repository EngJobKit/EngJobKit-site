import java.util.*;

class Solution {
    public boolean isSymmetric(TreeNode root) {
        // An empty tree is its own mirror image; otherwise its two halves must mirror each other.
        return root == null || isMirror(root.left, root.right);
    }

    // Is the tree at a the mirror image of the tree at b?
    private boolean isMirror(TreeNode a, TreeNode b) {
        if (a == null && b == null) return true;
        if (a == null || b == null) return false;
        // A mirror swaps sides: compare the outer pair (a.left, b.right) and the inner pair
        // (a.right, b.left). && stops at the first mismatch.
        return a.val == b.val && isMirror(a.left, b.right) && isMirror(a.right, b.left);
    }
}
