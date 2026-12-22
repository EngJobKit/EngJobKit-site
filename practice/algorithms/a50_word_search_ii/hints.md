**Hint 1.** For one word, this is [Word Search](#/algo/problem/a48_word_search): try every start,
walk to neighbours that hold the next letter, and put each cell back afterwards. What is wasted
if you run that once per word, when thousands of words begin with the same letters?

**Hint 2.** Walk the board once for all the words together. At each step you need to know whether
**any** word continues with the next cell's letter. Which structure answers that in O(1) per
letter, however many words there are?

**Hint 3.** Put the words in a [trie](#/algo/learn/data-structures/tries), and carry the current
trie node along with the walk. Step onto a neighbour only if the node has a child for its letter.
Store the whole word on the node where it ends, so that reaching the node is finding the word.

**Hint 4.** Remove what you've found. Clear the word on its node, so it isn't reported twice. When
you step back from a cell and its trie node has no children left, delete the node from its
parent. Without this, a board full of one letter is walked again and again for words you already
have, and one of the hidden tests is too slow.
