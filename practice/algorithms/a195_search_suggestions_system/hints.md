**Hint 1.** Scanning every product for every prefix works, but with 10,000 products and a
1,000-letter search word that is 10 million checks. The suggestions are about alphabetical order,
so what does sorting the products first give you?

**Hint 2.** In a sorted list, the products that start with a given prefix sit next to each other.
Where does that block begin? It begins exactly where the prefix itself would be inserted to keep
the list sorted, which a [binary search](#/algo/learn/patterns/binary-search) finds
(`bisect.bisect_left` in Python).

**Hint 3.** From that position, look at the next three products and keep the ones that really start
with the prefix (there may be fewer than three, or none). As the prefix grows, the block only
moves right, so each search can start where the previous one ended.

**Hint 4.** Another classic answer is a [trie](#/algo/learn/data-structures/tries): insert the
products in sorted order, and let every node keep the first three products that pass through it.
Then walk down one letter per prefix and read off that node's list; once the walk falls off the
trie, every remaining list is empty.
