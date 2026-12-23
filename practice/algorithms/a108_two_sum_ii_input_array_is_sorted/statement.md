You are given an array of integers `numbers`, sorted in non-decreasing order, and an integer
`target`. Exactly one pair of positions holds two numbers that add up to `target`. Return those
two positions as `[index1, index2]`, where the positions are **1-based** (the first element is at
position 1) and `index1 < index2`.

An element can't be paired with itself, but two different elements may hold the same value. Use
only O(1) extra space.

**Example 1**

```
Input:  numbers = [1, 3, 4, 7, 9], target = 11
Output: [3, 4]
```

`4 + 7 = 11`, and 4 and 7 are the third and fourth numbers.

```array
label: numbers
values: 1 3 4 7 9
highlight: 2 3
caption: positions 3 and 4 (indices 2 and 3) hold 4 + 7 = 11
```

**Example 2**

```
Input:  numbers = [-4, -1, 0, 5], target = -5
Output: [1, 2]
```

The two negative numbers make `-5`.

**Example 3**

```
Input:  numbers = [2, 2, 5], target = 4
Output: [1, 2]
```

The two 2s are different elements, so together they are a valid pair.

**Constraints**

- `2 <= len(numbers) <= 3 * 10^4`
- `-10^5 <= numbers[i] <= 10^5`
- `numbers` is sorted in non-decreasing order.
- Exactly one pair of positions adds up to `target`.
