## Understand the problem

Start by working out what each operation can do, on small
[examples](#/algo/learn/approach/clarify-and-work-examples):

- **Operation 1** swaps two positions. Swaps can sort a string, or put its letters in any other
  order, so after enough of them only the letters and their counts matter, not their order.
- **Operation 2** renames two letters at once, a to c and c to a. The string `"aacb"` (a: 2, b: 1,
  c: 1) becomes `"ccab"` (a: 1, b: 1, c: 2): the counts of a and c trade places.

The statement lets you change either string, but every operation undoes itself (do the same swap
again), so that's the same as asking whether `word1` can become `word2`.

| `word1` | `word2` | Answer | Why |
|---|---|---|---|
| `"cab"` | `"bca"` | True | a rearrangement: operation 1 |
| `"aaab"` | `"abbb"` | True | rename a and b, then rearrange |
| `"abc"` | `"abd"` | False | d can't appear out of nowhere |
| `"aabbc"` | `"abccc"` | False | counts 2, 2, 1 against 1, 1, 3 |
| `"ab"` | `"abb"` | False | no operation changes the length |
| `"aabb"` | `"ccdd"` | False | the same counts, but different letters |

## Brute force: search every reachable string

Treat each string as a node, and each operation as an edge to another string. Then the question is
whether `word2` is reachable from `word1`, which a breadth-first search answers:

```mermaid
flowchart LR
  A["aaab"] -- "op 1" --> B["aaba"]
  A -- "op 1" --> C["abaa"]
  A -- "op 2: a and b" --> D["bbba"]
  D -- "op 1" --> E["abbb"]:::good
  D -- "op 1" --> F["bbab"]
```

It's correct, and hopeless beyond tiny inputs. A string of length n has n(n - 1)/2 position swaps
and up to 325 letter swaps to try, and the reachable strings are every arrangement of every
renaming: for 20 letters, already billions. Even if you notice that order doesn't matter and
search over sorted strings, the renamings of 26 letters number 26!, about 4 × 10^26.

## The key insight: find what the operations can't change

When a problem says "apply these operations any number of times", look for **invariants**:
properties that no operation changes. If an invariant differs between the two strings, the answer
is `False`. If you find enough invariants that matching all of them is also enough, you're done.

- Operation 1 changes only the order, so every letter keeps its count.
- Operation 2 only works on two letters that both occur, and trades their counts. No letter
  appears or disappears, and no new count value is made: the counts are only handed around.

So two things never change:

1. the **set of letters** that occur, and
2. the **multiset of counts**: the list of counts sorted, ignoring which letter has which.

Both are needed, and together they're enough. Suppose the letters match and the sorted counts
match. Each operation 2 trades the counts of two letters, and trades can hand the counts out in any
arrangement (any shuffle can be done one swap at a time). So you can give every letter exactly the
count it has in `word2`, and then rearrange with operation 1. Here is `word1 = "aaabbc"` becoming
close to `word2 = "abbbcc"`:

```grid
collabels: a b c
rowlabels: word1 word2
3 2 1
1 3 2
caption: same letters, and both have the counts 1, 2 and 3
---
collabels: a b c
rowlabels: word1 word2
2 3 1
1 3 2
highlight: 0,1
caption: operation 2 on a and b: b now has word2's count
---
collabels: a b c
rowlabels: word1 word2
1 3 2
1 3 2
highlight: 0,0 0,2
caption: operation 2 on a and c: every count matches, so rearrange
```

Checking both invariants needs only the two words' letter counts, which one pass over each word
gives. That's [hashing](#/algo/learn/patterns/hashing) for counting, plus a sort of at most 26
numbers.

## The solution

```solution
```

Why it works: the two comparisons check exactly the two invariants. If either fails, no sequence
of operations can connect the words; if both pass, the renaming-then-rearranging argument above
builds one.

The length check is a shortcut. Equal sorted counts already imply equal lengths, since the length
is the sum of the counts.

## Complexity

Write n for the length of the longer word and k for the size of the alphabet (26).

- **Time: O(n + k log k)**, which is O(n) for a fixed alphabet. Counting is one pass over each
  word; comparing the letter sets is O(k); sorting the counts is O(k log k), at most 26 numbers.
- **Space: O(k)** for the two counters: O(1) for lowercase letters.

| Approach | Time | Extra space |
|---|---|---|
| Search over strings | exponential | exponential |
| Search over sorted strings | O(k! · n) or so | O(k! · n) |
| Compare letter sets and sorted counts | O(n + k log k) | O(k) |

Every reasonable version of the counting solution is linear (or O(n log n), if you sort the words
themselves), so the large tests here only make sure you didn't search.

## Pitfalls and variations

- **Comparing only the sorted counts.** `"aabb"` and `"ccdd"` both have the counts 2 and 2, but
  operation 2 can't turn a into c, because c doesn't occur in `"aabb"`.
- **Comparing only the letter sets.** `"aabbc"` and `"abccc"` have the same letters and different
  counts.
- **Comparing *sets* of counts instead of sorted lists.** `"abccdddeee"` has the counts 1, 1, 2,
  3, 3 and `"abbccddeee"` has 1, 2, 2, 2, 3: the same set {1, 2, 3}, the same length, the same
  letters, and still not close.
- **Comparing the sorted words.** That checks operation 1 only (it's
  [Valid Anagram](#/algo/problem/a28_valid_anagram)), and misses every renaming.
- **If operation 2 could rename a letter to one that doesn't occur**, the letter set would no
  longer be invariant, and only the sorted counts would matter.
- **A one-way renaming** (turn every copy of one letter into any other letter, as many times as you
  like): the pairing `word1[i] → word2[i]` must be consistent, as in
  [Isomorphic Strings](#/algo/problem/a75_isomorphic_strings) but in one direction only. And unless
  the words are equal, `word2` must leave at least one of the 26 letters unused, to serve as a
  temporary name when renamings form a cycle (a→b and b→a).
- **Invariants in general.** The same "what can't change?" question settles many puzzles that
  allow operations "any number of times": parity of swaps, the sum of an array under moves that
  keep it, the colours of a chessboard under domino placements.
