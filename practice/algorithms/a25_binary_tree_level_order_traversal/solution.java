import java.util.*;

class Solution {
    public List<List<Integer>> levelOrder(TreeNode root) {
        List<List<Integer>> levels = new ArrayList<>();
        // A queue hands nodes back in the order they went in. Taking a node from the front and
        // adding its children at the back visits the tree level by level, left to right
        // (breadth-first search). An empty tree starts with an empty queue and returns [].
        Deque<TreeNode> queue = new ArrayDeque<>();
        if (root != null) queue.add(root); // an ArrayDeque throws if you add null
        while (!queue.isEmpty()) {
            // Here the queue holds exactly one whole level: all of the level above has been
            // taken out, and none of this level's children have been added yet.
            List<Integer> level = new ArrayList<>();
            // Read the size once, before the loop: the queue grows inside it, and the children
            // added below wait for the next round. (i < queue.size() would run on into them.)
            int size = queue.size();
            for (int i = 0; i < size; i++) {
                TreeNode node = queue.poll();
                level.add(node.val);
                // Left before right keeps each level in left-to-right order. Missing children
                // are never queued.
                if (node.left != null) queue.add(node.left);
                if (node.right != null) queue.add(node.right);
            }
            levels.add(level);
        }
        return levels;
    }
}
