class Solution:
    def minMutation(self, startGene: str, endGene: str, bank: list[str]) -> int:
        if startGene == endGene:
            return 0  # nothing to change
        unseen = set(bank)  # valid genes not reached yet: O(1) membership tests
        if endGene not in unseen:
            return -1  # the last mutation has to produce a valid gene
        unseen.discard(startGene)  # it may be in the bank; never come back to it

        # Breadth-first search by levels: level k holds the genes exactly k mutations from
        # startGene. Each gene is removed from unseen when first reached, so it joins only the
        # first (lowest) level that reaches it.
        level = [startGene]
        mutations = 0
        while level:
            mutations += 1
            next_level = []
            for gene in level:
                # A gene has only 8 * 3 = 24 possible mutations: generate them all and keep the
                # valid ones, instead of comparing the gene with every gene in the bank.
                for i, current in enumerate(gene):
                    for letter in "ACGT":
                        if letter == current:
                            continue
                        mutated = gene[:i] + letter + gene[i + 1 :]
                        if mutated in unseen:
                            if mutated == endGene:
                                return mutations
                            unseen.remove(mutated)
                            next_level.append(mutated)
            level = next_level
        return -1  # every reachable gene explored without producing endGene
