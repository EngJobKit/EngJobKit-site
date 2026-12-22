from collections import defaultdict


class UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n))  # every item starts as its own root, alone in its group
        self.size = [1] * n

    def find(self, x: int) -> int:
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]  # path halving: skip a level as we climb
            x = self.parent[x]
        return x

    def union(self, a: int, b: int) -> None:
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return  # already in the same group
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra  # the smaller tree goes under the larger
        self.size[ra] += self.size[rb]


class Solution:
    def accountsMerge(self, accounts: list[list[str]]) -> list[list[str]]:
        # Union-find over account indices. The emails tell us which accounts to join: an account
        # that lists an email seen before belongs with the account that listed it first.
        groups = UnionFind(len(accounts))
        first_account: dict[str, int] = {}  # email -> the first account that lists it
        for i, (_, *emails) in enumerate(accounts):
            for email in emails:
                if email in first_account:
                    groups.union(i, first_account[email])
                else:
                    first_account[email] = i

        # Only now are the groups final, so collect the emails in a second step. The dict holds
        # each email once, so there are no duplicates to remove.
        merged = defaultdict(list)  # root account -> the group's emails
        for email, i in first_account.items():
            merged[groups.find(i)].append(email)

        # Every account in a group has the same name, so the root's will do.
        return [[accounts[root][0], *sorted(emails)] for root, emails in merged.items()]
