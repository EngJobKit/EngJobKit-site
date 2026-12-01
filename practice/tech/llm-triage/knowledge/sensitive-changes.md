# Sensitive account changes

Some changes let whoever makes them keep control of an account or take money out of it. They
are what an attacker does first, so they get extra scrutiny.

## Which changes are sensitive

- Email address change: the recovery channel moves to the person who made the change.
- Multi-factor authentication disabled: the second factor no longer protects the account.
- Payout or refund details changed: money now goes to a new destination.
- Password reset: whoever completed it now knows the password.

Profile changes such as a display name or a delivery preference are not sensitive.

## Changes after a new-device login

A sensitive change within 60 minutes of a login from a new device is the core takeover
pattern. Several sensitive changes within minutes of each other, on that same new device, are
very rarely honest. One change, at home, on a device the customer set up the same day, often
is (see Known false positives).

## Cooling-off holds

After an email, MFA or payout change from a device less than a day old, payouts are held for
72 hours. The hold gives the owner time to notice the notification sent to their old email
address, and gives analysts time to review.

## Verifying with the owner

When the evidence is mixed, ask the owner through the old email address whether they made the
change. Don't ask through the new address, a phone number added in the same session, or any
contact detail the suspicious session could have changed.
