**Hint 1.** The largest rectangle can't be made any taller, so it is exactly as tall as the
shortest bar it covers. So look at each bar in turn: how wide can a rectangle get if this bar sets
its height?

**Hint 2.** It grows left and right until it meets a bar that is **shorter**. So for each bar you
need the nearest shorter bar on either side. Scanning for them is O(n²). Which tool finds the
nearest smaller element for every position in one pass?

**Hint 3.** Keep a [monotonic stack](#/algo/learn/patterns/stacks-and-monotonic-stacks) of bars
whose rectangle can still grow to the right. Their heights go up from bottom to top. When a shorter
bar arrives, every taller bar on the stack has just found where its rectangle ends.

**Hint 4.** When bar `i` pops a bar, the right edge is `i`, and the left edge is the bar now on top
of the stack (or -1 if it's empty): the width is `i - left - 1`. Bars still on the stack at the end
need popping too. Adding a bar of height 0 after the last one does that for you.
