**Hint 1.** The extra candies go to one kid at a time, and nobody else changes. So for kid `i`, the
only question is whether `candies[i] + extraCandies` is at least every other kid's count.

**Hint 2.** "At least every other count" is the same as "at least the largest count". Which single
number does every kid compare against?

**Hint 3.** Writing `max(candies)` inside the loop gives the right answer but rescans the whole list
for every kid: O(n²). The largest count never changes, so compute it once, before the loop.

**Hint 4.** With `most = max(candies)`, the answer for kid `i` is `candies[i] + extraCandies >=
most`. Use `>=`, not `>`: a tie for the most counts.
