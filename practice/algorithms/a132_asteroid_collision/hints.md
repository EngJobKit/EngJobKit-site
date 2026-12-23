**Hint 1.** Which pairs can ever meet? Look at the directions: a right-mover with a left-mover
somewhere to its right will meet it (unless something else explodes first). A left-mover with a
right-mover to its right flies apart from it.

**Hint 2.** Go through the asteroids from left to right and keep the survivors so far. A new
asteroid moving right can't hit any of them. A new asteroid moving left hits them, starting with
the nearest one. Which survivor is the nearest?

**Hint 3.** The one added most recently, so keep the survivors on a
[stack](#/algo/learn/data-structures/stacks-and-queues). While the new asteroid moves left and the
top moves right, they collide: a smaller top is popped and the new asteroid flies on; a bigger top
destroys the new asteroid; equal sizes destroy both.

**Hint 4.** Push the new asteroid only if it survived: the stack was empty, or the top moves left
too. When the loop is over, the stack is the answer, left to right. Each asteroid is pushed and
popped at most once, so the total is O(n).
