**Hint 1.** Try every start `i` from 0 to `len(haystack) - len(needle)` and compare `needle` with
the characters starting at `i`, stopping at the first mismatch. That is O(n·m) in the worst case,
and it is the answer most interviewers accept for this problem. The follow-up asks for O(n + m).

**Hint 2.** The scan wastes work after a long partial match: on `"aaaaab"` against `"aaab"`, it
matches three a's, fails, moves the start by one and matches the same a's again. After matching
`needle[:j]`, what do you already know about where the next match could start?

**Hint 3.** The text just matched *is* `needle[:j]`. The next candidate start lines up the longest
proper prefix of `needle[:j]` that is also a suffix of it, so you can continue from that length
instead of from 0. Precompute that length for every `j`: the prefix table `lps` of the
Knuth-Morris-Pratt (KMP) algorithm.

**Hint 4.** Scan `haystack` with `i` and keep `j`, the number of needle characters matched. While
`j > 0` and `haystack[i] != needle[j]`, set `j = lps[j - 1]`. Then if they match, `j += 1`; when
`j == len(needle)`, return `i - len(needle) + 1`. Build `lps` with the same loop, matching `needle`
against itself.
