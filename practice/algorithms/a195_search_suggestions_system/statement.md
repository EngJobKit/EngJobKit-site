A store's search box suggests products as the user types. You are given the store's `products`,
a list of distinct names, and the `searchWord` the user types one letter at a time.

After each letter, the box shows up to three products that start with the letters typed so far:
the three that come first in alphabetical order, or all of them if fewer than three match. Return
one list per letter of `searchWord`, holding the suggestions shown after that letter, in
alphabetical order.

**Example 1**

```
Input:  products = ["carpet", "cart", "car", "camera", "crate"], searchWord = "cart"
Output: [["camera", "car", "carpet"], ["camera", "car", "carpet"], ["car", "carpet", "cart"],
         ["cart"]]
```

Four products start with "c" and "ca"; the first three alphabetically are shown. "car" matches
car, carpet and cart, and "cart" matches only cart.

**Example 2**

```
Input:  products = ["tree", "trie", "try"], searchWord = "tea"
Output: [["tree", "trie", "try"], [], []]
```

No product starts with "te", so nothing is shown for it, or for any longer prefix.

**Example 3**

```
Input:  products = ["apricot", "banana", "apple", "app"], searchWord = "app"
Output: [["app", "apple", "apricot"], ["app", "apple", "apricot"], ["app", "apple"]]
```

A product equal to the prefix counts as starting with it, and it comes first: "app" sorts before
"apple".

**Constraints**

- `1 <= products.length <= 10^4`
- `1 <= products[i].length <= 3000`, and the products have at most 6 · 10^4 letters in all.
- All the products are different.
- `1 <= searchWord.length <= 1000`
- `products[i]` and `searchWord` use only lowercase English letters.
