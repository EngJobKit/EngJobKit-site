import itertools

import numpy as np
from scipy.optimize import linear_sum_assignment

from staticmap import association, filters, posegraph


def numeric_jacobian(f, x, step=1e-6):
    columns = [(f(x + d) - f(x - d)) / (2 * step) for d in np.eye(len(x)) * step]
    return np.column_stack(columns)


def test_kalman_noise_settings_show_up_in_the_nis():
    rng = np.random.default_rng(0)
    kf = filters.KalmanFilter([0.0], [[10.0]])
    nis = []
    for _ in range(2000):
        kf.predict(np.eye(1), np.eye(1) * 1e-6)
        nis.append(kf.update(np.array([5 + rng.normal(0, 2)]) - kf.x, np.eye(1), np.eye(1) * 4))
    assert abs(kf.x[0] - 5) < 0.2
    assert 0.85 < np.mean(nis) < 1.15  # the measurement has one dimension


def test_landmark_jacobian_is_right():
    ekf = filters.VehicleEKF([3.0, -2.0, 0.6], np.eye(3))
    mark = np.array([20.0, 5.0])
    _, h = ekf.landmark_model(mark)

    def expected(x):
        return filters.VehicleEKF(x, np.eye(3)).landmark_model(mark)[0]

    np.testing.assert_allclose(h, numeric_jacobian(expected, ekf.x.copy()), atol=1e-6)


def test_pose_graph_jacobians_are_right():
    a, b = np.array([1.0, 2.0, 0.4]), np.array([3.0, 1.0, -0.3])
    _, ja, jb = posegraph.relative(a, b)
    np.testing.assert_allclose(
        ja, numeric_jacobian(lambda x: posegraph.relative(x, b)[0], a), atol=1e-6
    )
    np.testing.assert_allclose(
        jb, numeric_jacobian(lambda x: posegraph.relative(a, x)[0], b), atol=1e-6
    )


def test_particle_filter_holds_several_guesses_until_one_fits():
    """Identical poles every 24 m, one missing: only the gap says which pole is which."""
    poles = np.array([20, 44, 68, 116, 140, 164, 188.0])
    rng = np.random.default_rng(0)

    def ahead(x):
        distance = poles[None] - np.atleast_1d(x)[:, None]
        return np.where(distance > 0, distance, np.inf).min(1)

    pf = filters.ParticleFilter(rng.uniform(0, 120, 3000), rng)
    truth, spread = 24.0, []
    for _ in range(25):
        truth += 4
        pf.predict(4.0, 0.3)
        measured = ahead(truth)[0] + rng.normal(0, 0.5)
        expected = np.nan_to_num(ahead(pf.particles), posinf=200)
        pf.update(np.exp(-0.5 * ((measured - expected) / 1.0) ** 2))
        spread.append(pf.estimate()[1])
    mean, std = pf.estimate()
    assert spread[0] > 20 and std < 2
    assert abs(mean - truth) < 2


def test_evidence_accumulates_and_can_change_its_mind():
    belief = filters.log_odds(0.02)
    for _ in range(3):
        belief = filters.add_evidence(belief, hit=True)
    assert filters.probability(belief) > 0.9
    for _ in range(100):
        belief = filters.add_evidence(belief, hit=True)
    assert belief == 8.0  # clamped, so a few observations can still turn it
    for _ in range(6):
        belief = filters.add_evidence(belief, hit=False)
    assert filters.probability(belief) < 0.5


def test_hungarian_matches_scipy():
    rng = np.random.default_rng(0)
    for _ in range(200):
        cost = rng.integers(0, 30, rng.integers(1, 8, 2)).astype(float)
        pairs = association.hungarian(cost)
        rows, columns = linear_sum_assignment(cost)
        assert len(pairs) == min(cost.shape) == len({c for _, c in pairs})
        assert sum(cost[r, c] for r, c in pairs) == cost[rows, columns].sum()


def test_greedy_matching_would_get_this_wrong():
    cost = np.array([[1.0, 2.0], [1.5, 9.0]])  # greedy takes the 1.0 and is left with the 9.0
    assert association.hungarian(cost) == [(0, 1), (1, 0)]
    assert association.match(cost, gate=1.2) == [(0, 0)]


def test_viterbi_matches_brute_force():
    rng = np.random.default_rng(0)
    emission = np.log(rng.dirichlet(np.ones(3), 6))
    transition = np.log(rng.dirichlet(np.ones(3), 3))

    def score(path):
        moves = sum(transition[a, b] for a, b in itertools.pairwise(path))
        return emission[np.arange(6), path].sum() + moves

    best = max(itertools.product(range(3), repeat=6), key=score)
    assert association.viterbi(emission, transition).tolist() == list(best)
