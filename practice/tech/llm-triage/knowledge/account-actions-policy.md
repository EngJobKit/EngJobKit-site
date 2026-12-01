# Account actions policy

The actions an investigation can lead to, who may approve them, and how to undo them.
Automated tools, including AI assistants, may recommend actions; only a person approves them.

## Actions and their impact

| Action | Effect on the customer | Reversible |
|---|---|---|
| Force password reset | Must set a new password at next login | Yes, nothing to undo |
| Revert recent changes | Email, MFA or payout details restored | Yes |
| Hold payouts | Payouts wait up to 72 hours | Yes, release the hold |
| Lock account | Cannot sign in until support unlocks | Yes, but the customer is blocked meanwhile |
| Block address | Every customer on that address is blocked | Yes, expires after 24 hours |

## Who may approve

Any analyst may approve a password reset, a payout hold or reverting changes. Locking an
account needs an analyst's approval with a recorded reason. Blocking an address needs a senior
analyst, because it can affect many customers at once. An AI assistant's recommendation is
never an approval.

## Choosing the least disruptive action

Pick the least disruptive action that stops the harm. For a takeover in progress (an attacker
session with settings changes), lock the account and revert the changes. For a password known
to an attacker but no attacker activity yet, force a reset. For an unclear case, hold payouts
and ask the customer; don't lock on a guess.

## Customer contact

Contact the customer at the email address on file before the suspicious change, never a new
address the attacker may control. Say what happened and what was done; don't include the
attacker's address or location.

## Reversing an action

Every action is recorded with the alert, the approver and the reason. If a customer shows the
activity was theirs, support reverses the action, and the alert is marked as a false positive
so the feedback reaches the detection model's training data.
