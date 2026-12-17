import numpy as np
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import RBF
from sklearn.linear_model import Ridge

from staticmap import robust


def line_with_outliers(share, seed=0):
    rng = np.random.default_rng(seed)
    x = rng.uniform(0, 10, 200)
    y = 2 * x + 1 + rng.normal(0, 0.1, 200)
    wrong = rng.random(200) < share
    y[wrong] = rng.uniform(20, 40, wrong.sum())
    return np.column_stack([np.ones(200), x]), y


def test_ransac_iteration_formula():
    assert robust.ransac_iterations(0.5, 4) == 72
    assert robust.ransac_iterations(0.7, 3) == 11


def test_outliers_ruin_least_squares_and_not_ransac():
    a, y = line_with_outliers(0.45)
    truth = np.array([1.0, 2.0])
    assert np.abs(robust.least_squares(a, y) - truth).max() > 1
    x, inliers = robust.ransac(a, y, 0.3, np.random.default_rng(0))
    assert np.abs(x - truth).max() < 0.05
    assert 0.5 < inliers.mean() < 0.6


def test_huber_resists_a_few_outliers():
    a, y = line_with_outliers(0.1)
    truth = np.array([1.0, 2.0])
    plain = np.abs(robust.least_squares(a, y) - truth).max()
    assert np.abs(robust.huber_fit(a, y, 0.2) - truth).max() < plain / 10


def test_ridge_matches():
    a, y = line_with_outliers(0.0)
    theirs = Ridge(alpha=5.0, fit_intercept=False).fit(a, y).coef_
    np.testing.assert_allclose(robust.least_squares(a, y, ridge=5.0), theirs)


def test_plane_fit_ignores_a_wall():
    rng = np.random.default_rng(0)
    ground = np.column_stack([rng.uniform(-10, 10, (300, 2)), rng.normal(0, 0.02, 300)])
    wall = np.column_stack([rng.uniform(-10, 10, 700), np.full(700, 4.0), rng.uniform(0, 3, 700)])
    (normal, _), inliers = robust.ransac_plane(np.vstack([ground, wall]), 0.08, rng)
    assert normal[2] > 0.99  # the wall has more points, but it isn't horizontal
    assert inliers[:300].mean() > 0.98


def test_total_least_squares_fits_a_vertical_line():
    points = np.column_stack([np.full(20, 3.0), np.linspace(0, 10, 20)])
    centre, direction = robust.total_least_squares_line(points)
    assert np.isclose(centre[0], 3.0) and np.isclose(abs(direction[1]), 1.0)


def test_hough_finds_the_line_through_the_noise():
    rng = np.random.default_rng(0)
    x = np.linspace(0, 20, 100)
    points = np.vstack([np.column_stack([x, np.full(100, 5.0)]), rng.uniform(0, 20, (150, 2))])
    theta, rho, votes = robust.hough_lines(points)
    assert np.isclose(theta, np.pi / 2, atol=0.02) and np.isclose(rho, 5.0, atol=0.3)
    assert votes >= 100


def test_gaussian_process_matches_and_is_unsure_in_a_gap():
    x = np.concatenate([np.linspace(0, 4, 15), np.linspace(10, 14, 15)])
    y = np.sin(x / 3)
    at = np.array([2.0, 7.0])
    mean, std = robust.gp_predict(x, y, at, length=2.0, noise=0.05)
    theirs = GaussianProcessRegressor(RBF(2.0), alpha=0.05**2, optimizer=None).fit(
        x[:, None], y - y.mean()
    )
    their_mean, their_std = theirs.predict(at[:, None], return_std=True)
    np.testing.assert_allclose(mean, their_mean + y.mean(), atol=1e-6)
    np.testing.assert_allclose(std, their_std, atol=1e-6)
    assert std[1] > 5 * std[0]
