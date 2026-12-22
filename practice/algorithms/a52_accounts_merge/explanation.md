## Understand the problem

Forget the names for a moment. Accounts are nodes, and two accounts are linked when they list the
same email. One person is then a **connected component**: every account you can reach through
shared emails. In Example 1:

```mermaid
flowchart LR
  a0["account 0"]:::accent -- "mk#64;work.test" --- a3["account 3"]:::accent
  a3 -- "m99#64;club.test" --- a2["account 2"]:::accent
  a1["account 1"]:::good
```

Accounts 0 and 2 share nothing directly, but both are linked to account 3, so all three merge.
The answer has one list per component: the name, then every email in it.

Questions worth asking before you start, and what the statement says:

| Question | Answer |
|---|---|
| Does an equal name mean the same person? | No. Only a shared email does (Example 2) |
| Can linked accounts have different names? | No, so any account of the group can supply the name |
| Can one account list an email twice? | Yes. It must come out once (Example 3) |
| Does the order of the output matter? | The emails are sorted; the accounts can be in any order |

## Brute force: compare every pair

Turn each account's emails into a set. For every pair of accounts, check whether the sets
intersect, and add an edge if so. Then walk the components:

```python
sets = [set(emails) for _, *emails in accounts]
linked = [[] for _ in accounts]
for i in range(len(accounts)):
    for j in range(i):
        if sets[i] & sets[j]:
            linked[i].append(j)
            linked[j].append(i)
```

It's correct, but **O(n²)** set intersections: 50 million for 10,000 accounts, even when nobody
shares anything.

A tempting shortcut is one pass that keeps a list of merged people, adding each account to the
first person it shares an email with. That is wrong, not just slow. A new account can match **two**
people found earlier, and then those two must merge as well:

```mermaid
flowchart LR
  p1["person 1<br/>account 0"]:::accent
  p2["person 2<br/>account 2"]:::purple
  n["account 3 arrives"]:::warn
  n -- "shares mk#64;work.test" --> p1
  n -- "shares m99#64;club.test" --> p2
```

## The key insight: let each email point to an account

The pairwise search asks "do these two accounts share an email?" for every pair. Turn it round and
ask each email: **who listed you first?** A dict from email to account index answers in O(1), the
usual [hashing](#/algo/learn/patterns/hashing) move. If account 3 lists an email that account 2
listed first, then 2 and 3 are the same person.

Linking each account to only the *first* one with that email is enough. If accounts 2, 5 and 9 all
list it, the links 5-2 and 9-2 already put all three in one group.

Now the links arrive one at a time, and each may merge two groups that have been growing
separately. That is what [union-find](#/algo/learn/data-structures/union-find) is for. The items
are the account indices, and `union(i, first_account[email])` merges two people:

| Read | Email seen before? | Action |
|---|---|---|
| account 0 | `maya@home.test` and `mk@work.test` are new | both point to account 0 |
| account 1 | `leo@home.test` is new | points to account 1 |
| account 2 | `maya@club.test` and `m99@club.test` are new | both point to account 2 |
| account 3 | `m99@club.test` was first listed by 2 | `union(3, 2)` |
| | `mk@work.test` was first listed by 0 | `union(3, 0)` |

```array
label: parent
values: 0 1 2 3
highlight: 0..3
caption: after accounts 0, 1 and 2: no shared emails yet, so four roots
---
label: parent
values: 0 1 3 3
highlight: 0 1 3
caption: union(3, 2): account 2 goes under 3
---
label: parent
values: 3 1 3 3
highlight: 1 3
caption: union(3, 0): account 0 goes under 3. Two roots left: two people
```

## Collect the emails at the end

Once every link is in, the root of an account names its person. Go through the dict, which holds
each distinct email once, and put each email in its root's list:

| Email | First account | Root | Goes to |
|---|---|---|---|
| `maya@home.test` | 0 | 3 | Maya's list |
| `mk@work.test` | 0 | 3 | Maya's list |
| `leo@home.test` | 1 | 1 | Leo's list |
| `maya@club.test` | 2 | 3 | Maya's list |
| `m99@club.test` | 2 | 3 | Maya's list |

This has to be a second step. During the first pass the roots are still changing: when account 0 is
read its root is 0, and only at account 3 does it become 3.

## The solution

```solution
```

`for i, (_, *emails)` unpacks an account into its name (unused here) and the rest. Sort each list
when it's complete, not as it grows.

**Why it's correct.** If two accounts share an email, both were joined to the first account that
lists it, so they have the same root, and chains follow because groups merge whole. In the other
direction, `union` is only called for two accounts with a common email, so nobody is merged without
a reason.

## Complexity

Let n be the number of accounts and E the total number of emails listed.

- **Time: O(E log E).** The first pass does one dict lookup and at most one `union` per email,
  effectively O(1) each. Sorting dominates: at worst one person owns all E emails. (Comparing two
  strings costs up to their length, which we treat as a constant.)
- **Space: O(E)** for the dict and the output, plus O(n) for union-find.

## Another way: walk the graph

All the accounts are known from the start, so a [DFS](#/algo/learn/patterns/graph-traversal) works
too, and it needs no union-find. Map each email to **all** the accounts that list it, then walk from
account to email to account:

```python
from collections import defaultdict


def accountsMerge(self, accounts: list[list[str]]) -> list[list[str]]:
    listed_in = defaultdict(list)  # email -> every account that lists it
    for i, (_, *emails) in enumerate(accounts):
        for email in emails:
            listed_in[email].append(i)

    seen, merged = set(), []
    for start in range(len(accounts)):
        if start in seen:
            continue
        seen.add(start)
        stack, found = [start], set()  # found: this person's emails
        while stack:
            for email in accounts[stack.pop()][1:]:
                if email in found:
                    continue  # its accounts are already on their way
                found.add(email)
                for j in listed_in[email]:
                    if j not in seen:
                        seen.add(j)
                        stack.append(j)
        merged.append([accounts[start][0], *sorted(found)])
    return merged
```

The complexity is the same. Keep the `email in found` check: without it, an email shared by k
accounts has its list of k scanned k times, O(k²).

> **Interview tip.** Offer both. Graph search is less code if you don't have a union-find class at
> hand; union-find is the better answer to "what if accounts keep arriving?", because a new account
> costs a few lookups instead of a new search.

## Pitfalls and variations

- **Merging by name.** Example 2: two people called Sam stay apart. Using the name as a dict key
  merges them, or loses one.
- **Collecting emails before the unions are done.** Emails end up in lists whose root later stops
  being a root, and one person comes out as two.
- **Reading `parent[i]` instead of `find(i)`.** `parent[i]` may be a node in the middle of the tree,
  not the root.
- **Joining only neighbours in the list, or only the first match.** An account can link several
  groups at once, so every one of its emails has to be checked.
- **Union-find over the emails instead of the accounts** also works: union every email of an account
  with the account's first email, and keep a dict from email to name. Give each email a number, or
  store the parents in a dict.
- **Follow-up: match on phone numbers too.** Nothing changes: put both kinds of value in the same
  dict, with keys like `("phone", "555-0100")` so that they can't collide.
- **Follow-up: undo a merge.** Union-find can't split a group. Remove the account and rebuild its
  group from the remaining accounts.

[Redundant Connection](#/algo/problem/a51_redundant_connection) uses the same class to spot a loop,
and [Group Anagrams](#/algo/problem/a29_group_anagrams) is grouping without chains, where a dict is
enough.
