**Hint 1.** An in-order walk (left subtree, then the node, then the right subtree) visits a BST's
values in increasing order. The simplest class does the whole walk in the constructor, keeps the
values in a list and hands them out with an index. That is O(1) per call. What does it cost in
memory, and how much work is wasted if the caller only wants the first three values?

**Hint 2.** To walk lazily, the walk has to pause between calls. A recursive in-order walk keeps
its place on the call stack: the nodes whose left subtree it is still inside. Keep that stack
yourself. See [tree traversals](#/algo/learn/data-structures/tree-traversals).

**Hint 3.** The smallest value is found by going left from the root for as long as you can. Push
every node you pass: they are the values to come back to, nearest first. Once you have returned
a node's value, which value comes right after it?

**Hint 4.** The value after a node is the smallest one in its right subtree, if it has one. So
after popping a node, push the left edge of `node.right`. If there is no right subtree, the next
value is already on top of the stack. `hasNext()` is then just "is the stack non-empty?".
