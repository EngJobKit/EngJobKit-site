import java.util.*;

class Solution {
    public int minMutation(String startGene, String endGene, String[] bank) {
        if (startGene.equals(endGene)) return 0; // nothing to change
        Set<String> unseen = new HashSet<>(Arrays.asList(bank)); // valid genes not reached yet
        if (!unseen.contains(endGene)) return -1; // the last mutation must produce a valid gene
        unseen.remove(startGene); // it may be in the bank; never come back to it

        // Breadth-first search by levels: level k holds the genes exactly k mutations away. A
        // gene leaves unseen when first reached, so it joins only the lowest level.
        List<String> level = new ArrayList<>(List.of(startGene));
        int mutations = 0;
        while (!level.isEmpty()) {
            mutations++;
            List<String> nextLevel = new ArrayList<>();
            for (String gene : level) {
                // Only 8 * 3 = 24 possible mutations: generate them and keep the valid ones.
                char[] letters = gene.toCharArray();
                for (int i = 0; i < letters.length; i++) {
                    char current = letters[i];
                    for (char letter : new char[] {'A', 'C', 'G', 'T'}) {
                        if (letter == current) continue;
                        letters[i] = letter;
                        String mutated = new String(letters);
                        if (unseen.remove(mutated)) { // valid, and reached for the first time
                            if (mutated.equals(endGene)) return mutations;
                            nextLevel.add(mutated);
                        }
                    }
                    letters[i] = current; // put it back before changing the next position
                }
            }
            level = nextLevel;
        }
        return -1; // every reachable gene explored without producing endGene
    }
}
