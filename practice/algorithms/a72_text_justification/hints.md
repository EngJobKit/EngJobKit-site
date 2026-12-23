**Hint 1.** Split the problem in two: first decide which words go on each line, then build each
line's spacing. The first part is greedy: keep adding words while the line, with single spaces,
still fits in `maxWidth`.

**Hint 2.** For a line holding words `i` to `j - 1`, the letters take
`sum(len(w) for w in words[i:j])` characters, there are `j - i - 1` gaps, and
`maxWidth - letters` spaces to share among them. `divmod` gives each gap's base amount and how
many gaps get one extra.

**Hint 3.** The extra spaces go to the leftmost gaps. Two kinds of line are left-justified
instead: the last line, and a line with a single word (which has no gaps, so the division would
fail). For those, join the words with single spaces and pad the right end.

**Hint 4.** Loop with `i = 0`. Set `j = i + 1` and `width = len(words[i])`; while `j < n` and
`width + 1 + len(words[j]) <= maxWidth`, add `1 + len(words[j])` to `width` and increase `j`. Build
the line for `words[i:j]` (left-justified if `j == n` or `j - i == 1`), append it, and set `i = j`.
