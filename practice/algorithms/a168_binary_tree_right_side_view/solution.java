import java.util.*;

class Solution {
    public List<Integer> rightSideView(TreeNode root) {
        List<Integer> seen = new ArrayList<>();
        // Breadth-first search: a queue hands the nodes out level by level, each level left to
        // right, as long as children are queued left before right.
        Deque<TreeNode> queue = new ArrayDeque<>();
        if (root != null) queue.add(root); // an ArrayDeque throws if you add null
        while (!queue.isEmpty()) {
            // Here the queue holds exactly one whole level. Read its size once: the children
            // added below belong to the next level.
            int size = queue.size();
            for (int i = 0; i < size; i++) {
                TreeNode node = queue.poll();
                if (i == size - 1) seen.add(node.val); // the level's rightmost node
                if (node.left != null) queue.add(node.left);
                if (node.right != null) queue.add(node.right);
            }
        }
        return seen;
    }
}
