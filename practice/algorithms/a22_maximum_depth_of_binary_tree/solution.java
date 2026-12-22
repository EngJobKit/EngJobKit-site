import java.util.*;

class Solution {
    public int maxDepth(TreeNode root) {
        // An empty tree has no nodes on any path. This is also the base case that stops the
        // recursion below every leaf (a leaf's two children are both null).
        if (root == null) return 0;
        // The longest path down from this node goes through the deeper of its two subtrees,
        // plus this node itself. Each call returns after its children's calls, so the answers
        // are built bottom-up, leaves first.
        //
        // The recursion is as deep as the tree is tall: 1,000 levels are fine, but a much taller
        // tree ends in a StackOverflowError. There, the level-by-level (BFS) version in the
        // explanation avoids recursion altogether.
        return 1 + Math.max(maxDepth(root.left), maxDepth(root.right));
    }
}
