**Hint 1.** `len(s.split()[-1])` is correct, but it builds a list of every word to use one. The
answer depends only on the end of the string. Where should you start looking?

**Hint 2.** Start at the last character and walk left. The string may end in spaces: what do you
do with them before the last word begins?

**Hint 3.** Two phases. First skip the trailing spaces. Then count non-space characters until you
reach a space or the start of the string.

**Hint 4.** `i = len(s) - 1`; while `s[i]` is a space, decrease `i`; remember `end = i`. Then while
`i >= 0` and `s[i]` isn't a space, decrease `i`. The answer is `end - i`. Check `i >= 0` before
reading `s[i]`: in Python `s[-1]` quietly reads the last character instead of failing.
