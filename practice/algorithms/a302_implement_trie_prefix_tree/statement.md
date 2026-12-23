A **trie** (said "try"), or prefix tree, stores a set of words so that both whole words and
beginnings of words can be looked up quickly. Autocomplete and spell checkers are built on one.
Implement the class `Trie`:

- `Trie()` creates an empty trie.
- `insert(word)` adds `word` to the trie. Inserting a word that is already there changes nothing.
- `search(word)` returns `True` if `word` has been inserted, and `False` otherwise. Only whole
  words count: after `insert("card")`, `search("car")` is `False`.
- `startsWith(prefix)` returns `True` if at least one inserted word starts with `prefix`, and
  `False` otherwise. A word starts with itself: after `insert("card")`, `startsWith("card")` is
  `True`.

Each call should take time proportional to the length of its argument, however many words the
trie already holds.

Each test makes a sequence of calls on one new `Trie` and checks what every call returns. In the
examples, `->` shows a call's result; the other calls return nothing.

**Example 1**

```
Trie()
insert("card")
search("car")       -> False
startsWith("car")   -> True
insert("car")
search("car")       -> True
startsWith("cart")  -> False
```

At first `car` is only the beginning of `card`, so `search` says no and `startsWith` says yes.
Once `car` is inserted as a word of its own, `search` finds it. No word starts with `cart`.

**Example 2**

```
Trie()
insert("tea")
insert("ten")
insert("tea")
search("te")        -> False
startsWith("te")    -> True
search("ten")       -> True
startsWith("teas")  -> False
```

`tea` and `ten` share the beginning `te`, which is not a word itself. Inserting `tea` a second time
changes nothing. A prefix longer than every word can't be the start of any of them.

**Example 3**

```
Trie()
startsWith("a")     -> False
insert("a")
search("a")         -> True
startsWith("a")     -> True
```

An empty trie holds no words, so nothing starts with `a`. A one-letter word is both a word and a
prefix.

**Constraints**

- `1 <= len(word), len(prefix) <= 2000`
- `word` and `prefix` consist of lowercase English letters.
- At most `3 * 10^4` calls in total.
