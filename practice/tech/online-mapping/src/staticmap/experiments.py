"""Experiments on the object classifier: which model, and how an evaluation can fool you."""

from __future__ import annotations

import numpy as np

from . import features, metrics, models, objects

MODELS = {
    "naive Bayes": models.GaussianNaiveBayes,
    "logistic regression": models.LogisticRegression,
    "linear SVM": models.LinearSVM,
    "k-nearest neighbours": models.KNearestNeighbors,
    "decision tree": models.DecisionTree,
    "random forest": models.RandomForest,
    "gradient boosting": models.GradientBoosting,
}


def compare(seed: int = 0, n_objects: int = 800, views: int = 4) -> dict:
    """Train every model on the same objects, tune the temperature on a validation set, and
    score once on test objects no model has seen any view of."""
    rng = np.random.default_rng(seed)
    x, y, group = features.dataset(n_objects, views, seed)
    rest, test = metrics.group_split(group, 0.3, rng)
    train_rows, valid_rows = metrics.group_split(group[rest], 0.2, rng)
    train, valid = np.flatnonzero(rest)[train_rows], np.flatnonzero(rest)[valid_rows]
    out = {"sizes": (len(train), len(valid), int(test.sum())), "models": {}}
    fitted = {}
    for name, model_class in MODELS.items():
        model = fitted[name] = model_class().fit(x[train], y[train])
        proba = model.predict_proba(x[test])
        temperature = metrics.fit_temperature(model.predict_proba(x[valid]), y[valid])
        predicted = proba.argmax(1)
        low, high = metrics.bootstrap_interval(predicted == y[test], group[test], rng)
        out["models"][name] = {
            "accuracy": float((predicted == y[test]).mean()),
            "interval": (float(low), float(high)),
            "macro_f1": metrics.macro_f1(y[test], predicted, len(objects.KINDS)),
            "log_loss": metrics.log_loss(proba, y[test]),
            "ece": metrics.expected_calibration_error(proba, y[test]),
            "temperature": temperature,
            "ece_scaled": metrics.expected_calibration_error(
                metrics.temperature_scale(proba, temperature), y[test]
            ),
        }
    best = max(out["models"], key=lambda name: out["models"][name]["macro_f1"])
    out["best"] = best
    drops = metrics.permutation_importance(fitted[best], x[test], y[test], rng)
    out["importance"] = sorted(
        zip(features.NAMES, drops.tolist(), strict=True), key=lambda item: -item[1]
    )
    out["confusion"] = metrics.confusion(
        y[test], fitted[best].predict(x[test]), len(objects.KINDS)
    ).tolist()
    pca = models.PCA().fit(models.Standardizer().fit(x[train]).transform(x[train]), 4)
    out["pca_explained"] = pca.explained.tolist()
    return out


def leakage(seed: int = 0, n_objects: int = 60, views: int = 30) -> dict:
    """The same data split two ways. By row, other views of a test object are in the training
    set, and the model only has to recognize the object again."""
    rng = np.random.default_rng(seed)
    x, y, group = features.dataset(n_objects, views, seed)
    by_row = metrics.group_split(np.arange(len(y)), 0.3, rng)
    by_object = metrics.group_split(group, 0.3, rng)
    out = {}
    for name, make in (
        ("1-nearest neighbour", lambda: models.KNearestNeighbors(1)),
        ("random forest", models.RandomForest),
    ):
        out[name] = {
            split: float((make().fit(x[tr], y[tr]).predict(x[te]) == y[te]).mean())
            for split, (tr, te) in (("by row", by_row), ("by object", by_object))
        }
    return out
