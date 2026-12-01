# Credential stuffing

Credential stuffing is trying usernames and passwords leaked from other sites against ours, in
bulk, with a script. Most attempts fail. The few that succeed belong to people who reused a
password, and those accounts are taken over later, often from a different address.

## What it looks like

One address, or a small group of addresses in the same hosting provider, tries many different
accounts in a short time: dozens to thousands of failed logins, a few seconds apart, each on a
different account. The user agent is often an HTTP library or a headless browser, or a browser
string copied exactly, because the attacker controls it. Devices are new on every attempt.

## Signals and thresholds

- One address with failed logins on 10 or more distinct accounts in 24 hours.
- 20 or more failed logins from one address in an hour.
- Failures spread evenly in time (a script), not in bursts around typing.
- An address from a hosting provider, where customers rarely sign in from.
- A success from the same address in the middle of the failures: that account's password was
  in the list and must be treated as compromised.

The thresholds are starting points. A shared address (an office, a university, a mobile
carrier) can reach 10 accounts honestly; check whether those logins succeed on known devices.

## Triage steps

1. Pull the address's activity: accounts touched, failures, successes, first and last seen.
2. For every account where the address succeeded, open the account timeline: anything after
   the success is the attacker's.
3. Check whether the succeeded accounts were taken over later from other addresses.
4. Record the address, its provider, the count of accounts tried and the accounts compromised.

## Response

Block the address at the edge for 24 hours, then let the block expire; addresses change hands.
Force a password reset on every account where the address succeeded, even with no later
activity: the password is known. Accounts that were only tried need nothing, but a
notification recommending a unique password is good practice.
