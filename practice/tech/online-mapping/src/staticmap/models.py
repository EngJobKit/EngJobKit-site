"""The classic supervised models, written out. All share fit(x, y), predict_proba(x) and
predict(x), with y holding class numbers 0..k-1.

The tests compare them with scikit-learn. Use scikit-learn, XGBoost or LightGBM for real work;
read these to be able to explain what those do.
"""

from __future__ import annotations

import numpy as np


def softmax(scores: np.ndarray) -> np.ndarray:
    scores = scores - scores.max(1, keepdims=True)  # avoids overflow; same result
    e = np.exp(scores)
    return e / e.sum(1, keepdims=True)


class Classifier:
    def predict(self, x: np.ndarray) -> np.ndarray:
        return self.predict_proba(x).argmax(1)


class Standardizer:
    """Zero mean, unit variance, learned from the training set only. Distance and gradient
    based models need it; trees don't care."""

    def fit(self, x):
        self.mean, self.std = x.mean(0), x.std(0) + 1e-12
        return self

    def transform(self, x):
        return (x - self.mean) / self.std


class LogisticRegression(Classifier):
    """Softmax regression with an L2 penalty, by gradient descent with momentum. The loss (the
    negative log likelihood) is convex, so there is one minimum."""

    def __init__(self, l2: float = 1e-3, rate: float = 0.5, steps: int = 1500):
        self.l2, self.rate, self.steps = l2, rate, steps

    def fit(self, x, y):
        self.scale = Standardizer().fit(x)
        x = np.column_stack([self.scale.transform(x), np.ones(len(x))])
        onehot = np.eye(y.max() + 1)[y]
        w = np.zeros((x.shape[1], onehot.shape[1]))
        velocity = np.zeros_like(w)
        penalty = np.ones_like(w)
        penalty[-1] = 0  # never shrink the intercept
        for _ in range(self.steps):
            gradient = x.T @ (softmax(x @ w) - onehot) / len(x) + self.l2 * penalty * w
            velocity = 0.9 * velocity - self.rate * 0.1 * gradient
            w += velocity
        self.w = w
        return self

    def predict_proba(self, x):
        x = np.column_stack([self.scale.transform(x), np.ones(len(x))])
        return softmax(x @ self.w)


class GaussianNaiveBayes(Classifier):
    """Generative: model p(x | class) with one Gaussian per feature, assumed independent given
    the class, then apply Bayes' rule. Trains in one pass and copes with little data."""

    def fit(self, x, y):
        k = y.max() + 1
        self.prior = np.log(np.bincount(y, minlength=k) / len(y))
        self.mean = np.array([x[y == c].mean(0) for c in range(k)])
        self.var = np.array([x[y == c].var(0) for c in range(k)]) + 1e-9 * x.var(0).max()
        return self

    def predict_proba(self, x):
        z = (x[:, None] - self.mean) ** 2 / self.var
        return softmax(self.prior - 0.5 * (z + np.log(2 * np.pi * self.var)).sum(2))


class KNearestNeighbors(Classifier):
    """No training: vote among the k closest training points. All the cost is at prediction."""

    def __init__(self, k: int = 7):
        self.k = k

    def fit(self, x, y):
        self.scale = Standardizer().fit(x)
        self.x, self.y = self.scale.transform(x), y
        return self

    def predict_proba(self, x):
        x = self.scale.transform(x)
        d2 = (x**2).sum(1)[:, None] - 2 * x @ self.x.T + (self.x**2).sum(1)
        nearest = np.argsort(d2, axis=1, kind="stable")[:, : self.k]
        return np.eye(self.y.max() + 1)[self.y[nearest]].mean(1)


class LinearSVM(Classifier):
    """One linear support vector machine per class against the rest: minimize
    |w|^2 / 2 + C sum(max(0, 1 - t (w . x))).

    Solved in the dual by coordinate descent, as LIBLINEAR does: each training point has a
    weight alpha between 0 and C, w is their sum, and one alpha at a time is set to its best
    value. The points that end with alpha > 0 are the support vectors; the rest could be
    deleted without changing the model. A kernel SVM replaces every x . x' with k(x, x').

    The margins are not probabilities: predict_proba is a softmax of them, to be calibrated
    (Platt scaling) before anyone trusts it."""

    def __init__(self, c: float = 1.0, passes: int = 30, seed: int = 0):
        self.c, self.passes, self.seed = c, passes, seed

    def fit(self, x, y):
        self.scale = Standardizer().fit(x)
        x = np.column_stack([self.scale.transform(x), np.ones(len(x))])  # 1 for the intercept
        rng = np.random.default_rng(self.seed)
        curvature = (x**2).sum(1)
        columns = []
        self.support = []
        for c in range(y.max() + 1):
            t = np.where(y == c, 1.0, -1.0)
            w, alpha = np.zeros(x.shape[1]), np.zeros(len(x))
            for _ in range(self.passes):
                for i in rng.permutation(len(x)):
                    gradient = t[i] * (x[i] @ w) - 1
                    best = min(max(alpha[i] - gradient / curvature[i], 0.0), self.c)
                    if best != alpha[i]:
                        w += (best - alpha[i]) * t[i] * x[i]
                        alpha[i] = best
            columns.append(w)
            self.support.append(np.flatnonzero(alpha > 0))
        self.w = np.column_stack(columns)
        return self

    def decision_scores(self, x):
        return np.column_stack([self.scale.transform(x), np.ones(len(x))]) @ self.w

    def predict_proba(self, x):
        return softmax(2 * self.decision_scores(x))


class Tree:
    """A CART tree that predicts a vector, splitting to reduce the squared error.

    With one-hot targets the squared error of a node is n (1 - sum p^2): exactly the Gini
    impurity. So this one class is both the classification and the regression tree."""

    def __init__(self, max_depth=8, min_leaf=3, max_features=None, rng=None):
        self.max_depth, self.min_leaf = max_depth, min_leaf
        self.max_features, self.rng = max_features, rng

    def fit(self, x, targets):
        self.leaves: list[np.ndarray] = []  # the value of each leaf
        self.root = self._grow(x, targets, 0)
        return self

    def _grow(self, x, targets, depth):
        if depth < self.max_depth and len(x) >= 2 * self.min_leaf and targets.var(0).sum() > 0:
            split = self._best_split(x, targets)
            if split:
                feature, threshold = split
                left = x[:, feature] <= threshold
                return (
                    feature,
                    threshold,
                    self._grow(x[left], targets[left], depth + 1),
                    self._grow(x[~left], targets[~left], depth + 1),
                )
        self.leaves.append(targets.mean(0))
        return len(self.leaves) - 1

    def _best_split(self, x, targets):
        """Sort by each feature once; running sums then score every threshold together."""
        n = len(x)
        features = range(x.shape[1])
        if self.max_features:
            features = self.rng.choice(x.shape[1], self.max_features, replace=False)
        total = targets.sum(0)
        best_score, best = (total**2).sum() / n + 1e-9, None
        n_left = np.arange(1, n)
        sizes_ok = (n_left >= self.min_leaf) & (n - n_left >= self.min_leaf)
        for f in features:
            order = np.argsort(x[:, f], kind="stable")
            values = x[order, f]
            left = np.cumsum(targets[order], axis=0)[:-1]
            # SSE = sum(y^2) - |sum(y)|^2 / n per side, and the first term never changes.
            score = (left**2).sum(1) / n_left + ((total - left) ** 2).sum(1) / (n - n_left)
            score[~(sizes_ok & (values[1:] > values[:-1]))] = -np.inf
            i = score.argmax()
            if score[i] > best_score:
                best_score, best = score[i], (f, (values[i] + values[i + 1]) / 2)
        return best

    def apply(self, x) -> np.ndarray:
        """The leaf number each row ends up in."""
        out = np.empty(len(x), dtype=int)

        def walk(node, rows):
            if isinstance(node, int):
                out[rows] = node
                return
            feature, threshold, left, right = node
            goes_left = x[rows, feature] <= threshold
            walk(left, rows[goes_left])
            walk(right, rows[~goes_left])

        walk(self.root, np.arange(len(x)))
        return out

    def predict(self, x) -> np.ndarray:
        return np.array(self.leaves)[self.apply(x)]


class DecisionTree(Classifier):
    def __init__(self, max_depth=8, min_leaf=3):
        self.max_depth, self.min_leaf = max_depth, min_leaf

    def fit(self, x, y):
        self.tree = Tree(self.max_depth, self.min_leaf).fit(x, np.eye(y.max() + 1)[y])
        return self

    def predict_proba(self, x):
        return self.tree.predict(x)


class RandomForest(Classifier):
    """Bagging: deep trees, each on a bootstrap sample and choosing among a random few features
    at each split, then averaged. Averaging cuts variance; the randomness keeps the trees from
    making the same mistakes."""

    def __init__(self, trees=60, max_depth=12, min_leaf=2, seed=0):
        self.n_trees, self.max_depth, self.min_leaf, self.seed = trees, max_depth, min_leaf, seed

    def fit(self, x, y):
        rng = np.random.default_rng(self.seed)
        onehot = np.eye(y.max() + 1)[y]
        features = max(1, int(np.sqrt(x.shape[1])))
        self.trees = []
        for _ in range(self.n_trees):
            pick = rng.integers(0, len(x), len(x))
            tree = Tree(self.max_depth, self.min_leaf, features, rng)
            self.trees.append(tree.fit(x[pick], onehot[pick]))
        return self

    def predict_proba(self, x):
        return np.mean([tree.predict(x) for tree in self.trees], axis=0)


class GradientBoosting(Classifier):
    """Boosting: shallow trees added one at a time, each fitted to what the model still gets
    wrong (the negative gradient of the log loss, y - p). Boosting cuts bias; the small rate
    and the number of rounds control overfitting."""

    def __init__(self, rounds=60, rate=0.15, max_depth=3, min_leaf=5):
        self.rounds, self.rate = rounds, rate
        self.max_depth, self.min_leaf = max_depth, min_leaf

    def fit(self, x, y):
        k = y.max() + 1
        onehot = np.eye(k)[y]
        self.base = np.log(onehot.mean(0))
        scores = np.tile(self.base, (len(x), 1))
        self.trees: list[list[Tree]] = []
        for _ in range(self.rounds):
            p = softmax(scores)
            stage = []
            for c in range(k):
                residual = onehot[:, c] - p[:, c]
                tree = Tree(self.max_depth, self.min_leaf).fit(x, residual[:, None])
                leaf = tree.apply(x)
                # A Newton step in each leaf instead of the mean residual (Friedman's formula).
                for j in range(len(tree.leaves)):
                    r = residual[leaf == j]
                    hessian = (np.abs(r) * (1 - np.abs(r))).sum()
                    tree.leaves[j] = np.array([(k - 1) / k * r.sum() / max(hessian, 1e-9)])
                scores[:, c] += self.rate * tree.predict(x)[:, 0]
                stage.append(tree)
            self.trees.append(stage)
        return self

    def decision_scores(self, x):
        scores = np.tile(self.base, (len(x), 1))
        for stage in self.trees:
            for c, tree in enumerate(stage):
                scores[:, c] += self.rate * tree.predict(x)[:, 0]
        return scores

    def predict_proba(self, x):
        return softmax(self.decision_scores(x))


class PCA:
    """Principal component analysis by SVD: the orthogonal directions of largest variance."""

    def fit(self, x, components: int):
        self.mean = x.mean(0)
        _, singular, vt = np.linalg.svd(x - self.mean, full_matrices=False)
        self.components = vt[:components]
        variance = singular**2 / (len(x) - 1)
        self.explained = variance[:components] / variance.sum()
        return self

    def transform(self, x):
        return (x - self.mean) @ self.components.T

    def inverse_transform(self, z):
        return z @ self.components + self.mean
