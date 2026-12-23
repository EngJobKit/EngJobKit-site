**Hint 1.** The simplest correct method writes every string of `2n` parentheses and keeps the
balanced ones. Most of those strings go wrong early: `)` as the first character can never be
fixed. Can you stop as soon as a string goes wrong?

**Hint 2.** Build the string one character at a time and keep two counts: how many `(` and how
many `)` you have written. Which counts make `(` a legal next character? Which make `)` legal?

**Hint 3.** You may add `(` while fewer than `n` are written, and `)` only while fewer `)` than
`(` are written (there is something open to close). With those two rules, every partial string
can still be finished, so every branch of the
[backtracking](#/algo/learn/patterns/backtracking) ends in an answer.

**Hint 4.** Recurse with the counts as parameters. When the string has `2n` characters, record
it. Keep one list of characters, append before each recursive call and pop after it, and join
the list only when you record an answer.
