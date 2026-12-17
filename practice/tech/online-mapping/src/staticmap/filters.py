"""Recursive Bayesian estimation: the Kalman filter, its extended form for a vehicle, a
particle filter, and log odds for accumulating evidence."""

from __future__ import annotations

import numpy as np

from .geometry import rotation, wrap


class KalmanFilter:
    """The exact Bayes filter for linear motion and measurements with Gaussian noise: the belief
    stays a Gaussian (mean x, covariance P)."""

    def __init__(self, x, p):
        self.x, self.p = np.array(x, dtype=float), np.array(p, dtype=float)

    def predict(self, f, q):
        self.x = f @ self.x
        self.p = f @ self.p @ f.T + q

    def update(self, innovation, h, r) -> float:
        """innovation = measurement minus what the state predicts. Returns the normalized
        innovation squared (NIS), which should average the measurement's dimension if the
        noise settings are honest."""
        s = h @ self.p @ h.T + r
        gain = self.p @ h.T @ np.linalg.inv(s)
        self.x = self.x + gain @ innovation
        keep = np.eye(len(self.x)) - gain @ h
        # The Joseph form: stays symmetric and positive definite despite rounding.
        self.p = keep @ self.p @ keep.T + gain @ r @ gain.T
        return float(innovation @ np.linalg.solve(s, innovation))


class VehicleEKF(KalmanFilter):
    """An extended Kalman filter for the pose (x, y, yaw). The motion and landmark models are
    not linear, so each step linearizes them at the current estimate (their Jacobians)."""

    def drive(self, speed, yaw_rate, dt, speed_std=0.3, yaw_rate_std=0.01):
        yaw = self.x[2] + yaw_rate * dt / 2
        c, s = np.cos(yaw), np.sin(yaw)
        step = speed * dt
        f = np.array([[1, 0, -step * s], [0, 1, step * c], [0, 0, 1]])
        g = np.array([[dt * c, -step * s * dt / 2], [dt * s, step * c * dt / 2], [0, dt]])
        self.x = self.x + [step * c, step * s, yaw_rate * dt]
        self.x[2] = wrap(self.x[2])
        self.p = f @ self.p @ f.T + g @ np.diag([speed_std**2, yaw_rate_std**2]) @ g.T

    def position(self, measured, std) -> float:
        h = np.eye(2, 3)
        return self.update(measured - self.x[:2], h, std**2 * np.eye(2))

    def landmark_model(self, landmark):
        """Where a mapped landmark should appear in the vehicle frame, and the Jacobian."""
        r = rotation(self.x[2])
        offset = landmark - self.x[:2]
        c, s = r[0, 0], r[1, 0]
        turn = np.array([[-s, c], [-c, -s]]) @ offset
        return r.T @ offset, np.column_stack([-r.T, turn])

    def landmark(self, measured, landmark, std) -> float:
        expected, h = self.landmark_model(landmark)
        return self.update(measured - expected, h, std**2 * np.eye(2))


class ParticleFilter:
    """A belief held as samples, here positions along a road. It can hold several hypotheses at
    once ("near any one of these identical poles"), which a Gaussian cannot."""

    def __init__(self, particles: np.ndarray, rng):
        self.particles, self.rng = particles, rng
        self.weights = np.full(len(particles), 1 / len(particles))

    def predict(self, motion: float, std: float):
        self.particles = self.particles + motion + self.rng.normal(0, std, len(self.particles))

    def update(self, likelihood: np.ndarray):
        self.weights = self.weights * likelihood + 1e-300
        self.weights /= self.weights.sum()
        # Resample only when few particles carry the weight (the effective sample size).
        if 1 / (self.weights**2).sum() < len(self.particles) / 2:
            self._resample()

    def _resample(self):
        """Systematic resampling: one random offset, then evenly spaced picks."""
        n = len(self.particles)
        picks = (self.rng.random() + np.arange(n)) / n
        index = np.minimum(np.searchsorted(np.cumsum(self.weights), picks), n - 1)
        self.particles = self.particles[index]
        self.weights = np.full(n, 1 / n)

    def estimate(self) -> tuple[float, float]:
        mean = float(self.weights @ self.particles)
        return mean, float(np.sqrt(self.weights @ (self.particles - mean) ** 2))


def log_odds(p: float) -> float:
    return float(np.log(p / (1 - p)))


def probability(odds):
    return 1 / (1 + np.exp(-np.asarray(odds)))


def add_evidence(belief: float, hit: bool, p_hit=0.85, p_false=0.1, limit=8.0) -> float:
    """One Bayesian update of a yes/no fact in log odds, where it is just addition. p_hit is
    the chance of observing it when true, p_false when not. The clamp keeps the belief able to
    change its mind: the same rule occupancy grids use."""
    ratio = p_hit / p_false if hit else (1 - p_hit) / (1 - p_false)
    return float(np.clip(belief + np.log(ratio), -limit, limit))
