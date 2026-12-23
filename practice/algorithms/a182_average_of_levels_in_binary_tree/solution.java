import java.util.*;

class Solution {
    public double[] averageOfLevels(TreeNode root) {
        List<Double> averages = new ArrayList<>();
        // Breadth-first search, one level per round of the outer loop.
        Deque<TreeNode> queue = new ArrayDeque<>();
        if (root != null) queue.add(root);
        while (!queue.isEmpty()) {
            // The queue holds exactly one whole level here. Read its size before the loop:
            // the children added inside it belong to the next round.
            int count = queue.size();
            // A long, not an int: two values near 2^31 already overflow an int sum.
            long total = 0;
            for (int i = 0; i < count; i++) {
                TreeNode node = queue.poll();
                total += node.val;
                if (node.left != null) queue.add(node.left);
                if (node.right != null) queue.add(node.right);
            }
            // Divide as doubles: total / count on two integers would drop the fraction.
            averages.add((double) total / count);
        }
        double[] out = new double[averages.size()];
        for (int i = 0; i < out.length; i++) out[i] = averages.get(i);
        return out;
    }
}
