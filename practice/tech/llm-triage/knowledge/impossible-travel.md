# Impossible travel

Impossible travel is two logins on one account whose distance apart, divided by the time
between them, is faster than a person can travel.

## The speed test

Divide the great-circle distance between the two logins' locations by the hours between them.
Commercial flights cruise at about 900 km/h, so a speed over 900 km/h needs another
explanation, and over 1,500 km/h is not travel at all. Below 900 km/h the trip is possible,
though check the timing makes sense: an overnight gap for an intercontinental flight is normal,
two hours is not.

Location comes from the address, and address geolocation is approximate. A mobile phone or a
VPN can put a person hundreds or thousands of kilometres from where they are. Short distances
(under 500 km) are noise and should not be judged by speed.

## Common innocent explanations

- A VPN or corporate network that exits in another country. The address belongs to a VPN or
  hosting provider and the device is one the account uses.
- A mobile carrier routing traffic through a hub city.
- Two people sharing an account in different places, each on their own known device.
- Real travel: the device is known, the gap between logins fits a flight, and the person signs
  in on arrival.

## When travel is not the explanation

The far login is on a new device, the speed is far above an airliner's, and the owner's usual
device was active in their home city around the same time. Add a settings change after the far
login and it is a takeover (see Account takeover).

## Triage steps

1. Compute the speed between the alert's login and the previous successful login.
2. Compare the two devices: the same known device on both sides points to travel or a VPN.
3. Check the far address's type (residential, mobile, VPN, hosting).
4. Look for sensitive changes after the far login.
