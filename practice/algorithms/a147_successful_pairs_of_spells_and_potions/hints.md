**Hint 1.** Trying every spell with every potion is `n * m` products: up to 10^10. Fix one spell.
Which potions work with it?

**Hint 2.** Spell `s` works with potion `p` exactly when `p >= success / s`. So each spell needs a
minimum potion strength, and every potion at least that strong works. If the potions were sorted,
the ones that work would be a suffix.

**Hint 3.** Sort the potions once. For each spell, binary-search for the first potion strong
enough; the count is `m` minus that index. Sorting is O(m log m) and each search O(log m).

**Hint 4.** The minimum strength is `success / s` rounded up. Compute it with integers,
`(success + s - 1) // s`, not with float division. Then `bisect_left` on the sorted potions finds
the first potion at least that strong (a potion exactly at the threshold counts).
