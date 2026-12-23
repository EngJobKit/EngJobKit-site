**Hint 1.** The simplest version keeps the words in a list and compares a search with each one,
letter by letter, letting `.` match anything. It is correct. How much work is it for 5,000 words
and 5,000 searches?

**Hint 2.** Without dots, a search is the trie lookup from
[Implement Trie](#/algo/problem/a302_implement_trie_prefix_tree): a walk from the root, one
letter per edge, ending at a node that marks the end of a word. What does a dot do to that walk?

**Hint 3.** At a dot the walk can't know which edge to take, so it tries every one: each child of
the current node, with the rest of the search. That is a depth-first search that stops at the
first child leading to a match, and [backs up](#/algo/learn/patterns/backtracking) when one
doesn't.

**Hint 4.** Write `match(node, i)`: "does some word below `node` spell out `word[i:]`?". When `i`
reaches the end, the answer is whether a word ends at `node`. A letter follows its edge, or fails
if there is none. A dot returns `True` if `match(child, i + 1)` holds for any child. Letters
never branch, so you can follow them in a loop and recurse only at dots.
