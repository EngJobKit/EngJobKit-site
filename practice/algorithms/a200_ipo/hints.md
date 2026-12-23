**Hint 1.** Starting a project doesn't spend capital and profits are never negative, so capital
only goes up. What does that mean for a project you can afford now?

**Hint 2.** At each step, among the projects you can afford, take the one with the largest profit.
Taking a smaller one first can never help: the bigger profit unlocks at least as much, and the
smaller project stays affordable for later.

**Hint 3.** Scanning every project at each step to find that best affordable one is O(n·k). Two
things change from step to step: the set of affordable projects only grows, and you remove its
maximum. Which structures handle "add as they unlock" and "remove the max"?

**Hint 4.** Sort the projects by capital and keep a pointer: as capital grows, move the pointer
forward and push each newly affordable profit onto a max-heap. Then pop the largest profit. If the
heap is empty, nothing is affordable and nothing ever will be: stop.
