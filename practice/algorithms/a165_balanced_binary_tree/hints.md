**Hint 1.** Checking the root is not enough: in Example 2 the root's two sides have the same
height, yet nodes further down are lopsided. The condition must hold at every node.

**Hint 2.** The direct approach: a `height()` function, and at every node compare
`height(left)` with `height(right)`, then check both children the same way. It works, but each
`height()` call walks a whole subtree again. How many times is a deep node measured?

**Hint 3.** Compute the heights bottom-up in one post-order walk: a node's height is
`1 + max(left, right)`, and the moment you know `left` and `right` you can also check
`abs(left - right) <= 1`.

**Hint 4.** Let the helper return the height, or a special value such as -1 meaning "this subtree
is already unbalanced". Check for -1 explicitly before comparing: a child returning -1 next to an
empty sibling (height 0) differs by only 1 and would look fine. Stop as soon as you see -1.
