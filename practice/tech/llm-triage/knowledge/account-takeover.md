# Account takeover

An account takeover (ATO) is someone other than the owner signing in and acting as them. The
password usually came from a phishing page, malware on the owner's computer, or a breach of
another site where the owner reused it.

## What it looks like

The attacker signs in from a device the account has never used, often from another country and
often through a VPN, a hosting provider or a residential proxy. Within minutes they change what
would let the owner recover the account or notice the attack: the email address first, then
multi-factor authentication, then the payout or refund details that move money to them. Orders
placed during the session tend to be high value and ship to a new address.

The speed is the tell. Owners change one setting now and then; attackers change several in the
first ten minutes, because they expect to be locked out soon.

## Signals to check

- A successful login from a device not seen on the account in the last 7 days.
- A country the account has not signed in from in the last 7 days.
- An email, MFA or payout change within 60 minutes of that login, on the same device.
- Failed logins on the account shortly before the success (guessing, or a stuffing list).
- The address: hosting provider, VPN, or a residential address far from the owner's usual city.
- The owner's own activity at the same time from their usual device and city. Two places at
  once means one of them is not the owner.

No single signal is enough. A new device alone is common (people buy phones). A new device, a
new country and a settings change within minutes, together, are a takeover until proven
otherwise.

## Triage steps

1. Read the alert's trigger event and the account's timeline 24 hours either side.
2. Compare the trigger's device, country and address with the account's history before it.
3. List every sensitive change after the suspicious login and the device that made it.
4. Check the address's activity on other accounts: one address on many accounts points to
   stuffing rather than a targeted phish.
5. Search the runbooks for the pattern, then decide on a disposition (see Verdicts and
   escalation).

## Containment

For a confirmed takeover, in this order: end the attacker's sessions, lock the account, revert
the email, MFA and payout changes the attacker made, and hold payouts for 72 hours. Locking is
disruptive to a real owner, so it needs approval (see the account actions policy). Then contact
the owner through the original email address on file, not the new one.

## Evidence to record

The trigger event id, the attacker's login event id, each changed setting's event id, the
device, address and country of the attacker's session, and the owner's last legitimate login
before it. Record identifiers, not customer details: the case note links to events.
