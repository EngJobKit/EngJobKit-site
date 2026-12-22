People have signed up to a service more than once, and you've been asked to join their accounts.
`accounts[i]` is a list of strings: the account holder's name, followed by one or more email
addresses.

Two accounts belong to the same person if they have **at least one email in common**. This carries
on through other accounts: if A shares an email with B, and B shares one with C, then all three are
the same person, even if A and C have no email in common.

A name proves nothing by itself, because different people can have the same name. But accounts that
belong to one person always have the same name.

Return one merged account per person: the name, followed by all of that person's emails, each once
and **in sorted order** (plain string order, as `sorted` gives). The merged accounts themselves can
be in any order.

**Example 1**

```
Input:  accounts = [["Maya", "maya@home.test", "mk@work.test"],
                    ["Leo", "leo@home.test"],
                    ["Maya", "maya@club.test", "m99@club.test"],
                    ["Maya", "m99@club.test", "mk@work.test"]]
Output: [["Maya", "m99@club.test", "maya@club.test", "maya@home.test", "mk@work.test"],
         ["Leo", "leo@home.test"]]
```

Accounts 0 and 2 have no email in common, but account 3 shares one with each of them, so all three
belong to the same Maya.

```mermaid
flowchart LR
  a0["account 0<br/>Maya"]:::accent --- e1(["maya#64;home.test"])
  a0 --- e2(["mk#64;work.test"])
  a3["account 3<br/>Maya"]:::accent --- e2
  a3 --- e3(["m99#64;club.test"])
  a2["account 2<br/>Maya"]:::accent --- e3
  a2 --- e4(["maya#64;club.test"])
  a1["account 1<br/>Leo"]:::good --- e5(["leo#64;home.test"])
```

**Example 2**

```
Input:  accounts = [["Sam", "sam@home.test"], ["Sam", "sam@work.test"]]
Output: [["Sam", "sam@home.test"], ["Sam", "sam@work.test"]]
```

The names are equal but no email is shared, so as far as we can tell these are two people.

**Example 3**

```
Input:  accounts = [["Ada", "zed@a.test", "ada@a.test", "zed@a.test"]]
Output: [["Ada", "ada@a.test", "zed@a.test"]]
```

There is nothing to merge, but the emails still come out sorted and without the repeat.

**Constraints**

- `1 <= len(accounts) <= 10^4`
- `2 <= len(accounts[i]) <= 10`: a name and at least one email
- Names consist of English letters.
- Emails consist of lowercase letters, digits, `.` and one `@`. An account may list an email twice.
