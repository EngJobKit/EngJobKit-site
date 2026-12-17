import numpy as np
from sklearn import metrics as sk

from staticmap import metrics


def scored(seed=0, n=400):
    rng = np.random.default_rng(seed)
    positive = rng.random(n) < 0.1
    # Rounding makes ties, which are where hand-written curves go wrong.
    return np.round(rng.normal(positive * 1.5, 1.0), 1), positive


def test_ap_and_roc_auc_match():
    score, positive = scored()
    assert np.isclose(
        metrics.average_precision(score, positive), sk.average_precision_score(positive, score)
    )
    assert np.isclose(metrics.roc_auc(score, positive), sk.roc_auc_score(positive, score))


def test_roc_auc_looks_fine_where_precision_does_not():
    score, positive = scored(n=20_000)
    assert metrics.roc_auc(score, positive) > 0.83
    assert metrics.average_precision(score, positive) < 0.55


def test_f1_and_log_loss_match():
    rng = np.random.default_rng(1)
    y = rng.integers(0, 4, 200)
    proba = rng.dirichlet(np.ones(4), 200)
    predicted = proba.argmax(1)
    assert np.isclose(metrics.macro_f1(y, predicted, 4), sk.f1_score(y, predicted, average="macro"))
    assert np.isclose(metrics.log_loss(proba, y), sk.log_loss(y, proba))


def test_temperature_scaling_undoes_overconfidence():
    rng = np.random.default_rng(2)
    honest = rng.dirichlet(np.ones(3), 5000)
    y = np.array([rng.choice(3, p=p) for p in honest])
    bold = metrics.temperature_scale(honest, 0.4)  # sharpened
    assert metrics.expected_calibration_error(bold, y) > 0.1
    t = metrics.fit_temperature(bold, y)
    assert 2.2 < t < 2.8  # 1 / 0.4
    fixed = metrics.temperature_scale(bold, t)
    assert metrics.expected_calibration_error(fixed, y) < 0.03
    assert (fixed.argmax(1) == bold.argmax(1)).all()


def test_group_split_keeps_groups_whole():
    group = np.repeat(np.arange(20), 5)
    train, test = metrics.group_split(group, 0.3, np.random.default_rng(0))
    assert not set(group[train]) & set(group[test])
    assert (train ^ test).all()


def test_chamfer_ignores_order_and_frechet_does_not():
    line = np.column_stack([np.linspace(0, 10, 50), np.zeros(50)])
    assert metrics.chamfer(line, line[::-1]) == 0
    assert metrics.frechet(line, line[::-1]) > 9
    bump = line.copy()
    bump[25, 1] = 2.0
    assert metrics.chamfer(line, bump) < 0.1 < 1.9 < metrics.frechet(line, bump)


def test_line_ap_punishes_a_duplicate():
    a = np.column_stack([np.arange(10.0), np.zeros(10)])
    truth = [a, a + [0, 3.6]]
    assert metrics.line_ap([a, a + [0, 3.6]], [0.9, 0.8], truth, 0.5) == 1.0
    assert metrics.line_ap([a, a, a + [0, 3.6]], [0.9, 0.8, 0.7], truth, 0.5) < 0.9


def test_pooled_line_ap_is_line_ap_for_one_scene_and_ranks_across_scenes():
    a = np.column_stack([np.arange(10.0), np.zeros(10)])
    b = a + [0, 3.6]
    one = ([a, b], [0.9, 0.8], [a, b])
    assert metrics.pooled_line_ap([one], 0.5) == metrics.line_ap(*one, 0.5)
    # A confident wrong line in another scene ranks above this scene's true lines and costs them.
    wrong = ([a + [0, 8]], [0.99], [a])
    assert metrics.pooled_line_ap([one, wrong], 0.5) < metrics.pooled_line_ap([one], 0.5)


def test_gaussian_crps_is_the_error_for_a_point_forecast_and_matches_samples():
    assert np.isclose(metrics.gaussian_crps(np.array(1.0), np.array(0.0), np.array(3.0)), 2.0)
    rng = np.random.default_rng(0)
    draws = rng.normal(0.5, 2.0, (1, 4000))
    estimate = metrics.sample_crps(draws, np.array([1.0]))
    assert abs(estimate[0] - metrics.gaussian_crps(0.5, 2.0, 1.0)) < 0.03


def test_crps_prefers_the_honest_spread():
    rng = np.random.default_rng(1)
    truth = rng.normal(0, 1.0, 5000)
    narrow = metrics.gaussian_crps(0.0, 0.3, truth).mean()
    honest = metrics.gaussian_crps(0.0, 1.0, truth).mean()
    wide = metrics.gaussian_crps(0.0, 3.0, truth).mean()
    assert honest < narrow and honest < wide
