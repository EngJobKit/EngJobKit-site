You hold a hand of cards, where `hand[i]` is the number written on card `i`. Numbers can repeat.
You want to split the whole hand into groups so that each group has exactly `groupSize` cards
with **consecutive** numbers, such as 6, 7, 8 for a group size of 3. Every card must go into
exactly one group.

Return `True` if the hand can be split this way, and `False` otherwise.

**Example 1**

```
Input:  hand = [5, 3, 4, 10, 9, 11], groupSize = 3
Output: True
```

The groups are 3, 4, 5 and 9, 10, 11.

**Example 2**

```
Input:  hand = [1, 2, 2, 3, 4, 4], groupSize = 3
Output: False
```

The 1 can only be in the group 1, 2, 3. That leaves 2, 4, 4, and the 2 would need a 3 to go with
it.

```array
label: sorted
values: 1 2 2 3 4 4
highlight: 0 1 3
caption: 1, 2, 3 is forced; 2, 4, 4 is left over, with no 3
```

**Example 3**

```
Input:  hand = [4, 6, 5, 6, 5, 7], groupSize = 2
Output: True
```

The groups are 4, 5 and 5, 6 and 6, 7. The two 5s end up in different groups, and so do the two
6s.

**Constraints**

- `1 <= len(hand) <= 2 * 10^4`
- `0 <= hand[i] <= 10^9`
- `1 <= groupSize <= len(hand)`
