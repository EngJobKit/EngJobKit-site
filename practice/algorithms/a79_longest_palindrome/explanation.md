## Understand the problem

We choose some of the letters of `s` and arrange them; their order in `s` doesn't matter. (That's
the difference from [Longest Palindromic Substring](#/algo/problem/a26_longest_palindromic_substring),
which must keep a contiguous piece of `s` as it is.) We only need the length.

Fold a palindrome in half and every letter lands on a copy of itself, except the middle letter
when the length is odd:

```array
label: racecar
values: r a c e c a r
highlight: 3
caption: r, a and c come in mirrored pairs; e sits alone in the middle
```

So a palindrome is some **pairs** of equal letters plus **at most one** single letter in the
middle.

| `s` | Answer | Why |
|---|---|---|
| `"racecars"` | 7 | three pairs (r, a, c) and a middle letter |
| `"Bob"` | 1 | no pairs: B and b differ |
| `"aaabbbcc"` | 7 | pairs: one a, one b, one c, plus a middle letter |
| `"aabb"` | 4 | two pairs, nothing left for the middle |
| `"zzzzz"` | 5 | two pairs and the fifth z in the middle |

## Brute force

Trying every subset of letters and checking whether it can be arranged into a palindrome is
correct and hopeless: 2^n subsets.

A sensible brute force builds the pairs directly: take any letter, search the rest for a copy of
it, and if there is one, remove both and add 2 to the length. A letter with no copy left can only
be the middle letter.

```array
label: s
values: a a a b b b c c
pointers: take=7
caption: take the last c and search for another: found at index 6, length 2
---
label: s
values: a a a b b b c c
pointers: take=5
dim: 6 7
caption: the last b pairs with the b at index 3: length 4
---
label: s
values: a a a b b b c c
pointers: take=4
dim: 3 5 6 7
caption: the next b has no partner left: it can only be the middle
```

Each search scans the remaining letters, so this is **O(n²)**: about a billion steps for 5 × 10^4
letters arranged badly. But look at what it computes: for each letter, how many pairs its copies
make. That only depends on how many copies there are.

## The key insight: count the letters

A letter that appears `c` times gives `c // 2` pairs, and with them `2 * (c // 2)` letters of the
palindrome. Pairs of different letters never get in each other's way, so all of them can be used.
After that, if any letter has a copy left over (an odd count), one leftover goes in the middle.
Only one, because the middle has room for one letter.

Count with a [hash map](#/algo/learn/data-structures/hash-maps-and-sets) from letter to count.
Example 3, `"aaabbbcc"`:

```grid
collabels: a b c
rowlabels: count pairs
3 3 2
1 1 1
caption: 3 pairs, which is 6 letters
---
collabels: a b c
rowlabels: count pairs
3 3 2
1 1 1
highlight: 0,0
caption: a has a leftover (and so does b): one leftover goes in the middle, 7
```

Taking every pair and one middle letter is a [greedy](#/algo/learn/patterns/greedy) choice that
can't be beaten: any palindrome is pairs plus at most one middle letter, and no letter can give
more than `c // 2` pairs.

## The solution

```solution
```

Why it works: the loop adds every pair that any palindrome could use, and the final step adds the
one middle letter whenever a letter has an odd count. The result is achievable (write the pairs on
the outside, mirrored, and the leftover in the middle) and nothing longer is.

There's a shortcut worth knowing: every letter is used except one copy of each letter with an odd
count, and then one of those comes back for the middle. So the answer is
`len(s) - odd + (1 if odd > 0 else 0)`, where `odd` is the number of letters with an odd count.

## Complexity

- **Time: O(n).** One pass to count, then one pass over at most 52 counts.
- **Space: O(1).** The dict holds at most 52 keys, one per lowercase and uppercase letter. For an
  alphabet of k characters, it's O(k).

| Approach | Time | Extra space |
|---|---|---|
| Every subset | O(2^n · n) | O(n) |
| Pair letters off by searching | O(n²) | O(n) |
| Count, then add up pairs | O(n) | O(1) for a fixed alphabet |

## Pitfalls and variations

- **Adding every odd count in full.** `"abc"` would give 3, but `"abc"` has no palindrome longer
  than 1. An odd count contributes `c - 1`, and only one letter gets its last copy back.
- **Adding 1 for each odd count**, instead of once in total.
- **Forgetting the middle letter** gives `"Bob"` an answer of 0. Any single letter is a palindrome.
- **Lower-casing first.** It changes the problem: `"Bob"` would become `"bob"`, length 3. Here
  the letters are case-sensitive.
- **Tracking odd counts with a set.** Add a letter when it's absent and remove it when it's present
  (a toggle): at the end, the set holds exactly the letters with odd counts, and its size is `odd`
  in the shortcut above.
- **Can all of `s` be rearranged into a palindrome?** (Palindrome Permutation): yes exactly when at
  most one letter has an odd count.
- **Build the palindrome itself:** write half of each letter's pairs, then the middle letter, then
  the first half reversed. Writing the letters in alphabetical order gives the smallest such
  palindrome.
- **Two-letter words instead of letters** (the longest palindrome made by joining words like
  `"ab"`, `"ba"`, `"cc"`): a word pairs with its reverse, and one word that is its own reverse,
  such as `"cc"`, can sit in the middle. The same counting, with a dict keyed by word.
