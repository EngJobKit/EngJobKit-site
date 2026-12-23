import java.util.*;

class Solution {
    private int best;

    public int longestZigZag(TreeNode root) {
        best = 0;
        if (root != null) walk(root);
        return best;
    }

    // Returns {goLeft, goRight} for node: the longest zigzag that starts at node with a step to
    // the left, and the longest that starts with a step to the right (0 if that child is
    // missing). The recursion is as deep as the tree, which is fine for 1,000 levels.
    private int[] walk(TreeNode node) {
        int goLeft = 0, goRight = 0;
        // Post-order: both children's answers are needed first.
        if (node.left != null) {
            // After stepping left, the path must turn right at the child: the child's goRight
            // is the best way to carry on.
            goLeft = 1 + walk(node.left)[1];
        }
        if (node.right != null) {
            goRight = 1 + walk(node.right)[0];
        }
        // Every zigzag starts at some node going one way or the other.
        best = Math.max(best, Math.max(goLeft, goRight));
        return new int[] {goLeft, goRight};
    }
}
