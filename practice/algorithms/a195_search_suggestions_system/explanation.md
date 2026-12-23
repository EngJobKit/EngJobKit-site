## Understand the problem

For each prefix of `searchWord` (its first letter, its first two letters, and so on), find the
products that start with it and report the three smallest in alphabetical order. On Example 1:

| Typed | Products that start with it | Shown |
|---|---|---|
| c | camera, car, carpet, cart, crate | camera, car, carpet |
| ca | camera, car, carpet, cart | camera, car, carpet |
| car | car, carpet, cart | car, carpet, cart |
| cart | cart | cart |

Points to get right:

- **Alphabetical, not shortest first.** "maaaa" comes before "mb". A product equal to the prefix
  comes before everything longer that starts with it ("app" before "apple").
- **One list per letter.** Once nothing matches (Example 2's "te"), every longer prefix matches
  nothing either, but its empty list must still be there.
- **The search word can be longer than every product**, and products shorter than the prefix can't
  match it.

## Brute force: scan everything for every prefix

Sort the products once, then for each prefix keep the ones that start with it and take the first
three:

```python
ordered = sorted(products)
for i in range(1, len(searchWord) + 1):
    matches = [p for p in ordered if p.startswith(searchWord[:i])]
    suggestions.append(matches[:3])
```

That is O(L · n) prefix checks for a search word of length L and n products: 10 million for a
1,000-letter word and 10,000 products, over half a second in Python. Most of the work is wasted:
after sorting, the matching products are all in one place, and only three of them are needed.

## The key insight: in sorted order, a prefix's products form one block

Sort the products. Every product that starts with a prefix `p` is at least `p` (it is `p` with
letters added), and every product larger than `p` that *doesn't* start with it differs from `p`
somewhere inside the first `len(p)` letters, so it is also larger than everything that does. The
matches therefore sit in one unbroken block, and the block starts at the position where `p` would
be inserted: the first product `>= p`. A binary search finds that position in O(log n)
comparisons, and the suggestions are the next three products, as long as they start with `p`.

On Example 1's sorted list, the block for each prefix:

```array
label: sorted
values: camera car carpet cart crate
pointers: start=0
highlight: 0..2
caption: "c": the block is 0 to 4; show the first three
---
label: sorted
values: camera car carpet cart crate
pointers: start=0
highlight: 0..2
caption: "ca": camera is still the first product >= "ca"; crate drops out
---
label: sorted
values: camera car carpet cart crate
pointers: start=1
highlight: 1..3
caption: "car": the first product >= "car" is car itself
---
label: sorted
values: camera car carpet cart crate
pointers: start=3
highlight: 3
dim: 4
caption: "cart": cart, then crate, which doesn't start with "cart"
```

The start only ever moves right: a longer prefix is larger than a shorter one, so its block can't
begin earlier. Each search can begin where the last one ended. This is
[binary search](#/algo/learn/patterns/binary-search) for an insertion point, on strings instead of
numbers; see also [sorting and searching](#/algo/learn/data-structures/sorting-and-searching).

## The solution

```solution
```

`bisect_left(products, prefix, start)` returns the first index at or after `start` whose product is
`>= prefix`. If that product (or one of the next two) doesn't start with the prefix, the block is
shorter than three, so the comprehension filters it out. When nothing matches, the slice holds no
match and the list is empty. And when `start` reaches the end of the list, the slice is simply
empty.

## Another way: a trie

The textbook structure for prefixes is a [trie](#/algo/learn/data-structures/tries): one node per
prefix of some product. Insert the products in sorted order and let every node keep the first three
products that pass through it; those are the three smallest with that node's prefix. Answering is
then one step down per letter:

```python
class Solution:
    def suggestedProducts(self, products: list[str], searchWord: str) -> list[list[str]]:
        root = {}
        for product in sorted(products):
            node = root
            for ch in product:
                node = node.setdefault(ch, {})
                top = node.setdefault("$", [])  # "$" can't be a letter: the node's suggestions
                if len(top) < 3:
                    top.append(product)
        suggestions, node = [], root
        for ch in searchWord:
            node = node.get(ch) if node is not None else None
            suggestions.append(node["$"] if node is not None else [])
        return suggestions
```

The queries are O(L) in total, but building the trie touches every letter of every product and
creates a node per distinct prefix, a lot of memory for 60,000 letters. The sorted list needs no
extra structure at all. An interviewer will be happy with either; the trie is the better fit when
the product list is fixed and many different words are searched, or when "first three" becomes
"three most popular".

## Complexity

With n products of average length m and a search word of length L:

- **Time: O(m · n log n)** to sort (each comparison reads up to m letters), plus O(log n) string
  comparisons per prefix for the binary searches, O(L² log n) letters at worst but far less in
  practice, since a comparison stops at the first letter that differs.
- **Space: O(n)** for the sorted copy (sorting in place would need none, but changes the caller's
  list), plus the answer.

## Pitfalls and variations

- **Sorting by length** or by anything but plain string order gives the wrong three. Python's,
  Java's and C++'s default string comparisons are exactly alphabetical for lowercase letters.
- **Starting the scan at the insertion point without checking** shows products that come after the
  block: "crate" for the prefix "cart".
- **Breaking out of the loop** when a prefix matches nothing is fine only if the empty lists for
  the remaining letters are still added.
- **Two pointers** work too: keep the block as `[lo, hi]` and, for each new letter at position `i`,
  move `lo` right past products whose letter `i` is missing or too small, and `hi` left past
  products whose letter `i` is too big. Both pointers only move inward, O(n + L) after sorting.
- **Variations:** suggestions ranked by popularity (keep the top three counts at each trie node,
  or a small heap), a design question for an autocomplete service, and
  [Replace Words](#/algo/problem/a49_replace_words), another prefix problem solved with a trie.
