You are given a string `s` made of lowercase English letters and stars `*`. Each star works like a
backspace key. Going from left to right, each star removes itself together with the **closest
letter to its left that is still there**.

Return the string that is left after every star has been used. The input always allows this:
when a star comes, there is at least one letter to its left still there.

**Example 1**

```
Input:  s = "cod*ee**de"
Output: "code"
```

The first star removes `d`. Then the two stars after `ee` remove both `e`s, and `de` is added at
the end.

```array
label: s
values: c o d * e e * * d e
highlight: 0 1 8 9
dim: 2..7
caption: the highlighted letters survive. Each star took a dimmed letter
```

**Example 2**

```
Input:  s = "ab*c**"
Output: ""
```

Every letter is removed, so the answer is the empty string.

**Example 3**

```
Input:  s = "pqr**s"
Output: "ps"
```

The first star removes `r`. The second star's closest letter still there is `q`: it reaches past
the `r` and the star that are already gone.

**Constraints**

- `1 <= len(s) <= 10^5`
- `s` contains only lowercase English letters and `*`.
- Every star has a letter to remove.
