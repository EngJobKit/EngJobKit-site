**Hint 1.** Start with the simplest class that works: keep the words in a set. `insert` and
`search` are then one line each. What does `startsWith` cost once the set holds 10,000 words, and
how often would autocomplete call it?

**Hint 2.** Words that begin the same way could share that beginning. Picture a tree in which
every edge is one letter, so every node stands for the prefix spelled on the way down from the
top. Answering `startsWith("car")` is then a walk of three steps from the top.

**Hint 3.** Each node needs its children, by letter (a dict, or an array of 26), and one more
thing. After `insert("card")` the node for `car` exists, yet `car` is not a word. What tells the
two cases apart?

**Hint 4.** Give each node a flag that `insert` sets where a word ends. Write one helper that
walks down a string's letters and returns the node it reaches, or `None` at the first missing
edge. `search` is "the node exists and its flag is set", `startsWith` is "the node exists", and
`insert` makes the same walk, creating the nodes that are missing. See
[tries](#/algo/learn/data-structures/tries).
