## Understand the problem

Only one arrangement leads to a collision: a right-mover with a left-mover somewhere to its right.
They fly toward each other. Every other pair either flies apart (a left-mover to the left of a
right-mover) or travels in the same direction at the same speed, keeping its distance.

| Pair, left to right | Directions | Do they meet? |
|---|---|---|
| `5, -3` | → ← | yes: `-3` explodes |
| `-3, 5` | ← → | no: they fly apart |
| `4, 7` | → → | no: same speed, same direction |
| `-4, -7` | ← ← | no |

So when everything has settled, no right-mover has a left-mover after it. The answer always looks
like **some left-movers, then some right-movers**, either part possibly empty. Example 3 ends as
`[-3, -8, 4]`: two going left, one going right.

Cases worth saying out loud:

- **Equal sizes**: both explode (Example 2).
- **One left-mover can destroy several right-movers** in a row, and then die against a bigger one,
  or escape when it runs out of right-movers (Example 3).
- **Nothing collides** when every asteroid moves the same way, or when all the left-movers come
  first.

## Brute force: resolve collisions one at a time

Find a right-mover with a left-mover directly after it, resolve that collision, and repeat until
no such pair is left:

```python
def asteroidCollision(self, asteroids: list[int]) -> list[int]:
    rocks = list(asteroids)
    while True:
        for i in range(len(rocks) - 1):
            if rocks[i] > 0 > rocks[i + 1]:
                rocks[i : i + 2] = collide(rocks[i], rocks[i + 1])  # what's left of the two
                break
        else:
            return rocks  # no pair collides any more
```

Here `collide(a, b)` returns `[a]`, `[b]` or `[]`, whatever survives the meeting.

Every search starts again from the left: O(n) per collision, and up to n collisions, so
**O(n²)**. Simulating "rounds" of simultaneous collisions is no better. The bad case is one big
left-mover behind thousands of small right-movers: it destroys one per round.

## The key insight: a left-mover fights the nearest survivor first

Go through the asteroids from left to right, and keep the **survivors** of everything seen so far.
They are already settled: left-movers, then right-movers.

- A new asteroid **moving right** can't catch anything to its left. It joins the survivors, for
  now.
- A new asteroid **moving left** flies into the survivors' right-movers, starting with the
  **nearest**: the one added most recently. If it wins, it meets the next nearest, and so on,
  until it loses, ties, or reaches a left-mover, which it can never catch.

"The most recently added survivor first" is a
[stack](#/algo/learn/data-structures/stacks-and-queues). Example 3, `[-3, 2, 5, -8, 4]`:

```array
label: survivors
direction: vertical
values: -3 2 5
pointers: top=2
caption: -3, 2 and 5 are pushed: none of them meet. Then -8 arrives
---
label: survivors
direction: vertical
values: -3 2
pointers: top=1
caption: the top, 5, moves right and is smaller than 8: pop it
---
label: survivors
direction: vertical
values: -3
pointers: top=0
caption: 2 is smaller too: pop it. The top, -3, moves left: no collision
---
label: survivors
direction: vertical
values: -3 -8 4
pointers: top=2
highlight: 1 2
caption: push -8, then 4. The stack, bottom to top, is the answer
```

Each new asteroid goes through the same decision:

```mermaid
flowchart TD
  N["next asteroid x"] --> L{"x moves left and<br/>the top moves right?"}
  L -- no --> P["push x"]:::good
  L -- yes --> C{"compare their sizes"}
  C -- "top smaller" --> Q["pop the top"] --> L
  C -- "same size" --> B["pop the top,<br/>x explodes"]:::bad
  C -- "top bigger" --> X["x explodes"]:::bad
```

**Does this order match what really happens?** The real collisions happen at different times than
the loop processes them, but the result is the same. A left-mover can only ever meet the
right-movers to its left, nearest first: nothing can come between them, because everything in
between moves in step with one of the two. So the fights each asteroid takes part in, and their
order, are fixed, and each fight is decided by size alone.

## The solution

```solution
```

The two `if`s handle all three outcomes without a third branch. A smaller top only pops, so the
loop goes on. A bigger top only sets `alive = False`. An equal top does both, so both asteroids
are gone and the loop stops. `-rock` is the size of the rock, since it is negative inside the loop.

**Why it's correct.** After each asteroid, `survivors` is exactly what would be left of the
asteroids so far if no more came: the loop resolves every collision the new asteroid takes part
in, in the order it meets them, and a surviving left-mover lands on top of another left-mover (or
an empty stack), so the stack keeps its shape. Asteroids further right never change what the
earlier ones did to each other.

## Complexity

- **Time: O(n).** The `while` can pop many asteroids for one new one, but every asteroid is pushed
  at most once and popped at most once, so the whole pass does at most 2n stack operations. That
  is the [amortized](#/algo/learn/complexity/amortized-analysis) argument interviewers want to
  hear.
- **Space: O(n)** for the stack, which is also the answer: when nothing collides, every asteroid is
  on it.

## Pitfalls and variations

- **Colliding in the wrong direction.** `[-2, 1]` flies apart. Testing "signs differ" instead of
  "top moves right and the new one moves left" makes them collide.
- **Not stopping after a tie.** In `[2, 2, -2]` the `-2` destroys one `2` and dies. If the loop
  keeps going, it destroys the second `2` as well.
- **Pushing an asteroid that exploded.** The `alive` flag is what prevents it; a plain `break`
  followed by an unconditional push doesn't.
- **Comparing signed values.** The top is positive and the rock is negative, so compare `top` with
  `-rock` (or with `abs(rock)`), never with `rock`.

**Follow-up: asteroids of different speeds.** Then who meets whom first depends on time. Compute
the meeting time of every neighbouring pair moving toward each other, take the earliest from a
[heap](#/algo/learn/data-structures/heaps), resolve it, and compute the new neighbours' meeting
time: O(n log n).

**Follow-up: count the explosions**, or report which asteroids destroyed which: record them at each
pop.

**Follow-up: asteroids merge instead of exploding**, the bigger one absorbing the smaller one's
size. The same stack works: the rock grows as it pops, and the comparisons use the new size.

**Related.** A right-mover waits on the stack like an open bracket in
[Valid Parentheses](#/algo/problem/a27_valid_parentheses), and a left-mover can cancel several of
them. The "pop while it beats the top" loop is the one in
[Daily Temperatures](#/algo/problem/a128_daily_temperatures), and
[Car Fleet](#/algo/problem/a129_car_fleet) is another problem where things on a line catch up with
each other. See [stacks](#/algo/learn/patterns/stacks-and-monotonic-stacks).
