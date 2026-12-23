Given a string `s` of letters, return the length of the longest palindrome you can build from its
letters. You may use each letter of `s` at most once and arrange the chosen letters in any order.

A palindrome reads the same forwards and backwards. Letters are case-sensitive: `"Aa"` is not a
palindrome.

**Example 1**

```
Input:  s = "racecars"
Output: 7
```

"racecar" uses every letter except the s.

**Example 2**

```
Input:  s = "Bob"
Output: 1
```

B and b are different letters, so no two letters match. Any single letter is a palindrome.

**Example 3**

```
Input:  s = "aaabbbcc"
Output: 7
```

For example "bcaaacb": all three a's (one of them in the middle), two of the b's and both c's.
The third b can't be placed, because only one letter can sit in the middle.

```array
label: palindrome
values: b c a a a c b
highlight: 3
caption: pairs mirror each other around one middle letter
```

**Constraints**

- `1 <= len(s) <= 5 × 10^4`
- `s` consists of lowercase and uppercase English letters.
