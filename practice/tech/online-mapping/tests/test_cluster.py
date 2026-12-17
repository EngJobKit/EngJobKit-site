import numpy as np
from sklearn.cluster import DBSCAN
from sklearn.metrics import adjusted_rand_score

from staticmap import cluster


def blobs(seed=0):
    rng = np.random.default_rng(seed)
    centres = np.array([[0, 0], [8, 0], [0, 8]])
    truth = rng.integers(0, 3, 600)
    return centres[truth] + rng.normal(0, 0.7, (600, 2)), truth


def test_dbscan_matches():
    x, _ = blobs()
    x = np.vstack([x, np.random.default_rng(1).uniform(-5, 13, (80, 2))])  # noise
    ours = cluster.dbscan(x, 0.6, 6)
    theirs = DBSCAN(eps=0.6, min_samples=6).fit(x)
    assert ((ours == -1) == (theirs.labels_ == -1)).all()
    core = theirs.core_sample_indices_  # border points may go to either neighbour
    assert adjusted_rand_score(ours[core], theirs.labels_[core]) == 1.0


def test_kmeans_finds_round_blobs():
    x, truth = blobs()
    _, labels = cluster.kmeans(x, 3, np.random.default_rng(0))
    assert adjusted_rand_score(truth, labels) > 0.99


def test_gmm_finds_a_small_bright_component():
    rng = np.random.default_rng(0)
    values = np.concatenate([rng.normal(0.18, 0.06, 4850), rng.normal(0.62, 0.12, 150)])
    weights, means, covs, _ = cluster.gmm(values[:, None], 2, rng)
    bright = means[:, 0].argmax()
    assert abs(weights[bright] - 0.03) < 0.005
    assert abs(means[bright, 0] - 0.62) < 0.03
    assert abs(np.sqrt(covs[bright, 0, 0]) - 0.12) < 0.02
    assert 0.3 < cluster.otsu(values) < 0.45


def test_voxel_downsample_averages_each_cell():
    points = np.array([[0.1, 0.1, 5.0], [0.3, 0.3, 7.0], [2.0, 2.0, 1.0]])
    centres, count = cluster.voxel_downsample(points, 1.0, dims=2)
    assert count.tolist() == [2, 1]
    np.testing.assert_allclose(centres[0], [0.2, 0.2, 6.0])
