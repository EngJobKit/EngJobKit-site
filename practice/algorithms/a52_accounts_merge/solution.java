import java.util.*;

class Solution {
    public List<List<String>> accountsMerge(String[][] accounts) {
        // Union-find over account indices. The emails tell us which accounts to join: an account
        // that lists an email seen before belongs with the account that listed it first.
        UnionFind groups = new UnionFind(accounts.length);
        Map<String, Integer> firstAccount = new HashMap<>(); // email -> the first account listing it
        for (int i = 0; i < accounts.length; i++) {
            for (int j = 1; j < accounts[i].length; j++) { // index 0 is the name
                // putIfAbsent returns null if the email is new, else the account already stored.
                Integer first = firstAccount.putIfAbsent(accounts[i][j], i);
                if (first != null) groups.union(i, first);
            }
        }

        // Only now are the groups final, so collect the emails in a second step. The map holds
        // each email once, so there are no duplicates to remove.
        Map<Integer, List<String>> emailsOf = new HashMap<>(); // root account -> the group's emails
        for (Map.Entry<String, Integer> entry : firstAccount.entrySet()) {
            int root = groups.find(entry.getValue());
            emailsOf.computeIfAbsent(root, r -> new ArrayList<>()).add(entry.getKey());
        }

        List<List<String>> merged = new ArrayList<>();
        for (Map.Entry<Integer, List<String>> entry : emailsOf.entrySet()) {
            List<String> person = new ArrayList<>();
            // Every account in a group has the same name, so the root's will do.
            person.add(accounts[entry.getKey()][0]);
            Collections.sort(entry.getValue());
            person.addAll(entry.getValue());
            merged.add(person);
        }
        return merged;
    }

    private static class UnionFind {
        private final int[] parent;
        private final int[] size;

        UnionFind(int n) {
            parent = new int[n];
            size = new int[n];
            for (int i = 0; i < n; i++) parent[i] = i; // every item starts as its own root
            Arrays.fill(size, 1);
        }

        int find(int x) {
            while (parent[x] != x) {
                parent[x] = parent[parent[x]]; // path halving: skip a level as we climb
                x = parent[x];
            }
            return x;
        }

        void union(int a, int b) {
            int ra = find(a), rb = find(b);
            if (ra == rb) return; // already in the same group
            if (size[ra] < size[rb]) {
                int swap = ra;
                ra = rb;
                rb = swap;
            }
            parent[rb] = ra; // the smaller tree goes under the larger
            size[ra] += size[rb];
        }
    }
}
