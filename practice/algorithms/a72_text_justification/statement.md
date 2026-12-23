Given a list of `words` and a line width `maxWidth`, lay the words out as fully justified text:
a list of lines, each exactly `maxWidth` characters long.

- **Fill each line greedily.** Put as many words on a line as fit, in order, with at least one
  space between neighbouring words. Then start the next line.
- **Spread the spaces.** Pad each line to exactly `maxWidth` by adding spaces between its words,
  as evenly as possible. When they don't divide evenly, the gaps further left get one more space
  than the gaps further right.
- **A line with only one word** is left-justified: the word, then spaces up to `maxWidth`.
- **The last line** is left-justified too: one space between its words, then spaces up to
  `maxWidth`.

A word is a run of non-space characters, and every word fits on a line by itself.

**Example 1**

```
Input:  words = ["The", "quick", "brown", "fox", "jumps", "over", "the", "lazy", "dog."]
        maxWidth = 16
Output: ["The  quick brown",
         "fox  jumps  over",
         "the lazy dog.   "]
```

`"The quick brown"` takes 15 characters with single spaces; adding `" fox"` would make 19. The one
spare space goes to the left gap. The second line has 4 spaces for 2 gaps, 2 each. The last line
keeps single spaces and is padded on the right.

```array
label: line 1
values: T h e _ _ q u i c k _ b r o w n
highlight: 3 4 10
caption: 16 - 13 letters = 3 spaces over 2 gaps: the left gap gets the extra one
```

**Example 2**

```
Input:  words = ["Keep", "it", "simple,", "but", "never", "simplistic."]
        maxWidth = 12
Output: ["Keep      it",
         "simple,  but",
         "never       ",
         "simplistic. "]
```

`"never"` can't share a line with `"simplistic."` (5 + 1 + 11 = 17), so it is alone on its line and
left-justified.

**Example 3**

```
Input:  words = ["to", "be", "or", "not", "to", "be"]
        maxWidth = 14
Output: ["to  be  or not",
         "to be         "]
```

Five spaces over three gaps: two, two, then one.

**Constraints**

- `1 <= len(words) <= 300`
- `1 <= len(words[i]) <= 20`
- `words[i]` contains English letters and symbols, but no spaces.
- `1 <= maxWidth <= 100`
- `len(words[i]) <= maxWidth`
