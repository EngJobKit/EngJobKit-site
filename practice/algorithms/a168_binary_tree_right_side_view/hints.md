**Hint 1.** Following right children from the root is not enough: in Example 2 the right side
ends after 3, and the nodes seen below it are on the left. The answer has exactly one value per
level. Which node of a level is it?

**Hint 2.** It is the last node of each level, read left to right. Which traversal hands you the
nodes level by level? ([Binary Tree Level Order Traversal](#/algo/problem/a25_binary_tree_level_order_traversal)
is the same walk.)

**Hint 3.** Breadth-first search with a queue: at the start of each round the queue holds exactly
one level. Take that many nodes out, queue their children, and record the value of the last one
you took out.

**Hint 4.** A depth-first alternative: visit the right child before the left and carry the
depth. The first node you reach at each new depth is the one seen from the right, so record it
when `depth == len(answer)`. Either way each node is visited once: O(n).
