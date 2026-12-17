"""The pipeline takes several seconds, so the tests that read its report share one run."""

import pytest

from staticmap import features, pipeline


@pytest.fixture(scope="session")
def report():
    return pipeline.run(seed=0)


@pytest.fixture(scope="session")
def shapes():
    """Object features split by object: (x_train, y_train, x_test, y_test)."""
    x, y, group = features.dataset(300, 4, seed=3)
    train = group < 210
    return x[train], y[train], x[~train], y[~train]
