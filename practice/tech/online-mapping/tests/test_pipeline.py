"""The whole drive: each stage must do its job, judged against the simulator's truth."""

from staticmap import experiments, world


def test_segmentation(report):
    assert report["ground"]["precision"] > 0.99 and report["ground"]["recall"] > 0.99
    paint = report["paint"]
    assert paint["gmm"]["f1"] > paint["fixed"]["f1"] + 0.05  # adapting to each scan matters


def test_each_source_of_information_improves_localization(report):
    rmse = {name: s["rmse"] for name, s in report["localization"].items()}
    ladder = [
        "odometry only",
        "GPS only",
        "EKF: odometry + GPS",
        "EKF: + mapped landmarks",
        "pose graph (offline)",
    ]
    assert [rmse[n] for n in ladder] == sorted((rmse[n] for n in ladder), reverse=True)
    assert rmse["EKF: + mapped landmarks"] < 0.2


def test_better_poses_make_a_better_map(report):
    maps = report["maps"]
    assert maps["odometry + GPS"]["median_cm"] > 5 * maps["+ landmarks"]["median_cm"]
    assert maps["pose graph"]["ap@0.2"] == 1.0
    assert report["alignment"]["odometry + GPS"][0] > 3 * report["alignment"]["+ landmarks"][0]


def test_markings(report):
    found = report["markings"]
    assert [dashed for _, dashed in found["lines"]] == [False, True, True, False]
    assert abs(found["stop_line"] - world.STOP_LINE_S) < 0.5
    assert abs(found["crosswalk"][0] - world.CROSSWALK_S[0]) < 0.5


def test_the_work_zone_is_the_only_line_change(report):
    ((index, s0, s1, offset),) = report["changes"]
    assert index == world.MOVED_LINE
    assert abs(s0 - world.WORK_ZONE[0]) <= 10 and abs(s1 - world.WORK_ZONE[1]) <= 10
    assert abs(offset - world.WORK_SHIFT) < 0.1


def test_static_objects_against_the_prior(report):
    marks = report["landmarks"]
    assert any(abs(s - 245) <= 1 and kind == "sign" for s, _, kind in marks["new"])
    assert (202, 8) in marks["missing"]
    assert marks["matched"] >= marks["expected"] - 2
    assert report["objects"]["vehicle"] == 2  # the parked ones; the moving two are gone


def test_viterbi_smooths_the_lane(report):
    lane = report["ego_lane"]
    assert lane["Viterbi"]["switches"] == 1 < lane["nearest lane"]["switches"]
    assert lane["Viterbi"]["accuracy"] > lane["nearest lane"]["accuracy"]


def test_splitting_by_row_flatters_the_model():
    for scores in experiments.leakage(0).values():
        assert scores["by row"] > scores["by object"] + 0.03
