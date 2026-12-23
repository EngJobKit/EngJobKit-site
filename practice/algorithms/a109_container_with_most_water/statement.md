Picture `n` thin vertical walls standing on a flat floor, one at each position `0` to `n - 1`. Wall
`i` is `height[i]` tall.

Choose two walls. Together with the floor they make a container, and it fills with water up to the
top of the **shorter** of the two (any higher and the water spills over it). The amount of water is
that height times the distance between the walls:

`min(height[i], height[j]) * (j - i)`

The walls standing between the two you choose don't get in the way: they are thin, so they don't
take up room or split the water. Return the most water one container can hold.

**Example 1**

```
Input:  height = [2, 5, 4, 8, 3, 6]
Output: 20
```

Walls 1 and 5 are 5 and 6 tall, 4 apart. The water stops at the shorter wall, 5, so the
container holds 5 × 4 = 20. The two tallest walls, 3 and 5, hold only 6 × 2 = 12.

```array
label: height
values: 2 5 4 8 3 6
highlight: 1 5
caption: min(5, 6) × (5 - 1) = 20
```

**Example 2**

```
Input:  height = [1, 9, 9, 1]
Output: 9
```

The two 9s are only 1 apart, but that beats the widest container, which is 1 tall and 3 wide.

**Example 3**

```
Input:  height = [4, 0, 0, 4]
Output: 12
```

The empty positions between the walls don't matter: the outer walls hold 4 × 3 = 12.

**Constraints**

- `2 <= len(height) <= 10^5`
- `0 <= height[i] <= 10^4`
