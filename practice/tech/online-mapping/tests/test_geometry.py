import numpy as np

from staticmap import geometry, world


def test_kabsch_recovers_a_transform():
    rng = np.random.default_rng(0)
    source = rng.uniform(-5, 5, (30, 3))
    angle = 0.7
    r = np.array([[np.cos(angle), -np.sin(angle), 0], [np.sin(angle), np.cos(angle), 0], [0, 0, 1]])
    found_r, found_t = geometry.kabsch(source, source @ r.T + [1, 2, 3])
    np.testing.assert_allclose(found_r, r, atol=1e-9)
    np.testing.assert_allclose(found_t, [1, 2, 3], atol=1e-9)


def test_kabsch_never_returns_a_mirror_image():
    source = np.array([[0, 0], [1, 0], [0, 2.0]])
    r, _ = geometry.kabsch(source, source * [-1, 1])
    assert np.isclose(np.linalg.det(r), 1.0)


def test_icp_aligns_with_outliers_present():
    rng = np.random.default_rng(0)
    target = rng.uniform(-20, 20, (60, 2))
    r, t = geometry.rotation(0.04), np.array([0.3, -0.2])
    source = (target - t) @ r  # applying (r, t) to it gives the target back
    source = np.vstack([source, rng.uniform(40, 50, (5, 2))])
    found_r, found_t = geometry.icp(source, target)
    np.testing.assert_allclose(found_r, r, atol=1e-6)
    np.testing.assert_allclose(found_t, t, atol=1e-6)


def test_lines_cannot_say_where_you_are_along_them():
    x = np.arange(0.0, 50.0, 0.5)
    target = np.vstack([np.column_stack([x, np.zeros_like(x)]), np.column_stack([x, x * 0 + 4])])
    normals = np.tile([0.0, 1.0], (len(target), 1))
    moved = target + [0.2, 0.3]  # 0.2 m along the lines, 0.3 m across
    shift, yaw = geometry.icp_point_to_line(moved, target, normals)
    np.testing.assert_allclose(shift, [0.0, -0.3], atol=1e-6)
    assert abs(yaw) < 1e-6


def test_homography_turns_pixels_into_road_metres():
    true = np.array([[0.02, 0.001, -6], [0.0005, 0.05, -20], [0.00001, 0.002, 1]])
    pixels = np.array([[100, 500], [1180, 500], [500, 300], [780, 300], [640, 650], [300, 420.0]])
    road = geometry.apply_homography(true, pixels)
    found = geometry.homography(pixels, road)
    np.testing.assert_allclose(geometry.apply_homography(found, pixels), road, atol=1e-6)


def test_road_and_world_coordinates_round_trip():
    s, d = np.linspace(0, 320, 50), np.linspace(-9, 9, 50)
    back_s, back_d = world.to_road(*world.to_world(s, d))
    np.testing.assert_allclose(back_s, s, atol=1e-6)
    np.testing.assert_allclose(back_d, d, atol=1e-6)
