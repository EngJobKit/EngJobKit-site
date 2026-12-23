A city runs several bus lines. `routes[i]` lists the stops of bus `i`, which drives them in a loop
forever: `routes[0] = [4, 9, 2]` means bus 0 goes 4 → 9 → 2 → 4 → 9 → ... So once you are on a
bus, you can ride it to any stop on its route.

You start at stop `source`, not on any bus, and want to get to stop `target`. You can only travel
by bus, and you can change buses at any stop the two buses share. Return the **fewest buses** you
need to take to get from `source` to `target`, or `-1` if it can't be done.

**Example 1**

```
Input:  routes = [[1, 4, 6], [6, 8, 10], [10, 3]], source = 1, target = 3
Output: 3
```

Take bus 0 from 1 to 6, change to bus 1 and ride to 10, then take bus 2 to 3.

**Example 2**

```
Input:  routes = [[1, 2, 3, 4, 5], [3, 30], [30, 40], [5, 40]], source = 1, target = 40
Output: 2
```

Bus 0, then bus 3 from stop 5 gets there with two buses. Changing at stop 3 instead needs three
(buses 0, 1 and 2). What counts is the number of buses, not the number of stops passed.

```mermaid
flowchart LR
  s1((1)):::accent --- b0[bus 0]
  b0 --- s3((3))
  b0 --- s5((5))
  s3 --- b1[bus 1]
  b1 --- s30((30))
  s30 --- b2[bus 2]
  b2 --- s40((40)):::good
  s5 --- b3[bus 3]:::good
  b3 --- s40
```

**Example 3**

```
Input:  routes = [[1, 2], [3, 4]], source = 1, target = 4
Output: -1
```

The two buses share no stop, so you can never get from the first line to the second.

**Constraints**

- `1 <= len(routes) <= 500`
- `1 <= len(routes[i]) <= 10^5`, and the stops of one route are all different.
- The total number of stops over all routes is at most `10^5`.
- `0 <= routes[i][j] < 10^6`
- `0 <= source, target < 10^6`
