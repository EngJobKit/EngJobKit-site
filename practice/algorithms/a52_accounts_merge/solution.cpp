#include <bits/stdc++.h>
using namespace std;

class UnionFind {
public:
    // Every item starts as its own root, alone in its group.
    explicit UnionFind(int n) : parent(n), size(n, 1) { iota(parent.begin(), parent.end(), 0); }

    int find(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];  // path halving: skip a level as we climb
            x = parent[x];
        }
        return x;
    }

    void unite(int a, int b) {  // "union" is a C++ keyword
        int ra = find(a), rb = find(b);
        if (ra == rb) return;  // already in the same group
        if (size[ra] < size[rb]) swap(ra, rb);
        parent[rb] = ra;  // the smaller tree goes under the larger
        size[ra] += size[rb];
    }

private:
    vector<int> parent;
    vector<int> size;
};

class Solution {
public:
    vector<vector<string>> accountsMerge(vector<vector<string>>& accounts) {
        // Union-find over account indices. The emails tell us which accounts to join: an account
        // that lists an email seen before belongs with the account that listed it first.
        int n = accounts.size();
        UnionFind groups(n);
        unordered_map<string, int> firstAccount;  // email -> the first account that lists it
        for (int i = 0; i < n; i++) {
            for (size_t j = 1; j < accounts[i].size(); j++) {  // index 0 is the name
                // try_emplace adds the email only if it's new, and says whether it did.
                auto [entry, isNew] = firstAccount.try_emplace(accounts[i][j], i);
                if (!isNew) groups.unite(i, entry->second);
            }
        }

        // Only now are the groups final, so collect the emails in a second step. The map holds
        // each email once, so there are no duplicates to remove.
        unordered_map<int, vector<string>> emailsOf;  // root account -> the group's emails
        for (const auto& [email, account] : firstAccount) {
            emailsOf[groups.find(account)].push_back(email);
        }

        vector<vector<string>> merged;
        for (auto& [root, emails] : emailsOf) {
            sort(emails.begin(), emails.end());
            // Every account in a group has the same name, so the root's will do.
            vector<string> person = {accounts[root][0]};
            person.insert(person.end(), emails.begin(), emails.end());
            merged.push_back(person);
        }
        return merged;
    }
};
