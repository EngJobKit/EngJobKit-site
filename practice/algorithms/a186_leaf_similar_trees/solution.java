import java.util.*;

class Solution {
    public boolean leafSimilar(TreeNode root1, TreeNode root2) {
        // One explicit stack per tree, each walked depth-first, left to right. Take one leaf
        // from each at a time and stop at the first difference.
        Deque<TreeNode> stack1 = new ArrayDeque<>();
        Deque<TreeNode> stack2 = new ArrayDeque<>();
        if (root1 != null) stack1.push(root1);
        if (root2 != null) stack2.push(root2);
        while (true) {
            int a = nextLeaf(stack1);
            int b = nextLeaf(stack2);
            if (a != b) return false; // different leaves, or one tree ran out first
            if (a == -1) return true; // both ran out together
        }
    }

    // Walks on until the next leaf and returns its value, or -1 when the tree has no more
    // leaves (values are never negative). The stack keeps the pending right subtrees: O(h).
    private int nextLeaf(Deque<TreeNode> stack) {
        while (!stack.isEmpty()) {
            TreeNode node = stack.pop();
            if (node.left == null && node.right == null) return node.val;
            // Right first, so the left child is popped first.
            if (node.right != null) stack.push(node.right);
            if (node.left != null) stack.push(node.left);
        }
        return -1;
    }
}
