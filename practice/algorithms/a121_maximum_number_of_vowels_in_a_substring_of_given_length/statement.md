Given a string `s` of lowercase English letters and an integer `k`, return the largest number of
vowels in any substring of `s` of length exactly `k`. The vowels are `a`, `e`, `i`, `o` and `u`
(`y` is not a vowel here).

**Example 1**

```
Input:  s = "beautifulday", k = 4
Output: 3
```

`"beau"`, `"eaut"` and `"auti"` each hold three vowels. No four letters in a row hold four.

```array
label: s
values: b e a u t i f u l d a y
highlight: 0..3
caption: "beau" holds three vowels: e, a and u
```

**Example 2**

```
Input:  s = "rhythm", k = 2
Output: 0
```

`s` has no vowels at all.

**Example 3**

```
Input:  s = "queueing", k = 5
Output: 5
```

`"ueuei"` is all vowels, the most a substring of length 5 can have.

**Constraints**

- `1 <= len(s) <= 10^5`
- `s` consists of lowercase English letters.
- `1 <= k <= len(s)`
