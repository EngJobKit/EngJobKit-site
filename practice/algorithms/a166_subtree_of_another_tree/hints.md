**Hint 1.** Split the problem in two. First write `same(a, b)`: are two trees identical? (That is
[Same Tree](#/algo/problem/a23_same_tree).) Then ask where in `root` a copy of `subRoot` could
start.

**Hint 2.** A copy could start at any node of `root`. Visit every node and run `same(node,
subRoot)` there; return `True` as soon as one matches. Don't stop at the first node whose value
equals `subRoot.val`: Example 3 has three of them and only the last one matches.

**Hint 3.** That is O(m · n) in the worst case, for trees of m and n nodes, which is fine for
these sizes. For a linear-time follow-up, describe each subtree by a canonical string or number,
so that equal subtrees get equal descriptions.

**Hint 4.** Two ways to get those descriptions: serialize both trees in pre-order with a marker
for every missing child and a separator before every value (so `2` can't match the end of `12`),
then search for one string inside the other; or give each distinct subtree an id from a hash map
keyed by `(value, left id, right id)`, and check whether `subRoot`'s id appears among `root`'s.
