**Hint 1.** Solve [House Robber](#/algo/problem/a33_house_robber) first: on a straight street,
`best(i) = max(nums[i] + best(i + 2), best(i + 1))`. What does the ring add? Only one extra
pair of neighbours: the first and last houses.

**Hint 2.** Those two houses can't both be robbed, so every valid plan leaves out house 0 or
leaves out the last house (or both). What is left in each case?

**Hint 3.** Leaving out one end turns the ring into a straight street. Solve the straight problem
on `nums[1:]` and on `nums[:-1]`, and return the larger answer. Each plan for the ring is valid
in at least one of the two streets, and each plan for either street is valid on the ring.

**Hint 4.** Watch the single house: both slices are empty, so return `nums[0]` directly. Each
street takes O(n) time and O(1) space with two running totals.
