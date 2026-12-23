import java.util.*;

class BSTIterator {
    // The nodes not yet returned whose left subtrees are done; the top is the smallest. It
    // holds at most one root-to-leaf path, so its size is at most the height of the tree.
    private final Deque<TreeNode> stack = new ArrayDeque<>();

    public BSTIterator(TreeNode root) {
        pushLeft(root);
    }

    // Walk down a subtree's left edge: its last node is the subtree's smallest value.
    private void pushLeft(TreeNode node) {
        for (; node != null; node = node.left) stack.push(node);
    }

    public int next() {
        TreeNode node = stack.pop();  // the smallest value not yet returned
        // Its right subtree comes next, smallest first. With none, the next value is already
        // on the stack: the nearest ancestor whose left subtree this node was in.
        pushLeft(node.right);
        return node.val;
    }

    public boolean hasNext() {
        return !stack.isEmpty();  // only looks; doesn't move the walk
    }
}
