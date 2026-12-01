# Handling customer data in investigations

Investigations touch personal data: addresses, locations, devices and account history. Use the
least of it that answers the question.

## Minimum necessary

Work with ids (account, event, device) rather than names, email addresses or street
addresses. Telemetry fields such as address and coarse location are needed for an
investigation; payment details and message contents are not.

## What may be sent to an AI model

Only to an approved model provider under the company's data agreement, which forbids training
on our data. Send ids, event types, timestamps, address types, countries and cities, device
ids and user agents. Never send passwords, payment card numbers, full street addresses, email
addresses, phone numbers or government ids. The investigation tools return only the allowed
fields, so an assistant can't send what it never receives.

## Retention

Raw login telemetry is kept for 90 days, alerts and case notes for two years, and model
traces of AI-assisted investigations for 30 days unless attached to a case.

## Sharing outside the team

Share indicators (addresses, user agents, patterns) with other security teams, never customer
identities. Law enforcement requests go through the legal team.
