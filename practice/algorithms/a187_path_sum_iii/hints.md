**Hint 1.** A straightforward start: from every node, walk down every path below it and count the
ones that hit `targetSum`. How much work is that for a tree shaped like a long chain?

**Hint 2.** Look at one root-to-node path as an array. The paths that end at the current node are
its suffixes. Have you seen the array problem "count the subarrays that sum to k"? How did it
avoid trying every start?

**Hint 3.** Keep the running sum from the root down to the current node. A path ending here sums
to `targetSum` exactly when some node above has a running sum of `current - targetSum`. Count the
running sums of the nodes above in a hash map, starting with `{0: 1}` for "nothing above the
root".

**Hint 4.** The map must hold only the current node's ancestors: add the node's running sum before
visiting its children and remove it after, so a sibling's subtree never sees it. In Java or C++,
keep the sums in a 64-bit `long`: 1,000 values of 10^9 overflow an `int`.
