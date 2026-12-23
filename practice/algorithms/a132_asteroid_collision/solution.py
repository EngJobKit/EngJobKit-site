class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        # The survivors so far, left to right. No right-mover in it has a left-mover after it
        # (they would collide), so it always reads: some left-movers, then some right-movers.
        survivors: list[int] = []
        for rock in asteroids:
            alive = True
            # Only a rock moving left can hit anything. It meets the survivors nearest first,
            # which is the top of the stack, for as long as they are moving right.
            while alive and rock < 0 and survivors and survivors[-1] > 0:
                top = survivors[-1]
                if top <= -rock:
                    survivors.pop()  # the top is no bigger than the rock: it explodes
                if top >= -rock:
                    alive = False  # the top is no smaller: the rock explodes (equal: both do)
            # A rock moving right, or one that destroyed every right-mover in its way, survives
            # for now. A later left-mover may still destroy it.
            if alive:
                survivors.append(rock)
        return survivors
