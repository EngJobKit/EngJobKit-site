import java.util.*;

class Solution {
    public List<List<Integer>> zigzagLevelOrder(TreeNode root) {
        List<List<Integer>> levels = new ArrayList<>();
        // Plain breadth-first search, level by level; the zigzag is applied to each level's
        // values afterwards, so the order nodes are queued in never changes.
        Deque<TreeNode> queue = new ArrayDeque<>();
        if (root != null) queue.add(root);
        while (!queue.isEmpty()) {
            // Read the size once: the children added inside the loop belong to the next round.
            int size = queue.size();
            List<Integer> level = new ArrayList<>(size);
            for (int i = 0; i < size; i++) {
                TreeNode node = queue.poll();
                level.add(node.val);
                if (node.left != null) queue.add(node.left);
                if (node.right != null) queue.add(node.right);
            }
            // Odd levels (1, 3, 5, ...) read right to left.
            if (levels.size() % 2 == 1) Collections.reverse(level);
            levels.add(level);
        }
        return levels;
    }
}
