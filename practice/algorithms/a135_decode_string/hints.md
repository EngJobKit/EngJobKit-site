**Hint 1.** You can't write out a group until you reach its `]`, because only then is its text
complete, and the text may contain groups of its own. Which group closes first: the one that
opened first, or the one that opened last?

**Hint 2.** The one that opened last, like brackets in
[Valid Parentheses](#/algo/problem/a27_valid_parentheses). So use a
[stack](#/algo/learn/patterns/stacks-and-monotonic-stacks): at each `[`, push what you will need
at the matching `]`. What is that?

**Hint 3.** At `]` you need the count `k`, and the text that belongs to this group. One way: at `[`,
push the count and the text decoded so far, then start a fresh string. At `]`, pop them and set the
current string to `previous + k * current`.

**Hint 4.** Read counts digit by digit (`k = k * 10 + digit`), since `12[c]` has two, and reset
`k` to 0 after pushing it. A variant that avoids copying text at every level: decode into one
output list, push only the position where each group starts, and at `]` append that slice `k - 1`
more times.
