class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        # Only the cars ahead can slow a car down, so go from the car nearest the destination
        # backwards: by the time we reach a car, we know everything that can hold it up.
        cars = sorted(zip(position, speed, strict=True), reverse=True)
        fleets = 0
        # When the fleet just ahead arrives. It is also the latest arrival so far: each new
        # fleet is slower than every fleet in front of it.
        ahead = 0.0
        for pos, spd in cars:
            solo = (target - pos) / spd  # hours this car would need on an empty road
            if solo > ahead:
                # It can't reach the fleet ahead before the destination, so it leads a new fleet.
                # Every car behind it now has to beat this time to stay out of it.
                fleets += 1
                ahead = solo
            # Otherwise it catches up, at the destination at the latest, and arrives with that
            # fleet: the fleet's arrival time doesn't change.
            #
            # Floats are safe here: equal fractions such as 10/3 and 20/6 give the same double,
            # and with values up to 10^6 different ones differ by far more than rounding error.
        return fleets
