import numpy as np

from staticmap import baseline, metrics, scenes


def draw(seed=0, n=20, **kwargs):
    rng = np.random.default_rng(seed)
    return [scenes.make_scene(rng, **kwargs) for _ in range(n)]


def test_a_scene_is_reproducible_and_shaped_as_documented():
    a, b = draw(seed=3, n=1)[0], draw(seed=3, n=1)[0]
    assert np.array_equal(a.bev, b.bev) and np.array_equal(a.lines, b.lines)
    assert a.bev.shape == (3, scenes.ROWS, scenes.COLS)
    assert a.prior.shape == (1, scenes.ROWS, scenes.COLS)
    assert a.lines.shape[1:] == (scenes.POINTS, 2) and len(a.dashed) == len(a.lines)


def test_lane_lines_are_ordered_and_a_lane_wide():
    for scene in draw(n=30):
        y = scene.lines[:, :, 1]
        assert (np.diff(y, axis=0) > 0).all(), "lines are listed from right to left"
        width = np.diff(y[:, 0])
        assert ((width > 3.1) & (width < 4.0)).all()


def test_wear_removes_paint_and_trucks_leave_shadows():
    def mean(count, **kwargs):
        return np.mean([count(s.bev) for s in draw(seed=1, **kwargs)])

    bright = lambda bev: (bev[2] > 0.5).sum()  # noqa: E731
    empty = lambda bev: (bev[0] == 0).sum()  # noqa: E731
    assert mean(bright, wear=0.8, vehicles=0) < 0.6 * mean(bright, wear=0.0, vehicles=0)
    # A truck's body is bright too, so count what it hides: cells nothing came back from.
    assert mean(empty, wear=0.0, vehicles=2) > 4 * mean(empty, wear=0.0, vehicles=0)


def test_prior_maps_have_the_three_kinds_of_wrongness():
    rng = np.random.default_rng(4)
    scene = scenes.make_scene(rng, wear=0, vehicles=0, prior="accurate")
    assert len(scene.prior_lines) == len(scene.lines)
    # Pose error moves every line the same way (about 25 cm and 0.7 degrees), nothing more.
    spread = (scene.prior_lines[:, :, 1] - scene.lines[:, :, 1]).std(0).max()
    assert spread < 0.15
    assert scenes.with_prior(scene, "none", rng).prior.sum() == 0
    stale = scenes.with_prior(scene, "stale", rng)
    # Every line shares the pose error, so what is left after removing the common part is the
    # change: one line far from the rest.
    error = stale.prior_lines[:, :, 1] - scene.lines[:, :, 1]
    left_over = np.abs(error - np.median(error, axis=0)).max(1)
    assert np.sort(left_over)[-1] > 0.5 and np.sort(left_over)[-2] < 0.25


def test_the_classical_baseline_finds_the_lines_of_a_clean_scene():
    items = draw(seed=2, n=25, wear=0.0, vehicles=0, prior="none", keep_points=True)
    found = [baseline.find_lines(s, np.random.default_rng(i))[:2] for i, s in enumerate(items)]
    scored = [(lines, scores, s.lines) for (lines, scores), s in zip(found, items, strict=True)]
    assert metrics.pooled_line_ap(scored, 1.0) > 0.6


def test_the_paint_threshold_follows_the_brightness_of_the_scene():
    scene = draw(n=1, keep_points=True, wear=0.0, vehicles=0)[0]
    dim = scene.points.copy()
    dim[:, 2] *= 0.5
    assert abs(len(baseline.paint_points(dim)) - len(baseline.paint_points(scene.points))) < 20
