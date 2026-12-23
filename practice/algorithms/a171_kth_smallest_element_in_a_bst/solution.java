import java.util.*;

class Solution {
    public int kthSmallest(TreeNode root, int k) {
        // An in-order walk of a BST visits the values in increasing order; the explicit stack
        // lets it stop at the k-th node. k <= n, so the loop always returns.
        Deque<TreeNode> stack = new ArrayDeque<>(); // nodes waiting for their left side to finish
        TreeNode node = root;
        while (true) {
            // Go as far left as possible: the smallest unvisited value is at the end of this path.
            while (node != null) {
                stack.push(node);
                node = node.left;
            }
            node = stack.pop(); // nothing smaller is left unvisited: visit it
            if (--k == 0) return node.val;
            node = node.right; // the next values up are in its right subtree
        }
    }
}
