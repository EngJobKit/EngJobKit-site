**Hint 1.** Compare two neighbouring words, such as `"mul"` and `"um"`. What does the pair tell you
about the alphabet? Look only up to the first letter where they differ: the letters after it tell
you nothing.

**Hint 2.** Neighbouring pairs are enough. If every neighbouring pair is in order, the whole list is
sorted, so comparing far-apart words adds no new facts. One pair needs care: when there is no
difference at all and the first word is longer, no alphabet can fix it.

**Hint 3.** Each fact "`a` comes before `b`" is an arrow `a → b` in a graph whose nodes are the
letters. An alphabet is an order of the nodes in which every arrow points forwards: a
[topological order](#/algo/learn/patterns/topological-sort-and-cycles). When does one not exist?

**Hint 4.** Use Kahn's algorithm. Count each letter's incoming arrows, start with every letter that
has none (including letters no fact mentions), and each time you place a letter, lower the counts
of the letters it points to. If some letters are never placed, they sit on a cycle: return `""`.
