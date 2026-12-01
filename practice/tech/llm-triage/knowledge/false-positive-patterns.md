# Known false positives

Most alerts are honest customers doing something unusual. Clearing them quickly, with a reason,
matters as much as catching attacks: every wrong lock is a customer locked out of their own
account.

## Travel

A customer signs in at home in the evening and abroad the next morning on the same laptop or
phone. The speed is under 900 km/h, the device is known, the address at the destination is a
hotel or home connection, and what they do there is ordinary (browsing, an order). Clear it as
benign. A new device abroad on its own is still plausible (a phone bought on the trip), but
with settings changes it needs a closer look.

## New devices

People replace phones and laptops. A new device at the customer's usual home address, in their
usual country, is usually the customer. Updating the email or payout details soon after setting
up a new device is also common. What separates this from a takeover is the address: the
customer's own home connection and city, not a VPN, hosting provider or another country.

## VPN users

Customers who browse through a VPN appear in a different country on most logins. On a known
device, with nothing changed, it is normal for them. Check the account's history: a customer
who has used the same VPN provider before is not suspicious for using it again.

## Shared and family accounts

Some accounts are shared within a household. Two known devices in two places can both be
honest. The question is whether each device has history on the account.

## Carrier networks

Mobile carriers put many customers behind each address, so one mobile address can touch
several accounts in a day honestly. Don't treat a mobile address's account count like a
hosting address's.
