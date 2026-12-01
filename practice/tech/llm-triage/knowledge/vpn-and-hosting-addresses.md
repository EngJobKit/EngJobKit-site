# VPN, proxy and hosting addresses

Every login carries the address it came from and the network (the autonomous system, or ASN)
that owns it. The network's type changes what the address can tell you.

## Address types

- Residential: a home broadband connection. Stable for days or weeks, located near the owner.
- Mobile: a phone carrier. Many customers share each address, and the location is coarse.
- VPN: a consumer VPN service. The location is wherever the VPN exits, chosen by the user.
- Hosting: a cloud or data centre provider. People don't browse from servers; scripts do.

## Hosting providers

Customers almost never sign in from a hosting provider's address. A login from one is either
automation (stuffing, scraping), an attacker's server, or a privacy-minded customer running
their own VPN on a cloud server. Treat it as a strong signal, but not proof: check the device
and what happened after the login.

## Consumer VPNs

Consumer VPNs are common and legitimate. About one customer in twenty uses one at least some of
the time. A VPN login on a known device with no unusual changes is normal. A VPN login on a new
device followed by sensitive changes is the classic takeover pattern, because attackers use the
same VPN services to hide where they are.

## Residential proxies

Residential proxy networks rent out real home connections, so an attacker's traffic looks like
a customer's home broadband. The address type says residential, and the location can be a city
the owner has never been to. A residential address does not clear a login: a new device, a new
country and fast settings changes still make it suspicious.
