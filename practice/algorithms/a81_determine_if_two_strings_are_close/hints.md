**Hint 1.** Don't simulate the operations. Ask instead what they can never change. Operation 1
can produce any order of the letters, so order doesn't matter: what does?

**Hint 2.** Look at each letter's count. Operation 2 swaps the counts of two letters, but it can't
introduce a letter that isn't there, remove one that is, or produce a count that wasn't already
present.

**Hint 3.** So two things never change: the **set** of letters that occur, and the **multiset** of
counts (the counts, sorted, ignoring which letter has which). If either differs between the
words, the answer is `False`.

**Hint 4.** And if both match, the words are close: swap letters (operation 2) until each letter
has the right count, then rearrange (operation 1). Count each word's letters into 26 slots, then
compare which slots are non-zero, and compare the sorted counts.
