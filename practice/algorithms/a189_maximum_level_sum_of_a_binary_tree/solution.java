import java.util.*;

class Solution {
    public int maxLevelSum(TreeNode root) {
        // Start below any possible sum, not at 0: in a tree of negative values every level sums
        // to less than 0, and one of them is still the answer.
        long bestSum = Long.MIN_VALUE;
        int bestLevel = 0;
        // Breadth-first search with a queue visits the tree level by level.
        Deque<TreeNode> queue = new ArrayDeque<>();
        queue.add(root); // the tree has at least one node
        for (int level = 1; !queue.isEmpty(); level++) {
            // The queue holds exactly one whole level here. Read its size once: the children
            // added below belong to the next round.
            int size = queue.size();
            // An int would do (at most 10^4 values of at most 10^5 in size: |sum| <= 10^9),
            // but a long costs nothing and leaves no doubt.
            long levelSum = 0;
            for (int i = 0; i < size; i++) {
                TreeNode node = queue.poll();
                levelSum += node.val;
                if (node.left != null) queue.add(node.left);
                if (node.right != null) queue.add(node.right);
            }
            // Strictly greater: on a tie the earlier (smaller) level, found first, is kept.
            if (levelSum > bestSum) {
                bestSum = levelSum;
                bestLevel = level;
            }
        }
        return bestLevel;
    }
}
