**Hint 1.** Only the count of each label matters, not the order the tasks are listed in. Count
them first: there are at most 26 labels.

**Hint 2.** Whenever the processor is free, which ready label should it run? Try the label with
the fewest remaining tasks on `["A", "A", "A", "B", "C"]` with `n = 2`, then the label with the
most. The label with the most remaining tasks is the one that can force idle time later.

**Hint 3.** Keep the ready labels in a max-heap by remaining count, and the labels that are cooling
down in a queue with the time they become ready again. Cooling labels come back in the order they
went in, because every cooldown has the same length.

**Hint 4.** `n` can be as large as 10^4, so the answer can reach about 10^8: don't step through
idle units one by one. When the heap is empty, jump straight to the time the first cooling label
is ready. (Or count: with `m` the largest count and `p` the number of labels that have it, the
answer is `max(len(tasks), (m - 1) * (n + 1) + p)`.)
