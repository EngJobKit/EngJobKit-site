class FreqStack:
    def __init__(self) -> None:
        # val -> how many copies of it are in the stack right now.
        self.freq: dict[int, int] = {}
        # f -> a stack of the values that have reached frequency f, in the order they got
        # there. A value with 3 copies appears in groups[1], groups[2] and groups[3]: each
        # entry stands for one of its copies.
        self.groups: dict[int, list[int]] = {}
        self.top_freq = 0  # the highest frequency in the stack

    def push(self, val: int) -> None:
        f = self.freq.get(val, 0) + 1
        self.freq[val] = f
        # This copy is the val's f-th: it goes on top of group f. The lower groups keep the
        # val's earlier copies where they are.
        self.groups.setdefault(f, []).append(val)
        self.top_freq = max(self.top_freq, f)

    def pop(self) -> int:
        # The most frequent values are exactly those in the top group, and among them the
        # one closest to the top of the stack is the one that reached that frequency last:
        # the top of that group's stack.
        group = self.groups[self.top_freq]
        val = group.pop()
        self.freq[val] -= 1  # val's other copies stay in the lower groups, still in order
        if not group:
            # Nothing has the top frequency any more. Some value is one below it: the value
            # just popped, which still sits in the group below.
            self.top_freq -= 1
        return val
