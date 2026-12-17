import numpy as np

from staticmap import roadahead


def test_a_polynomial_continues_a_polynomial_exactly():
    x = roadahead.X_SEEN / 20
    seen = np.array([[0.4 + 0.3 * x - 0.2 * x**2]])
    ahead = 0.4 + 0.3 * roadahead.X_AHEAD / 20 - 0.2 * (roadahead.X_AHEAD / 20) ** 2
    assert np.allclose(roadahead.polynomial(seen, ridge=0.0)[0, 0], ahead, atol=1e-6)


def test_a_gaussian_process_is_less_sure_the_further_it_is_from_the_data():
    seen = roadahead.dataset(3, seed=0)[:, :, roadahead.SEEN]
    _, std = roadahead.gaussian_process(seen, length=20.0, signal=1.0)
    assert (np.diff(std, axis=2) > 0).all()


def test_an_interval_from_draws_holds_the_stated_share_of_the_next_draw():
    rng = np.random.default_rng(0)
    truth = rng.normal(size=(3000, 1, 4, 6))
    draws = rng.normal(size=(3000, 32, 4, 6))
    assert abs(roadahead.score_samples(draws, truth)["coverage"] - 0.9) < 0.01


def test_overconfident_forecasts_score_worse_even_when_the_mean_is_right():
    rng = np.random.default_rng(1)
    truth = rng.normal(size=(500, 4, 6))
    sure = roadahead.score_gaussian(np.zeros_like(truth), np.full_like(truth, 0.3), truth)
    honest = roadahead.score_gaussian(np.zeros_like(truth), np.ones_like(truth), truth)
    assert sure["rmse"] == honest["rmse"]
    assert honest["crps"] < sure["crps"] and honest["coverage"] > 0.85 > sure["coverage"]
