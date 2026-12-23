**Hint 1.** Copying the nodes into two arrays and relinking them would work, but it uses O(n)
space. Can you build the two groups as two linked lists out of the nodes themselves?

**Hint 2.** The odd nodes and the even nodes alternate. If `odd` is an odd node and `even` the
node after it, then `even.next` is the next odd node and `odd.next` (after relinking) is followed
by the next even node.

**Hint 3.** Keep two tails, `odd` starting at the head and `even` at `head.next`, and remember
`even_head = head.next`. Each round, link `odd` past `even` to the next odd node, step `odd`
forward, then link `even` past the new `odd`, and step `even` forward.

**Hint 4.** Stop when `even` or `even.next` is `None`; then attach the even list after the last
odd node: `odd.next = even_head`.
