"""Each hand-written model against scikit-learn's on the same data. Where the algorithm is exact
the answers must match; where it has randomness or its own solver, they must be as good."""

import numpy as np
import pytest
from sklearn.decomposition import PCA
from sklearn.ensemble import HistGradientBoostingClassifier, RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.svm import LinearSVC
from sklearn.tree import DecisionTreeClassifier

from staticmap import models


def accuracy(model, x, y):
    return (model.predict(x) == y).mean()


def test_naive_bayes_matches(shapes):
    x, y, test, _ = shapes
    ours = models.GaussianNaiveBayes().fit(x, y).predict_proba(test)
    theirs = GaussianNB().fit(x, y).predict_proba(test)
    np.testing.assert_allclose(ours, theirs, atol=1e-6)


def test_nearest_neighbours_matches(shapes):
    x, y, test, _ = shapes
    scale = StandardScaler().fit(x)
    theirs = KNeighborsClassifier(7).fit(scale.transform(x), y).predict(scale.transform(test))
    assert (models.KNearestNeighbors(7).fit(x, y).predict(test) == theirs).mean() > 0.99


def test_logistic_regression_reaches_the_same_minimum(shapes):
    x, y, test, _ = shapes
    scale = StandardScaler().fit(x)
    # scikit-learn penalizes the sum of losses, ours the mean: alpha = l2 * n.
    theirs = LogisticRegression(alpha=1e-2 * len(x), max_iter=5000).fit(scale.transform(x), y)
    ours = models.LogisticRegression(l2=1e-2, steps=3000).fit(x, y)
    np.testing.assert_allclose(
        ours.predict_proba(test), theirs.predict_proba(scale.transform(test)), atol=0.01
    )


def test_linear_svm_matches_liblinear(shapes):
    x, y, test, _ = shapes
    scale = StandardScaler().fit(x)
    ours = models.LinearSVM(passes=60).fit(x, y)
    theirs = np.column_stack(
        [
            LinearSVC(loss="hinge", C=1.0, max_iter=100_000)
            .fit(scale.transform(x), y == c)
            .decision_function(scale.transform(test))
            for c in range(5)
        ]
    )
    assert (ours.predict(test) == theirs.argmax(1)).mean() > 0.97
    # Sparse in the data: most training points are not support vectors.
    assert np.mean([len(s) for s in ours.support]) < 0.5 * len(x)


@pytest.mark.parametrize(
    "ours, theirs",
    [
        (models.DecisionTree(8, 3), DecisionTreeClassifier(max_depth=8, min_samples_leaf=3)),
        (models.RandomForest(), RandomForestClassifier(60, min_samples_leaf=2, random_state=0)),
        (models.GradientBoosting(), HistGradientBoostingClassifier(random_state=0)),
    ],
    ids=["tree", "forest", "boosting"],
)
def test_tree_models_are_as_good(shapes, ours, theirs):
    x, y, test_x, test_y = shapes
    assert (
        accuracy(ours.fit(x, y), test_x, test_y) > accuracy(theirs.fit(x, y), test_x, test_y) - 0.03
    )


def test_pca_matches_up_to_sign(shapes):
    x = shapes[0]
    ours = models.PCA().fit(x, 3)
    theirs = PCA(3).fit(x)
    np.testing.assert_allclose(np.abs(ours.components), np.abs(theirs.components_), atol=1e-6)
    np.testing.assert_allclose(ours.explained, theirs.explained_variance_ratio_)
