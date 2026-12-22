**Hint 1.** Handle one word at a time: split the sentence, replace each word, and join the
results. For one word, the direct way is to test every root with `startswith` and keep the
shortest that fits. How many tests is that for thousands of words and thousands of roots?

**Hint 2.** Turn it round. A word of 8 letters has only 8 prefixes, however many roots there are.
Go through the prefixes from short to long and ask "is this one a root?". The first yes is the
shortest root.

**Hint 3.** A hash set answers that question, but it has to build and hash every prefix from its
first letter. What structure lets you extend a prefix by one letter in O(1), and also tells you
when no root starts this way?

**Hint 4.** Put the roots in a [trie](#/algo/learn/data-structures/tries) and flag the node where
each root ends. Follow the word's letters down from the top. At the first flagged node, the
letters read so far are the shortest root. If there's no edge for the next letter, or the word
runs out, no root fits.
