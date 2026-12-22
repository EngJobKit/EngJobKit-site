You are given a list of word roots, `dictionary`, and a `sentence` of words separated by single
spaces.

Replace every word that starts with a root by that root. If a word starts with several roots, use
the **shortest** one. A word that starts with no root stays as it is. Return the new sentence,
with its words in the same order and single spaces between them.

**Example 1**

```
Input:  dictionary = ["under", "un", "re"], sentence = "undertake the rerun unless it rains"
Output: "un the re un it rains"
```

`undertake` starts with both `under` and `un`, and `un` is shorter. `rerun` starts with `re`, and
`unless` with `un`. The words `the`, `it` and `rains` start with none of the roots.

**Example 2**

```
Input:  dictionary = ["pen"], sentence = "open the pencil case"
Output: "open the pen case"
```

`open` contains `pen`, but doesn't start with it.

**Example 3**

```
Input:  dictionary = ["sunny", "sunlight"], sentence = "sun sunny sunnier"
Output: "sun sunny sunnier"
```

`sun` is shorter than both roots. `sunny` is a root itself, so replacing it changes nothing, and
`sunnier` parts from `sunny` at its fifth letter.

**Constraints**

- `1 <= len(dictionary) <= 10^4`
- `1 <= len(dictionary[i]) <= 100`
- `1 <= len(sentence) <= 10^5`
- The roots and the words consist of lowercase English letters.
- The sentence has no leading or trailing space, and exactly one space between words.
