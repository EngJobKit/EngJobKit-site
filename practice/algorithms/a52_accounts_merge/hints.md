**Hint 1.** Forget the names: only shared emails link accounts. Draw the accounts as nodes, with an
edge between two that share an email. What is one person in this picture?

**Hint 2.** One person is a connected component. Comparing every pair of accounts to find the edges
is O(n²). When you read an email, how could you tell at once which earlier account had it?

**Hint 3.** Keep a dict from each email to the first account that listed it. If the email is already
there, this account and that one belong together. Those links arrive one at a time and groups have
to merge: that is a job for [union-find](#/algo/learn/data-structures/union-find), over the account
indices.

**Hint 4.** Work in two steps. First go through all the accounts and union each one with the first
account of every email it lists. Only when that is finished, go through the dict and add each email
to the list of its account's root: `groups.find(first_account[email])`. Then sort each list and put
the name in front.
