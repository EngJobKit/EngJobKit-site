## Understand the problem

Each list is a number written backwards, one digit per node. `[7, 3, 2]` is 237 and `[5, 8]` is
85, and their sum 322 comes back as `[2, 2, 3]`.

The backwards order is a gift, not a complication. When you add on paper you start with the ones
column and move left, and the ones digits are exactly the heads of the two lists. So the lists
are already in the order we want to process them.

Cases to check:

| `l1` | `l2` | Sum | Result | What it tests |
|---|---|---|---|---|
| `[1, 2, 3]` | `[4, 5, 6]` | 321 + 654 = 975 | `[5, 7, 9]` | no carries |
| `[1]` | `[9, 9, 9, 9]` | 1 + 9999 = 10000 | `[0, 0, 0, 0, 1]` | different lengths, a carry that runs to the end |
| `[9, 9, 9]` | `[1]` | 999 + 1 = 1000 | `[0, 0, 0, 1]` | a carry left over after both lists end |
| `[0]` | `[0]` | 0 | `[0]` | the number zero |

The numbers can have 10,000 digits each, far beyond any built-in integer type in most languages.

## Brute force: convert, add, convert back

Turn each list into an integer, add, and turn the sum back into digits:

```python
def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
    def to_int(node):
        n, place = 0, 1
        while node:
            n += node.val * place
            node, place = node.next, place * 10
        return n

    total = to_int(l1) + to_int(l2)
    dummy = tail = ListNode()
    while True:
        total, digit = divmod(total, 10)
        tail.next = ListNode(digit)
        tail = tail.next
        if total == 0:
            return dummy.next
```

In Java or C++ this is simply **wrong** for long inputs: a 64-bit integer holds at most 19 digits,
and the tests include 20-, 30- and 10,000-digit numbers. Python's integers have no size limit, so
there it gives the right answer. It still isn't what the interviewer is asking for: every step
of the conversion works on an ever-longer integer, so turning n digits into a number this way
is O(n²) digit operations. At 10,000 digits that's still only a few milliseconds of C code, so
the tests can't tell the two apart by time; the interviewer can, and expects the digit-by-digit
addition below.

## The key insight: add the way you do on paper

Column addition needs only one fact from the column to its right: the **carry**. That's a single
number carried forward through one pass, the
[running state](#/algo/learn/patterns/running-state-in-one-pass) pattern. Each column's total is
`digit1 + digit2 + carry`, at most `9 + 9 + 1 = 19`. Its last digit (`total % 10`) is written,
and the rest (`total // 10`, 0 or 1) carries into the next column.

Here are the columns of Example 1, in list order (ones first). The missing hundreds digit of 85
counts as 0 (dimmed):

```grid
collabels: 1s 10s 100s
rowlabels: l1 l2 carry sum
7 3 2
5 8 0
0 1 1
2 2 3
dim: 1,2
caption: each sum digit is (l1 + l2 + carry) % 10; the carry moves one column right
```

Walk both lists together, one column per step, and append each new digit to the result. A
**dummy** node in front of the result makes appending the first digit like any other
([dummy heads](#/algo/learn/patterns/dummy-heads-and-merging)):

```linkedlist
label: l1
values: 7 3 2
pointers: l1=0
---
label: l2
values: 5 8
pointers: l2=0
---
label: sum
values: D 2
dim: 0
caption: ones: 7 + 5 + 0 = 12. Write 2, carry 1
---
label: l1
values: 7 3 2
pointers: l1=1
---
label: l2
values: 5 8
pointers: l2=1
---
label: sum
values: D 2 2
dim: 0
caption: tens: 3 + 8 + 1 = 12. Write 2, carry 1
---
label: l1
values: 7 3 2
pointers: l1=2
---
label: l2
values: 5 8
pointers: l2=2
---
label: sum
values: D 2 2 3
dim: 0
caption: hundreds: l2 has run out, so 2 + 0 + 1 = 3. Write 3, carry 0
```

Both lists are used up and the carry is 0, so the loop stops and returns `dummy.next`. In
Example 3 the loop runs once more after both lists end, because the carry is still 1: that last
step writes the leading 1 of 1000.

## The solution

```solution
```

**Why it works.** After k steps, the result holds the lowest k digits of the sum and `carry` is
what column k receives from the columns below it: the same invariant as on paper. A list that
has run out contributes 0, which is what a missing leading digit means. The loop ends only when
both lists are used up *and* nothing is carried, so no digit is lost. The sum has no leading
zeros: its top digit is either the final carry (a 1) or comes from a column where one of the
numbers has its own non-zero top digit.

What to watch for:

- **`while l1 or l2 or carry`.** Stopping when either list ends loses the rest of the longer
  number; stopping when both end loses the final carry.
- **Advance each pointer only if it isn't `None`.** After the shorter list ends, `l1.next` on
  `None` crashes.
- **New nodes for the result.** Writing the digits into `l1`'s nodes would save memory, but it
  destroys the caller's input, and `l1` may be too short. Ask before doing that.

## Complexity

- **Time: O(max(n, m))** for numbers of n and m digits: one step per column, plus one for a
  final carry.
- **Space: O(1)** besides the result, which has max(n, m) or max(n, m) + 1 nodes.

## Pitfalls and variations

- **Reversing the lists first.** It isn't needed here, and it would make you add from the most
  significant digit, where you don't yet know the carries.
- **Adding more than two numbers.** With two digits and a carry the total is at most 19, so the
  carry is 0 or 1. Add k numbers at once and the carry can be larger: `divmod(total, 10)` still
  handles it, while a shortcut like `carry = 1 if total > 9 else 0` doesn't.
- **Most significant digit first (Add Two Numbers II).** The heads are now the *highest* digits.
  Either reverse both lists with [Reverse Linked List](#/algo/problem/a148_reverse_linked_list),
  add as here, and reverse the result; or push each list's digits onto a stack, pop to add from
  the ones column, and prepend each new digit to the result.
- **Add Binary, Add Strings, Plus One:** the same loop over strings or arrays, walking from the
  last index, in base 2 or 10.
- **Multiplying two long numbers:** grade-school multiplication, where digit i times digit j
  lands in column i + j: O(n·m) time.
- **Subtracting:** a borrow instead of a carry, and the result may need its leading zeros
  stripped.
