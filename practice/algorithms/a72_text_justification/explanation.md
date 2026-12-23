## Understand the problem

This is the layout a word processor does when you choose "justify": every line exactly
`maxWidth` wide, words packed greedily, spaces stretched to fill. Nothing about it needs a clever
algorithm. It is Hard because of the number of rules that must all be right at once, so the
interview is about [working examples](#/algo/learn/approach/clarify-and-work-examples), splitting
the work cleanly and testing the corners.

Restate the four rules with numbers. For Example 1 (`maxWidth = 16`):

| Line | Words | Letters | Gaps | Spaces to share | Per gap |
|---|---|---|---|---|---|
| 1 | The, quick, brown | 13 | 2 | 3 | 2, 1 |
| 2 | fox, jumps, over | 12 | 2 | 4 | 2, 2 |
| 3 (last) | the, lazy, dog. | 11 | 2 | (left-justified) | 1, 1, then 3 at the end |

The cases where code tends to go wrong:

| Case | Example | Rule |
|---|---|---|
| a line with one word | `"never       "` | left-justified, padded right |
| the last line | `"to be         "` | single spaces, padded right, even if it could be spread |
| the last line has one word | `"simplistic. "` | both rules agree |
| a line that fits exactly | `"ab cd ef"` at width 8 | no spaces to share: single gaps |
| everything fits on one line | `["a", "b"]` at width 5 | it is the last line: `"a b  "` |
| spaces that don't divide | 5 spaces over 3 gaps | 2, 2, 1: the extras go left |

Questions to ask: may a word be longer than `maxWidth` (here, no), and does the last line need its
trailing spaces (yes: every line has exactly `maxWidth` characters).

## Brute force: add spaces one at a time

The most literal approach builds each line with single spaces, then adds one more space to each
gap in turn, left to right, wrapping around, until the line is `maxWidth` long:

```python
gaps = [" "] * (len(line_words) - 1)
total = sum(len(w) for w in line_words) + len(gaps)
k = 0
while total < maxWidth:
    gaps[k] += " "
    total += 1
    k = (k + 1) % len(gaps)
```

The round robin gives the leftmost gaps the leftovers, so it is correct, and at O(`maxWidth`) per
line it is fast enough: there's no slow algorithm to beat here, and the tests check correctness
only. But it is a loop where arithmetic will do, and it still needs the same special cases around
it (a one-word line has no gaps, so `% len(gaps)` divides by zero). The cleaner solution splits
the problem into two small phases and computes each gap directly.

## The key insight: pack greedily, then share the spaces with divmod

**Phase 1: choose the words of a line.** The rule says "as many as fit", which is a
[greedy](#/algo/learn/patterns/greedy) choice: keep a running width (letters plus one space per
gap) and add the next word while `width + 1 + len(word) <= maxWidth`. The `+ 1` is the mandatory
space before the new word. On Example 1:

```array
label: words
values: The quick brown fox jumps over the lazy dog.
pointers: i=0 j=3
highlight: 0..2
caption: 3 + 1 + 5 + 1 + 5 = 15 fits; with " fox" it would be 19 > 16
---
label: words
values: The quick brown fox jumps over the lazy dog.
pointers: i=3 j=6
highlight: 3..5
dim: 0..2
caption: 3 + 1 + 5 + 1 + 4 = 14 fits; with " the" it would be 18 > 16
---
label: words
values: The quick brown fox jumps over the lazy dog.
pointers: i=6 j=9
highlight: 6..8
dim: 0..5
caption: j reached the end: this is the last line
```

Greedy is safe because the rule itself is greedy: we're asked for this particular layout, not the
best-looking one (that is a different, harder problem; see the variations).

**Phase 2: build the line.** With `letters` characters of words and `gaps = j - i - 1` gaps, there
are `spaces = maxWidth - letters` spaces to share. `each, extra = divmod(spaces, gaps)` gives every
gap `each` spaces, and the first `extra` gaps one more. That is "as even as possible, extras on the
left" in one line of arithmetic:

```array
label: line
values: t o _ _ b e _ _ o r _ n o t
highlight: 2 3 6 7 10
caption: 14 - 9 letters = 5 spaces, 3 gaps: divmod(5, 3) = (1, 2) gives 2, 2, 1
```

Every line takes one of two paths:

```mermaid
flowchart TD
  A["words i to j - 1"] --> B{"last line, or<br/>only one word?"}
  B -- yes --> L["join with single spaces<br/>pad the right to maxWidth"]:::good
  B -- no --> C["spaces = maxWidth - letters<br/>each, extra = divmod(spaces, gaps)"]
  C --> D["the first extra gaps get each + 1,<br/>the others get each"]:::good
```

## The solution

```solution
```

**Why it's correct.** Phase 1 adds a word exactly when the line with single spaces still fits, so
each line holds as many words as possible, and since the words never exceed `maxWidth`, every line
gets at least one. In phase 2, the gaps receive `each + 1` (the first `extra` of them) or `each`
spaces, which adds up to `each · gaps + extra = spaces`, so the line is exactly `maxWidth` wide; no
two gaps differ by more than one, and the larger ones are on the left. The left-justified branch
covers both special lines, and checking it first means the division never sees zero gaps.

Things to watch for while coding:

- Decide "last line" by `j == n` (the packing reached the end), not by counting lines.
- The padding on left-justified lines is `maxWidth - len(line)`, computed after joining.
- Build each line from a list of pieces and join once, rather than with repeated `+=`.

## Complexity

Let n be the number of words and W = `maxWidth`.

- **Time: O(n + lines · W).** Phase 1 looks at each word once (plus one failed check per line).
  Phase 2 writes each line's W characters once. Since every line holds at least one word, there
  are at most n lines, so this is O(n · W) at worst, and that is also the size of the output.
- **Space: O(W)** for the line being built, besides the output.

## Pitfalls and variations

- **Forgetting the mandatory space** in the fit check (`width + len(word) <= maxWidth`) packs one
  word too many: the line overflows.
- **Dividing by zero gaps** on a one-word line. Handle that line with the left-justified branch.
- **Spreading the last line.** It keeps single spaces even when it has several words.
- **Extras on the right.** `divmod` gives the count; give the extra space to gaps `0` to
  `extra - 1`.
- **Dropping the trailing spaces** of left-justified lines: every line must be exactly `maxWidth`
  long. [Test](#/algo/learn/approach/test-it) with a one-word input, a line that fits exactly and
  words that each fill a whole line.
- **Centered or right-aligned text:** same packing, different padding (for centering, split the
  padding in two).
- **The best-looking layout** (minimum raggedness): choose line breaks to minimize the sum of the
  squares of each line's leftover space. Greedy no longer works, because a short line now can
  avoid a very loose one later. It's a [one-dimensional DP](#/algo/learn/dynamic-programming/one-dimensional-dp)
  like [Word Break](#/algo/problem/a19_word_break): `best[i]` is the cheapest layout of
  `words[i:]`, trying every possible end `j` for the first line, O(n²) in total (or O(n·W/2), since
  a line holds at most about W/2 words).
- **Variable-width fonts:** the same algorithm, with each character's pixel width in place of 1.
