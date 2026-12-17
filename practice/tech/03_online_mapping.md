# Machine learning for online mapping: classical and deep

The machine learning behind a self-driving truck's map of the road around it, on one simulated problem. The classical half (robust fitting, clustering, classifiers, Kalman filters, pose graphs, data association, honest evaluation) is written out in NumPy and checked against scikit-learn and SciPy. The deep half (a vector-map transformer trained with a Hungarian set loss and fused with an out-of-date prior map, diffusion and flow matching for the road ahead, and what it costs to run) is PyTorch, scored against classical baselines. Every part comes with the questions an interviewer would ask.

## What it does

The project lives in `tech/online-mapping/`. It's shaped like the work of an ML engineer on the team that maps the static world for a self-driving vehicle: lane lines, stop lines, crosswalks, poles and signs, built live from onboard sensors and compared with a map made earlier. It has two halves that share a simulator, a metric library and a habit of comparing everything with a simple baseline.

**The classical half** is one simulated drive.

- **A simulated world and drive.** 300 m of three-lane highway. The truck records 151 LiDAR scans, wheel odometry and satellite positions, all noisy. Two other vehicles drive alongside and two are parked on the shoulder.
- **A prior map that is out of date.** Road works have moved one lane line 0.9 m, one sign is new and one pole is gone.
- **The pipeline** finds the ground and the paint, works out where the truck is, builds the lane lines and markings, classifies what stands beside the road, and reports what changed.
- **Truth is used only to score**, so every stage has a number: precision and recall, position error, map error.

```mermaid
flowchart TD
  Raw[["LiDAR scans, odometry, GPS"]]:::muted --> Seg["Ground and paint<br/>RANSAC, Gaussian mixture"]
  Prior[("Prior map")]:::accent --> Loc["Localization<br/>Kalman filter, Hungarian matching"]
  Seg --> Loc
  Loc --> Lines["Lane lines, stop line, crosswalk<br/>DBSCAN, robust curve fits"]
  Loc --> Obj["Static objects<br/>DBSCAN, PCA features, boosted trees"]
  Lines --> Change["What changed?<br/>log odds"]:::warn
  Obj --> Change
  Prior --> Change
  Loc -.-> Off["Offline smoothing<br/>pose graph"]:::purple
```

**The deep half** needs a different kind of data: thousands of different roads, not one drive. So it generates random scenes in the truck's own frame.

- **Random road scenes.** Curving roads with two to four lanes, solid and dashed paint, worn paint, vehicles that hide the road, and a prior map that is accurate, out of date or missing.
- **A vector-map transformer** reads a bird's-eye-view raster and outputs the lane lines directly, one per learned query, trained with a Hungarian set loss. It is scored against the classical pipeline on the same scenes, with and without the prior map as an input.
- **Diffusion and flow-matching models** draw samples of the road beyond what the sensors saw, and are scored against a polynomial and a Gaussian process on accuracy and on whether their uncertainty is honest.
- **What it costs to run:** parameters, FLOPs, latency (and its 99th percentile), and a check that the exported graph is the model.

```mermaid
flowchart TD
  Scene[["Random scene<br/>LiDAR returns"]]:::muted --> Bev["Bird's-eye-view raster"]
  Bev --> Net["CNN, transformer encoder,<br/>8 learned queries, decoder"]
  PriorMap[("Prior map<br/>accurate, stale or missing")]:::accent -.-> Net
  Net --> Out["Lane lines: a class and<br/>10 points each"]
  Out --> Loss["Hungarian match,<br/>then L1 and cross-entropy"]:::warn
  Seen[["Lines seen out to 24 m"]]:::muted --> Gen["Diffusion or flow:<br/>noise to road ahead"]:::purple
  Gen --> Ahead["Samples of the road<br/>28 to 48 m"]
```

> **Key idea.** A modern mapping model is a neural network, but what surrounds it (localization, ground truth, matching, tracking, evaluation and safety checks) is made of the classical methods. The deep half reuses them: the Hungarian algorithm from the classical half is inside its loss, and the classical pipeline is its baseline and its watchdog.

> **Pitfall.** Every number here comes from a simulator I wrote. It teaches the mechanics and shows how methods rank on a controlled problem; it says nothing about how any of them would do on real roads.

Short on time? Read [evaluating honestly](#/tech/online-mapping/evaluating-honestly), [robust fitting](#/tech/online-mapping/robust-fitting), [state estimation](#/tech/online-mapping/state-estimation), [vector maps as set prediction](#/tech/online-mapping/vector-maps-as-set-prediction), [diffusion and flow matching](#/tech/online-mapping/diffusion-and-flow-matching) and [training and evaluating for the real world](#/tech/online-mapping/training-and-evaluating-for-the-real-world), then answer the [interview questions](#/tech/online-mapping/interview-questions) out loud.

## Run it

You need Python 3.12 or newer and [uv](https://docs.astral.sh/uv/). From the repo root:

```
cd tech/online-mapping
uv sync                    # a .venv with the locked versions
uv run staticmap drive     # the whole pipeline, scored against the truth
uv run staticmap models    # seven classifiers on the object clusters
uv run staticmap leakage   # how the wrong train/test split flatters a model
uv run pytest              # the hand-written algorithms against scikit-learn and SciPy
```

The deep half needs PyTorch, which is an optional extra (the CPU-only build, about 200 MB, so no GPU is needed):

```
uv sync --extra deep
uv run --extra deep staticmap vectormap   # trains three transformers and scores them: about 5 minutes
uv run --extra deep staticmap generate    # trains a diffusion and a flow model: about 2 minutes
uv run --extra deep pytest                # the same tests, plus the PyTorch ones
```

Add `--steps 200` to either command for a quick look; the models will be much worse. Everything is seeded, but training on a CPU is not bit-for-bit repeatable across machines (the order of floating-point additions depends on the thread count), so expect the deep results to move by a few hundredths. The output of both commands is in [vector maps as set prediction](#/tech/online-mapping/vector-maps-as-set-prediction) and [diffusion and flow matching](#/tech/online-mapping/diffusion-and-flow-matching).

`staticmap drive` prints (everything comes from a seed, so yours should match):

```
drive: 151 scans, 567,713 LiDAR returns, 12,099 of them paint
ground (RANSAC): precision 0.998, recall 1.000

paint from brightness      precision  recall     F1
  fixed                         0.71    0.90   0.80
  otsu                          0.84    0.96   0.90
  gmm                           0.84    0.97   0.90

localization               RMSE (m)  worst (m)  heading (deg)
  odometry only                7.59      14.70           2.76
  GPS only                     1.24       3.01              -
  EKF: odometry + GPS          0.59       0.81           0.64
  EKF: + mapped landmarks      0.13       0.22           0.16
  pose graph (offline)         0.02       0.07           0.04

map built with     lines  median/95% error (cm)  AP@0.2 AP@0.5 AP@1.0  off prior
  odometry + GPS       5               28 / 55    0.00   0.42   0.42  0.27 m, 0.18 deg
  + landmarks          4                 3 / 6    0.69   1.00   1.00  0.05 m, 0.01 deg
  pose graph           4                 1 / 3    1.00   1.00   1.00  0.00 m, 0.00 deg
  true poses           4                 1 / 3    1.00   1.00   1.00  0.01 m, 0.00 deg

lane lines: d=-5.4 solid, d=-1.8 dashed, d=+2.1 dashed, d=+5.4 solid
stop line: s=286.1; crosswalk: s=290.1 to 293.1

changed since the prior map:
  line at d=+1.8: moved 0.89 m left from s=125 to 200
  poles and signs: 17 of 19 mapped ones found
  new sign at s=245, d=8
  missing from the road: s=132, d=-8
  missing from the road: s=202, d=8

static clusters classified as: 11 pole, 7 sign, 2 vehicle, 16 vegetation, 2 barrier
ego lane by nearest lane: 94.7% right, 15 lane changes
ego lane by Viterbi: 98.0% right, 1 lane changes
```

One line of that report is wrong: the pole at s=132 is still there. [Building the map](#/tech/online-mapping/building-the-map) explains why it was missed, and it was left that way on purpose.

```
src/staticmap/
  world.py        the road, what stands beside it, and the out-of-date prior map
  sensors.py      the drive: poses, odometry, GPS and LiDAR scans with their noise
  objects.py      point clouds of poles, signs, vehicles, vegetation and barriers
  geometry.py     rigid transforms, Kabsch, ICP, homography
  robust.py       least squares, Huber, RANSAC, Hough, Gaussian process
  cluster.py      k-means, Gaussian mixture by EM, DBSCAN, Otsu, voxel grid
  features.py     PCA shape features and the training set
  models.py       seven classifiers and PCA
  metrics.py      precision, recall, AP, calibration, splits, map distances, CRPS
  filters.py      Kalman, extended Kalman and particle filters, log odds
  posegraph.py    offline smoothing by Gauss-Newton
  association.py  Hungarian assignment and Viterbi
  pipeline.py     the stages, from scans to the change report
  experiments.py  the model comparison and the leakage demonstration
  scenes.py       random road scenes in the truck's frame: the data for the deep half
  baseline.py     the classical answer on those scenes: DBSCAN and robust polynomial fits
  roadahead.py    completing the road: the task, a polynomial, a Gaussian process, scoring
  deep/
    vectormap.py  the vector-map transformer, its Hungarian set loss, training
    generative.py diffusion (DDPM, DDIM) and flow matching
    deploy.py     parameters, FLOPs, latency and the exported graph
    experiments.py  the runs behind the vectormap and generate commands
  cli.py          the staticmap command
tests/            pytest, with scikit-learn and SciPy as the referees
```

The [file browser](#/tech/online-mapping/files) has every file. Each code block below is captioned with its file name; click it to open the file there.

## Where classical methods still matter

A common design for online mapping today is a transformer that takes camera and LiDAR features and outputs map elements as polylines; the deep half of this page builds a small one. An interviewer still expects the classical toolbox, because it does the work around the network:

| Where | Classical method | Why not a network |
|---|---|---|
| Training a set-prediction model (the DETR family, such as MapTR) | Hungarian matching of predictions to ground truth | An exact assignment is needed inside the loss |
| Losses and metrics for map elements | Chamfer distance, average precision | They define what "right" means |
| Making ground truth offline (auto-labeling) | ICP, pose graphs, accumulating scans | Geometry gives centimetre labels without labelling them by hand |
| Localization and sensor calibration | Kalman filters, factor graphs, PnP | Physics is known, little data is needed, uncertainty comes with it |
| Cleaning up a network's output | Non-maximum suppression, polyline simplification, tracking over time | Cheap, deterministic and easy to test |
| Using a prior map | Bayesian evidence for "has this changed?" | Has to be explainable and tunable |
| Runtime monitors | Residuals, gating, plausibility checks | A monitor must not fail the same way as what it watches |
| Finding training data | Clustering embeddings, nearest-neighbour search, uncertainty sampling | No labels yet |
| Small tabular problems | Logistic regression, gradient boosting | Hundreds of rows, not millions |

Choosing between the two is itself a question you'll be asked:

| Reach for a classical method when | Reach for deep learning when |
|---|---|
| You can write down the model: geometry, motion, noise | You can't write rules for the input: raw pixels, dense point clouds |
| There is little labelled data | There is a lot of it |
| Behaviour must be explained, bounded or certified | Accuracy on a long tail matters most |
| Compute or latency is tight | You have an accelerator and a budget for it |
| The inputs are a few meaningful numbers | The features would have to be learned |

> **Interview tip.** Say what the classical baseline would be before you propose a network. It shows you understand the problem, it gives the number to beat, and it is often the fallback when the network fails.

## Fundamentals

### Generalization, bias and variance

A model is fit to a sample and used on data it hasn't seen. Its expected squared error on new data splits into three parts:

```
E[(y - f(x))^2]  =  bias^2            the model is too simple to express the truth
                  + variance          the fit changes a lot with the sample it got
                  + noise             nothing can remove this
```

| Symptom | Diagnosis | What helps |
|---|---|---|
| Training and validation error both high | High bias (underfitting) | A richer model, better features, less regularization, boosting |
| Training error low, validation error much higher | High variance (overfitting) | More data, regularization, a simpler model, bagging, early stopping |
| Both low, production error high | The data differs | Check the splits and the features against what is served |

A learning curve (error against training set size) tells the first two apart: if the curves have met at a high error, more data won't help.

**The curse of dimensionality.** As dimensions grow, data becomes sparse and the nearest and farthest neighbours end up at similar distances. Distance-based methods (k-NN, k-means, DBSCAN, RBF kernels) suffer first. Reduce dimensions or learn a better embedding.

### Losses are assumptions about noise

Maximum likelihood (MLE) picks the parameters that make the data most probable. Taking the negative log turns a noise model into a loss:

| Assume | Loss | Used in |
|---|---|---|
| Gaussian noise | Squared error | Least squares, Kalman filters, pose graphs |
| Laplace noise | Absolute error | Regression that ignores outliers more |
| Gaussian in the middle, heavy tails | Huber | [Robust fitting](#/tech/online-mapping/robust-fitting) |
| A yes/no outcome | Log loss (binary cross-entropy) | Logistic regression, boosting |
| One of k classes | Cross-entropy | Softmax classifiers |
| Only the margin matters | Hinge | Support vector machines |

Maximum a posteriori (MAP) adds a prior on the parameters. A Gaussian prior is the L2 penalty; a Laplace prior is L1.

### Regularization

| Method | Effect | When |
|---|---|---|
| L2 (ridge) | Shrinks all weights smoothly; keeps correlated features together | The default |
| L1 (lasso) | Drives weights to exactly zero, because its constraint region has corners | You want a sparse model or feature selection |
| Elastic net | Both | Many correlated features, and sparsity |
| Early stopping | Stops before the model fits noise | Boosting and anything trained iteratively |
| Depth, leaf size, subsampling | Limits what a tree can memorize | Trees and forests |
| Averaging (bagging) | Cuts variance | Unstable models such as deep trees |

### Optimization

| Method | Step | Use it for |
|---|---|---|
| Gradient descent, SGD, momentum | Downhill by the gradient, on all the data or a batch | Large, smooth problems |
| Newton (IRLS for logistic regression) | Uses the second derivative | Few parameters; converges in a handful of steps |
| Gauss-Newton | Newton for least squares, approximating the Hessian by `J^T J` | Registration, calibration, pose graphs |
| Levenberg-Marquardt | Gauss-Newton with damping that slides towards gradient descent | The same, from a poor starting guess |
| Coordinate descent | One variable at a time, solved exactly | Lasso, the SVM dual |

A convex problem (linear and logistic regression, SVMs) has one minimum. k-means, mixtures, ICP and pose graphs don't: initialization matters.

## Evaluating honestly

Interviews for senior roles spend more time here than on any one model, because this is where real projects go wrong.

### Splits and leakage

Train on one set, tune on a second, and score on a third once. The hard part is what goes where: rows that are alike must stay together. Sensor data is full of near-duplicates, the same object seen in thirty frames or the same street driven twice.

`staticmap leakage` scores two models on the same data, split two ways:

```
test accuracy              split by row   split by object
  1-nearest neighbour             0.931             0.850
  random forest                   0.978             0.922
```

Split by row, other views of every test object are in the training set, so the model only has to recognize the object again. The second column is what a new road would get.

| Data | Split by |
|---|---|
| Frames from drives | Drive, and better by location too |
| Map data | Geographic tile, with a margin between train and test tiles |
| Events over time | Time: train on the past, test on the future |
| Several rows per user, object or device | That id |

> **Pitfall.** Fitting anything on all the data before splitting: a scaler, a feature selection, an imputation value, a PCA. Each leaks the test set into training. Fit them inside the training fold.

With little data, use k-fold cross-validation (grouped the same way). When you also choose hyperparameters with it, nest it: an inner loop tunes, an outer loop scores.

### Classification metrics

```
precision = TP / (TP + FP)        of what I flagged, how much was right
recall    = TP / (TP + FN)        of what was there, how much did I find
F1        = 2 TP / (2 TP + FP + FN)
```

| Metric | Answers | Watch out |
|---|---|---|
| Accuracy | How often right | Useless when one class is rare |
| Precision and recall at a threshold | What happens at the operating point | State the threshold |
| Average precision (area under the PR curve) | Ranking quality for a rare positive | Its baseline is the positive rate, not 0.5 |
| ROC AUC | Chance a positive outranks a negative | Looks high even when most alarms are false |
| Macro F1 | Every class matters equally | Noisy when a class is tiny |
| Confusion matrix | Which mistakes happen | Read it before any summary |

A test in the project makes the ROC point: on data with 10% positives, ROC AUC is above 0.83 while average precision is below 0.55.

**Class imbalance.** Pick a metric that ignores the easy majority. Weight classes or resample the training set only (never the test set), then set the threshold from the cost of each mistake. Resampling shifts the predicted probabilities, so calibrate afterwards.

### Calibration

A calibrated model that says 80% is right 80% of the time. It matters whenever something downstream uses the number: fusion, thresholds, a planner. Expected calibration error (ECE) groups predictions by confidence and averages the gap.

| Fix | Parameters | Notes |
|---|---|---|
| Temperature scaling | One | Divides the logits by T. Never changes the predicted class. T above 1 means the model was overconfident |
| Platt scaling | Two | A sigmoid on a score, made for SVMs |
| Isotonic regression | Many | Any monotonic shape, needs more data or it overfits |

Always fit on a validation set, not the training set.

### How sure is the number

A test accuracy of 0.960 against 0.951 may be noise. Report an interval: bootstrap the test set, resampling whole groups, since frames of one object are not independent. To compare two models, bootstrap the difference on the same examples.

```include
online-mapping/src/staticmap/metrics.py
```

## The world and the sensors

Two coordinate frames run through everything. **World** (x, y) is fixed to the earth. **Road** (s, d) is distance along the road and offset left of its centre line, often called a Frenet frame. Lane lines are nearly constant in d, so "find the curves" becomes "find the numbers".

```include
online-mapping/src/staticmap/world.py
```

The noise is what makes the problem. Each sensor fails in its own way, and each failure motivates a method:

| Sensor | Its error | What handles it |
|---|---|---|
| Wheel odometry | Smooth but drifts: a 1% speed scale error and a gyro bias | Corrections from something absolute |
| GPS | Absolute but noisy, with a bias that wanders | Filtering with odometry, landmarks |
| LiDAR brightness | Changes from scan to scan; water and metal glint like paint | A threshold fitted per scan, then requiring repeats |
| LiDAR density | Sparse far away, dense near | Voxel grids, accumulating over time |

```include
online-mapping/src/staticmap/sensors.py
```

## Robust fitting

### Least squares and its weakness

Least squares solves `min sum (a_i x - b_i)^2` in closed form and is optimal for Gaussian noise. Because errors are squared, a point's pull grows with its distance without limit, so a few wrong points can move the fit anywhere. Solve it with QR or SVD (`lstsq`), not by inverting `A^T A`, which squares the condition number. **Total least squares** measures perpendicular distance, for when both coordinates are noisy: it is the first principal component.

### RANSAC

Fit a minimal random sample, count the points that agree, repeat, keep the best and refit on its inliers. The number of samples needed for a probability `p` that one is all inliers, with inlier share `w` and sample size `s`:

```
N = log(1 - p) / log(1 - w^s)
```

| Inlier share | s=2 (line) | s=3 (plane) | s=4 (homography) | s=8 (fundamental matrix) |
|---|---|---|---|---|
| 90% | 3 | 4 | 5 | 9 |
| 70% | 7 | 11 | 17 | 78 |
| 50% | 17 | 35 | 72 | 1,177 |
| 30% | 49 | 169 | 567 | 70,188 |

The table (at p=0.99) says two things: use the smallest sample that defines the model, and RANSAC is cheap until inliers get rare. It can still fail: when the outliers have their own structure (a truck's flat side outvoting the road) it happily fits them, so check the model against what you know, as `ransac_plane` does by requiring a near-horizontal normal. Variants: MSAC and MLESAC score by how well inliers fit rather than counting them; PROSAC samples likely points first.

### Robust losses

Instead of accepting or rejecting points, make far ones count less. These M-estimators are solved by iteratively reweighted least squares (IRLS): fit, compute weights from the residuals, fit again.

| Loss | Weight of a residual r beyond delta | Character |
|---|---|---|
| Squared | 1 | No protection |
| Huber | delta / r | Convex, so it has one minimum: the safe default |
| Cauchy | falls like 1 / r^2 | Stronger, not convex |
| Tukey | 0 | Ignores gross outliers entirely; needs a good start |

The usual recipe is RANSAC to get close, then a robust refit for precision.

### Hough transform and Gaussian processes

The Hough transform lets every point vote for every line through it and takes the peaks. It finds all lines at once and copes with gaps, but the vote table grows exponentially with the number of parameters.

Gaussian process regression fits a whole distribution over functions, set by a kernel that says how alike nearby points are. It returns a mean and an uncertainty that grows in gaps, which suits ground height or a lane through an occlusion. It costs O(n^3), so large problems use sparse approximations.

```include
online-mapping/src/staticmap/robust.py
```

## Clustering and thresholds

| Method | Needs | Finds | Weakness |
|---|---|---|---|
| k-means | k | Round clusters of similar size | Sensitive to start and outliers |
| Gaussian mixture | k | Ellipses, with probabilities | Local maxima; can collapse onto a point |
| DBSCAN | A radius and a minimum count | Any shape, and marks noise | One density for everything |
| HDBSCAN | A minimum cluster size | Clusters of different densities | Slower, harder to explain |
| Agglomerative | A linkage and a cut | A tree of clusters | O(n^2) memory or worse |
| Mean shift | A bandwidth | The modes of a density | Slow |

**k-means** minimizes the squared distance to the closest centre. k-means++ seeding avoids most bad starts. Choose k with the elbow of the error curve or the silhouette score, or better by whether it helps the task.

**Expectation-maximization** fits models with hidden variables. For a mixture, the E step computes each component's responsibility for each point, and the M step refits each component with those weights. The likelihood never decreases, but may stop at a local maximum. k-means is the limit with equal, spherical, shrinking covariances.

**DBSCAN** calls a point a core point if enough neighbours lie within the radius, and grows clusters from core to core. On LiDAR the radius that works near the sensor splits things far away: accumulate scans, use a range-dependent radius, or cluster on the range image.

**Otsu's threshold** splits a histogram where the variance between the two groups is largest. A **voxel grid** replaces the points in each cell by their mean, which evens out density and bounds the cost of everything after it.

In the drive, separating paint from asphalt on brightness:

| Threshold | Precision | Recall |
|---|---|---|
| Fixed at 0.4 | 0.71 | 0.90 |
| Otsu, per scan | 0.84 | 0.96 |
| Two-component Gaussian mixture, per scan | 0.84 | 0.97 |

Adapting to each scan matters; the choice between the adaptive methods doesn't. The remaining false positives are glints, which are as bright as paint, so no threshold can remove them. The next stage does: a glint rarely hits the same 0.2 m cell twice.

```include
online-mapping/src/staticmap/cluster.py
```

> **Key idea.** When a stage can't fix an error, ask what a later stage knows that it doesn't: time, geometry or another sensor.

## Features and PCA

Principal component analysis finds the orthogonal directions of greatest variance: the eigenvectors of the covariance matrix, or equivalently the right singular vectors of the centred data. Standardize first if the features have different units. It is linear and unsupervised, so the direction of most variance need not be the one that separates classes (that is what linear discriminant analysis looks for). t-SNE and UMAP are for looking at embeddings, not for features: distances between their clusters mean little.

For a cluster of 3D points, the three eigenvalues `l1 >= l2 >= l3` describe its shape, a classic of point cloud classification:

| Feature | Formula | High for |
|---|---|---|
| Linearity | `(l1 - l2) / l1` | Poles, wires, curbs |
| Planarity | `(l2 - l3) / l1` | Signs, walls, ground |
| Scatter | `l3 / l1` | Vegetation |
| Verticality | The vertical part of the main axis | Poles and trunks |

```include
online-mapping/src/staticmap/features.py
```

## Supervised models

`staticmap models` trains seven on the object clusters, split by object, tunes a temperature on a validation set and scores once:

```
model                 accuracy (95% interval)  macro F1  log loss    ECE  scaled (T)
naive Bayes           0.909 (0.885 to 0.930)     0.910     0.676  0.071  0.034 (2.63)
logistic regression   0.948 (0.930 to 0.964)     0.947     0.212  0.067  0.016 (0.63)
linear SVM            0.960 (0.946 to 0.973)     0.959     0.141  0.011  0.011 (1.14)
k-nearest neighbours  0.925 (0.903 to 0.946)     0.924     0.396  0.017  0.016 (1.21)
decision tree         0.925 (0.906 to 0.945)     0.926     0.988  0.049  0.045 (2.12)
random forest         0.951 (0.935 to 0.965)     0.951     0.138  0.035  0.011 (0.51)
gradient boosting     0.963 (0.948 to 0.975)     0.961     0.112  0.014  0.011 (0.97)
```

Read it as an interviewer would. The top four have overlapping intervals, so this test doesn't clearly separate them (a paired comparison would be sharper), and speed, simplicity and calibration may decide. Naive Bayes is badly overconfident (T of 2.63) because it counts correlated features as independent evidence. The single tree has a high log loss with decent accuracy: its leaves say 0 or 1 with certainty they haven't earned. The forest is underconfident (T below 1), as averages tend to be.

The confusion matrix of the best one shows where the errors are: 13 signs called poles (the plate was hidden, leaving a post), and vehicles and vegetation mistaken for each other.

```include
online-mapping/src/staticmap/models.py
```

### Linear and logistic regression

Linear regression predicts `w . x`; with squared loss it has a closed form. Logistic regression passes the same sum through a sigmoid (softmax for k classes) and minimizes log loss: it is linear in the log odds, convex, fast, and usually well calibrated. A weight is the change in log odds per unit of its feature, all else equal. On perfectly separable data the weights grow without limit unless you regularize. Correlated features make individual weights unstable while predictions stay fine.

### Naive Bayes, discriminant analysis and nearest neighbours

A **generative** model learns `p(x, y)` and applies Bayes' rule; a **discriminative** one learns `p(y | x)` directly. Generative models do better with very little data and can spot inputs unlike anything seen; discriminative ones win with more.

Naive Bayes assumes features are independent given the class. Linear discriminant analysis fits Gaussians with one shared covariance, which gives a linear boundary; with a covariance per class (QDA) it is quadratic.

k-NN stores the training set and votes. Small k follows noise, large k blurs boundaries. It needs scaled features, and at scale an approximate index (the same machinery as vector search).

### Support vector machines

An SVM finds the boundary with the widest margin, `2 / |w|`. C trades margin width against violations. Only the support vectors matter. The **kernel trick** replaces dot products with `k(x, x')` to get nonlinear boundaries without building the features: with the RBF kernel `exp(-gamma |x - x'|^2)`, a large gamma memorizes. Kernel SVMs cost between O(n^2) and O(n^3) to train, which is why linear SVMs or boosting take over on large data.

### Decision trees, random forests and gradient boosting

A tree splits on one feature at a time, greedily, to make the children purer:

```
Gini impurity  1 - sum p_c^2            entropy  -sum p_c log p_c
```

They almost always pick the same splits. Trees need no scaling, handle interactions and mixed types, and overfit when deep.

| | Random forest | Gradient boosting |
|---|---|---|
| Trees | Deep, independent, in parallel | Shallow, each correcting the last |
| Reduces | Variance | Bias |
| Randomness | Bootstrap rows, random features per split | Optional subsampling |
| More trees | Never overfits more, just plateaus | Eventually overfits: stop early |
| Tuning | Little | Rate, depth, rounds, regularization |

Averaging B trees of variance v and correlation r gives `r v + (1 - r) v / B`, which is why forests work to decorrelate their trees. XGBoost adds second-order gradients and penalties on leaf values; LightGBM grows leaf by leaf on histograms of feature values; both learn which way to send missing values. On tabular data boosted trees remain the model to beat.

**Which features mattered?** Impurity-based importance favors features with many distinct values. Permutation importance (shuffle a column and measure the drop) works for any model. Here it gives height 0.22, length 0.14, top 0.13, width 0.11 and intensity 0.07. SHAP values explain single predictions.

**AdaBoost** reweights the examples the last learner got wrong. It is boosting with an exponential loss, which makes it sensitive to label noise.

### Anomaly detection

When the bad class is rare or unknown, model the normal one: Mahalanobis distance from a fitted Gaussian, isolation forests (anomalies need fewer random splits to be isolated), one-class SVMs, or distance to the nearest neighbours of an embedding.

### Train and serve must match

The first version of this project scored 0.975 on held-out objects and then, in the pipeline, called 6 of the 12 real poles it clustered vegetation. The training data was single views of objects, at most about a hundred points for a pole. The pipeline served clusters piled up over 25 scans, with two or three times as many points, blurred by localization error. One feature was the point count, which described how the data was collected more than what the object was.

The fix was in `features.dataset`: drop that feature, and generate training views from sparse to piled up, with localization blur added.

> **Pitfall.** A test set drawn the same way as the training set can't see this. Test on data taken from the pipeline that will serve the model.

## Geometry and registration

### Rigid transforms

A pose is a rotation and a translation: SE(2) with (x, y, yaw) on a plane, SE(3) in space. Know how to compose two, invert one, and move points between frames. In 3D, rotations are matrices or quaternions; Euler angles lock up (gimbal lock). Optimizers update rotations with small increments on the tangent space (the Lie algebra) so they stay rotations. Angles wrap: always normalize an angle difference.

### ICP and its relatives

Given point pairs, the best rigid transform has a closed form from an SVD (Kabsch). Without pairs, ICP alternates: take each point's nearest neighbour as its partner, solve, move, repeat.

| Variant | Residual | Use |
|---|---|---|
| Point-to-point | Distance between partners | Simple, slow to converge on surfaces |
| Point-to-plane (or line) | Distance along the target's normal | Faster; lets points slide along surfaces |
| Generalized ICP | Uses the local covariance of both clouds | More robust |
| NDT | Likelihood under Gaussians fitted per grid cell | No correspondences; common for localization |
| Global (FPFH features plus RANSAC) | Matched descriptors | When there is no initial guess |

ICP finds the nearest local minimum, so it needs a good start, outlier rejection, and geometry that actually constrains the answer. A tunnel or a straight road says nothing about how far along you are (degeneracy, or the aperture problem). Detect it from the small eigenvalues of `J^T J` and don't trust that direction.

The pipeline uses point-to-line ICP as a monitor: how far would the accumulated paint have to move to fit the prior map? With accurate localization it is 0.05 m; with GPS and odometry only it is 0.27 m, a warning that change detection can't be trusted.

### Cameras

A pinhole camera maps a 3D point through `u ~ K (R X + t)`: intrinsics K (focal length, centre, plus lens distortion) and extrinsics R, t (where the camera is). The questions that come up:

| Task | Method |
|---|---|
| Map one plane to another, such as road pixels to metres | Homography (4 pairs); inverse perspective mapping. It is wrong on slopes and for anything above the road |
| Camera pose from known 3D points | PnP, with RANSAC |
| A 3D point from two views | Triangulation; poor when the baseline is small |
| Relate two views | Epipolar constraint `x2^T F x1 = 0` |
| Refine cameras and points together | Bundle adjustment (sparse Levenberg-Marquardt) |
| Put LiDAR points on the image | Extrinsic calibration, time synchronization and motion compensation |

Classic vision still shows up: Canny edges, connected components, morphology, distance transforms, optical flow, HOG features, and ORB or SIFT keypoints for visual odometry.

```include
online-mapping/src/staticmap/geometry.py
```

## State estimation

### The Bayes filter

Keep a belief about the state. **Predict**: move it through the motion model, which adds uncertainty. **Update**: weigh it by how well each state explains the measurement, which removes some. It assumes the Markov property: the present state summarizes the past.

### Kalman filters

With linear models and Gaussian noise the belief stays Gaussian, and the Bayes filter is exact:

```
predict   x = F x                      P = F P F^T + Q
update    S = H P H^T + R              K = P H^T S^-1
          x = x + K (z - H x)          P = (I - K H) P
```

K weighs the prediction against the measurement by their uncertainties. Q is how much you distrust the motion model, R the sensor. The **extended** Kalman filter linearizes nonlinear models with Jacobians; the **unscented** one pushes 2n+1 chosen sample points through them instead, with no Jacobians and better accuracy when the curvature is strong. An **error-state** filter estimates the small error around an integrated IMU solution, the usual design for vehicle localization.

**Is it honest?** The normalized innovation squared, `y^T S^-1 y`, should average the dimension of the measurement. Much higher means Q or R is too small. This project's GPS error is correlated in time while the filter treats it as white, so the filter is surer than it should be: on odometry and GPS alone it claims about 0.35 m of position error and the real figure is 0.61 m. Real systems model that bias as part of the state.

### Particle filters

Represent the belief with samples: move them, weight them by the measurement, resample when few carry the weight. It can hold several hypotheses, such as "beside one of these identical poles", until evidence settles it. The cost grows quickly with the state's dimension.

| Filter | Belief | Use when |
|---|---|---|
| Kalman | Gaussian, exact | The models are linear |
| EKF | Gaussian, linearized | Mild nonlinearity: the workhorse |
| UKF | Gaussian, sampled | Strong nonlinearity |
| Particle | Samples | Several hypotheses, low dimensions |
| Factor graph | All states at once | You can revisit the past |

In the drive, each source of information earns its place:

| Estimator | Position RMSE |
|---|---|
| Odometry only | 7.59 m |
| GPS only | 1.24 m |
| EKF on odometry and GPS | 0.59 m |
| EKF with mapped poles and signs too | 0.13 m |
| Pose graph, offline | 0.02 m |

```include
online-mapping/src/staticmap/filters.py
```

**Fusion.** *Early* fusion combines raw data, *late* fusion combines each sensor's results, and *mid* fusion (usual in networks) combines learned features. Two independent Gaussian estimates combine by weighting each by its inverse variance. If they share information, that double counts: covariance intersection is the cautious alternative.

## Offline smoothing with factor graphs

A filter only knows the past. Afterwards, every pose can use the future too. Make each pose a variable and each measurement a **factor** tying one or two of them (odometry ties neighbours, GPS and landmarks tie one), then solve the nonlinear least squares problem `min sum e^T W e` with Gauss-Newton. The matrix is sparse, so real solvers (GTSAM, Ceres, g2o) handle millions of variables.

```include
online-mapping/src/staticmap/posegraph.py
```

- **SLAM** also estimates the landmarks. **Loop closure**, recognizing a place seen before, is what removes accumulated drift, and a false loop closure can wreck the whole solution: use robust kernels.
- **Online versus offline** is the same split as in the job: a vehicle filters in real time, while the map and the training labels are smoothed offline with all the compute and data you like.

## Association and sequences

### Which detection is which

Nearly every tracking or map-matching problem is assignment with three parts:

- **A cost**: distance, overlap, or better the Mahalanobis distance, which measures the miss in standard deviations.
- **Gating**: a pair that costs too much is never made, so new objects and vanished ones stay unmatched.
- **A solver**: greedy is fast and often wrong when things are close. The Hungarian algorithm finds the cheapest total assignment in O(n^3).

When one frame can't decide, **JPDA** updates each track with a probability-weighted mix of detections, and **multiple hypothesis tracking** keeps several assignments alive until later frames choose. **Non-maximum suppression** is the other common step: keep the most confident detection and drop those overlapping it.

### Sequences

A hidden Markov model has hidden states (the lane), observations (the noisy offset), and probabilities of moving between states. **Viterbi** finds the most likely whole sequence by dynamic programming; the forward-backward algorithm gives each step's probability. Map matching, deciding which road a GPS trace follows, is exactly this.

In the drive, taking the nearest lane at each instant gives 15 lane changes where there was one. Viterbi reports one, and is right 98.0% of the time against 94.7%.

A **conditional random field** is the discriminative cousin: it scores label sequences or grids directly from the inputs, and has been used to smooth per-pixel and per-point labels.

```include
online-mapping/src/staticmap/association.py
```

## Building the map

The pipeline puts the pieces together.

```include
online-mapping/src/staticmap/pipeline.py
```

**Lane lines.** In road coordinates a line has a nearly constant d, so clustering works in (s, d) with s shrunk by 20: the 6 m gaps of a dashed line close up, while lines 3.6 m apart stay apart. Each window gets a robust quadratic, and the windows' pieces are joined by assignment. Common representations, from simplest: polylines (simplified with Douglas-Peucker), polynomials per window, splines, and clothoids, whose curvature changes linearly as road design does.

**Markings.** Stop line and crosswalk are told apart by shape, with rules. Rules are fine when the thing has a definition; they are testable and explain themselves.

**Moving objects.** Returns that aren't ground are kept only if their cell is occupied in several scans, which removes the two passing vehicles before anything can cluster them into a wall.

**The missing pole.** A pole at s=132 stands right beside the end of a parked vehicle, and DBSCAN merged the two into one cluster, classified as a vehicle. This is under-segmentation, the classic failure of clustering by distance. Choosing a smaller radius splits sparse objects instead. Better fixes use more than distance: split on height profile, segment in the range image, or let a network label points before clustering.

> **Interview tip.** Walk through a failure like this when asked about a system you built: what you saw, how you traced it to a stage, the options and their costs.

**One seed is one sample.** On seeds 1 to 9 the four lane lines, the stop line, the crosswalk and the work zone are found every time, and the s=132 pole is missed every time. But one seed also reports a false 5 m change, and the number of clusters called vehicles ranges from 1 to 5 where there are 2.

## Change detection and occupancy grids

The truck shouldn't believe one observation over a surveyed map, or a map over weeks of observations. The Bayesian way is to keep the **log odds** of "this has changed", where each observation simply adds:

```
belief += log( P(observation | changed) / P(observation | unchanged) )
```

The prior is low (changes are rare), several agreeing observations are needed to pass the 0.9 threshold, and the belief is clamped so it can turn back. The drive finds the work zone from s=125 to 200 (truly 120 to 200), moved 0.89 m (truly 0.90).

> **Pitfall.** Counting correlated observations as independent. Ten scans from nearly the same place are not ten witnesses: the belief becomes certain far too quickly. Here the paint is pooled over 10 m of driving before it counts once.

An **occupancy grid** applies the same update to every cell of a map: cells a LiDAR ray passes through get evidence of free space, the cell where it ends gets evidence of an obstacle. It gives drivable space without classifying anything. Dempster-Shafer grids additionally separate "unknown" from "conflicting".

> **Key idea.** Before reporting that the world changed, check that you know where you are. A localization error looks exactly like a moved lane line.

## Scoring a map

A map is made of lines, so boxes and overlap don't score it well.

| Metric | Definition | Blind to |
|---|---|---|
| Lateral error (median, 95th percentile) | Offset from the true line | Lines missed or invented |
| Chamfer distance | Mean nearest-point distance, both directions | Point order, and brief large errors |
| Fréchet distance | The shortest leash for two walkers each moving forwards along a line | How often it is bad: it is the worst case |
| Average precision at Chamfer thresholds | A predicted line is a hit if within the threshold of an unclaimed true line | Error below the threshold |
| IoU on a raster | Overlap after drawing both on a grid | Sensitive to line width |
| Topology metrics | Whether lanes connect correctly | Geometry |

Vectorized mapping benchmarks report AP at Chamfer thresholds of 0.5, 1.0 and 1.5 m. This project uses 0.2, 0.5 and 1.0, because a truck lane leaves little room.

The map table of the drive is the lesson of the project: the same mapping code gives a median error of 28 cm, 3 cm or 1 cm depending only on how well the poses are known. Before blaming a perception model for a bad map, check the localization that placed its output.

## From stages to a network

In the classical half every stage is a function whose model you can state: RANSAC assumes a plane, DBSCAN assumes density, a Kalman filter assumes Gaussian noise. A deep model replaces a chain of those with one function fitted to examples. What changes, and what doesn't:

| | Classical pipeline | Learned model |
|---|---|---|
| Where the knowledge lives | In the algorithms: lines are parallel, motion is rigid, noise is Gaussian | In the data, the architecture and the loss |
| What breaks | A stage's assumption: a threshold, a model that doesn't fit | An input unlike the training data |
| How you fix a failure | Change a rule or a parameter | Change the data, the loss or the model, and retrain |
| Cost to run | Small, and it depends on the scene | Large, and the same for every input |
| Evidence it works | A test for each stage | A metric over a dataset, sliced by condition |

What carries over is the simulator, the metrics, the splits and the habit of a baseline. So the deep half starts where an engineer should start: a data generator, a metric and a baseline, and only then a network.

### The scenes

A network needs thousands of different roads, and the drive is one. [scenes.py](#/tech/online-mapping/files/src/staticmap/scenes.py) draws a scene in the truck's own frame (x forward, y left):

- **The road** is a curvature profile (straight, then a transition in which curvature changes linearly, a clothoid, then a curve) integrated into a path. The truck sits at a random lateral position and heading, and lines are offset from the centre line by a lane width of 3.2 to 3.9 m.
- **The paint** is dashed (3 m painted in every 9 m) or solid. Brightness has a per-scene gain of 0.6 to 1.4, as with LiDAR intensity in the classical half. Paint wears away in 4 m stretches, and a vehicle ahead puts a shadow behind it where nothing comes back.
- **The sensor view** is 20,000 returns, denser near the truck, rasterized onto a 96 by 48 grid of 0.5 m cells with three channels: how many returns landed in the cell, and their mean and highest brightness.
- **The prior map** is a fourth channel: the true lines drawn into the same grid, but not exactly. The truck's pose in the map is only known to about 25 cm and 0.7 degrees, which is half a metre at the far end of the view, so the prior is never perfectly aligned. It comes in three kinds: *accurate* (that and nothing more), *stale* (one line has been moved 0.7 to 1.3 m beyond some distance, as by road works) or *none*.

```include
online-mapping/src/staticmap/scenes.py
```

### The classical baseline

The model has to beat something. [baseline.py](#/tech/online-mapping/files/src/staticmap/baseline.py) chains tools from the classical half: take the returns brighter than the median plus 4.5 robust standard deviations (the median absolute deviation barely moves when 1% of the points are paint, and the threshold follows the scene's brightness gain), group them with DBSCAN on `(x / 20, y)` so that a dashed line's gaps are bridged but neighbouring lanes are not, fit each group with RANSAC and then a Huber polynomial of degree 3, and score each line by how far along the view it reaches (full marks at 40 m) and by the share of its points that fit.

```include
online-mapping/src/staticmap/baseline.py
```

> **Interview tip.** Build the baseline first and make it respectable. A weak baseline makes any network look good, and the honest question in the interview is what the network buys you over the thing you could have written in an afternoon.

## Training a network

Everything in the classical half was fitted in closed form or by a few well-behaved iterations. A network is fitted by stochastic gradient descent on a non-convex loss, which is where most of the practical difficulty lives.

**Gradients.** Reverse-mode automatic differentiation records the operations of the forward pass, then walks them backwards applying the chain rule, which gives the gradient of one scalar loss with respect to every parameter for about the cost of two or three forward passes. The price is memory: the activations of the forward pass are kept until the backward pass has used them.

**Initialization.** Each layer should leave the size of the signal, and of the gradient, about as it found it; otherwise both shrink or blow up with depth. The rule is a weight variance of 1/n for n inputs, or 2/n with ReLU, which zeroes half of what it receives. Library defaults are sensible. A bad start shows as a loss that stays at its starting value: for a classifier that is the log of the number of classes.

**Normalization.** Batch normalization uses statistics across the batch, so it behaves differently in training and at inference and misbehaves with tiny or uneven batches. Layer normalization uses the statistics of one token's features and is what transformers use. Group normalization, used in the backbone here, uses groups of channels within one image, so a batch of one means the same as a batch of thirty-two. Transformers are normally built *pre-norm* (normalize, then the attention or feed-forward block, then add to the residual), which trains more stably than normalizing after the addition.

**Optimizers.** SGD with momentum is simple and generalizes well on vision. Adam keeps a running mean of each parameter's gradient and of its square and steps by their ratio, so every parameter gets a step of about the learning rate however steep its direction is. AdamW applies weight decay directly to the weights instead of folding it into the gradient, where Adam's rescaling would weaken it for exactly the parameters with large gradients. It is the default for transformers.

**The learning rate** is the hyperparameter that matters most. In a trial run of the LiDAR-only model for 700 steps, a peak of 2e-3 left it at a clean AP of 0.38 where 1e-3 reached 0.81. Two habits make a transformer tolerant of the choice: a **warmup** (the first updates are tiny, because Adam's estimates of the squared gradient are poor at first and attention starts nearly uniform), then a **cosine decay** to a tenth of the peak, so that the end of training averages out the noise. **Gradient clipping** to a norm of 1 bounds the damage of one odd batch.

**Other tools you will be asked about.** Mixed precision (bfloat16 or float16 arithmetic with float32 master weights, and loss scaling for float16) cuts memory, and often time, on a GPU. Gradient accumulation fakes a larger batch. An exponential moving average of the weights, used in the generative models below, samples better than the last, noisy iterate. Data augmentation is free data: here, flipping a scene left to right (the lateral values change sign) means the model sees left and right turns equally often.

> **Rule of thumb.** Before anything else, try to overfit eight examples. A network that cannot memorize a handful of scenes has a bug (labels not matched to inputs, a missing gradient, a learning rate that is far off), and no amount of data or tuning will fix it. The project's tests do exactly this.

A debugging order that finds most problems: check the loss at initialization against what it should be; overfit one small batch; confirm the labels still match the inputs after augmentation; look at the inputs the model really receives; then train on a small subset and watch train and validation loss separately; compare with the baseline at every step.

> **Pitfall.** Seeds matter more than expected. Training a transformer from scratch can land in noticeably different places from the same settings, so one run is an anecdote. The results below come from seed 0 and the spread over three seeds is reported next to them.

## Convolutions and point clouds

A LiDAR scan is a set of points: unordered, variable in number, and sparse. A network wants fixed-size tensors. How the points are turned into one is the main design choice of a 3D perception model.

| Representation | How | Strength | Weakness |
|---|---|---|---|
| Bird's-eye-view raster (used here) | Count and summarize returns per cell, then a 2D CNN | Fast, simple, a natural frame for maps and planning | Resolution against memory; empty cells cost as much as full ones; loses height unless it is a channel |
| Pillars (PointPillars) | Group points into vertical columns, a small PointNet in each, scatter into a pseudo-image, then a 2D CNN | Fast, no 3D convolution | Coarse vertical structure |
| Voxels with sparse 3D convolution (VoxelNet, SECOND) | Convolve only on occupied voxels | Accurate, keeps geometry | Needs special kernels; harder to export |
| Raw points (PointNet, PointNet++) | A shared MLP on each point, then a symmetric function such as max-pool | Respects the data; no quantization error | No local structure in the plain version; neighbour search is the expensive part |
| Range image | The scan as a 2D image of distance by laser and angle | Reuses image networks; dense | Occlusion and scale change with distance |

Two ideas appear everywhere. First, **permutation invariance**: a function of a set must not depend on the order of its points, which is why PointNet applies the same MLP to each point and then pools with max. Second, **detecting centres rather than boxes**: CenterPoint predicts a heatmap whose peaks are object centres and regresses size and heading there, which avoids anchors.

A convolution slides one small set of weights over the grid, so it is translation-equivariant (a lane line looks the same wherever it is) and uses few parameters. Its receptive field (how much input one output depends on) grows with depth and stride, and a long thin object such as a lane line that crosses the whole view needs either depth or a different mechanism. That is the case for the transformer in the next section.

**From cameras to the same frame.** Camera features have to be moved into the bird's-eye view to fuse with LiDAR or to give maps. Lift-Splat-Shoot predicts a distribution over depth for each pixel, lifts the pixel's feature along its ray weighted by that distribution, and sums ("splats") the result onto the grid. BEVFormer instead starts with grid-shaped queries that attend to the image features of every camera (and to the previous frame's grid, for time) where the camera geometry says they project. BEVFusion keeps a bird's-eye-view feature map per sensor and fuses them by concatenation and convolution, so that each sensor has a branch of its own.

> **Key idea.** The bird's-eye view is where the sensors, the map and the planner can all meet in one coordinate frame, which is why so many perception systems end up there whichever sensor they started from.

## Transformers and attention

Attention lets each element of a sequence (here, a 2 m by 2 m patch of the view, or a query asking about one lane line) gather information from all the others, weighted by relevance:

```
attention(Q, K, V) = softmax(Q K^T / sqrt(d)) V
```

Each token produces a query (what I am looking for), a key (what I offer) and a value (what I send). The score of a pair is the dot product of the query and the key; softmax turns a row of scores into weights; the output is the weighted sum of values. Dividing by the square root of the dimension keeps the scores at a size where softmax is not saturated (its gradient is nearly zero when one score dwarfs the others). **Multi-head** attention does this in several lower-dimensional subspaces in parallel (here four heads of 16 dimensions), so that different heads can attend to different things, and concatenates the results.

- **Self-attention** takes queries, keys and values from the same sequence. **Cross-attention** takes queries from one (the learned lane queries) and keys and values from another (the BEV tokens).
- Attention treats its input as a set, so it knows nothing about order or position until you add it: learned embeddings (used here, since the grid is fixed), sinusoids, or relative and rotary encodings.
- A transformer block is attention, then a small MLP (usually four times wider), each wrapped in a residual connection and a normalization.

**Cost.** Every token attends to every token, so time and memory grow with the square of the number of tokens. The model here reduces the 96 by 48 grid to 24 by 12 = 288 tokens with convolutions first: 288 squared is 83,000 pairs per head, where the full grid would be 4,608 squared = 21 million. Ways around it at scale: windowed or sparse attention, attending only to a few sampled locations (deformable attention), and **FlashAttention**, which computes exactly the same result in tiles so that the full table of scores is never stored.

| | Convolution | Attention |
|---|---|---|
| Sees | A local window; far context needs depth | Everything, from the first layer |
| Built-in assumptions | Locality, translation equivariance | None; position is supplied |
| Data needed | Less | More |
| Cost with size | Linear in cells | Quadratic in tokens |
| Good for | Local texture, edges, thin paint | Long structures, relations between objects, outputs that are sets |

Hybrids are the practical answer: a convolutional backbone for local features and fewer tokens, a transformer for global reasoning. That is the design here, and MapTR and BEVFormer use the same shape.

> **Interview tip.** Be ready to say why the decoder uses cross-attention: each query is a question ("is there a line, and where?") and the BEV tokens are the evidence it reads. The encoder's self-attention lets the evidence talk to itself first, so a faint stretch of paint can borrow from the clear stretch further along the same line.

## Vector maps as set prediction

A planner wants lane lines as polylines, and a scene has an unknown number of them, in no natural order. That is awkward for a network, because a loss needs output *i* to be compared with target *i*. There are three ways out.

| Approach | How | Cost |
|---|---|---|
| Predict a raster, then post-process (HDMapNet) | Segment the lane pixels, embed each so pixels of one line are close, cluster, and vectorize | Simple to train; the post-processing is heuristic and sits outside the loss |
| Generate each polyline as a sequence (VectorMapNet) | Predict keypoints, then the points of each line one at a time | Imposes an order and is slow |
| Predict a fixed-size set and match it to the truth (DETR, MapTR) | N learned queries each give a line, a one-to-one assignment pairs them with the true lines, and the loss is taken on the pairs | The matching is a discrete step inside the training loop |

The third is the one the model here uses, and it is the reason the Hungarian algorithm is on the practice list of an online-mapping interview.

### The model

[vectormap.py](#/tech/online-mapping/files/src/staticmap/deep/vectormap.py) is a small version of the DETR and MapTR design, about 270,000 parameters:

1. **Backbone.** Four convolution blocks (GroupNorm and ReLU) shrink the 96 by 48 raster to 24 by 12 tokens of 64 features each. A learned position embedding is added, because attention can't tell the tokens apart otherwise.
2. **Encoder.** One transformer layer lets the tokens exchange information, so evidence for a line at 40 m can be supported by what the model sees at 10 m.
3. **Queries.** Eight learned vectors, one per candidate line. There are more queries than the most lines a scene has (five), so that every line has a query and the spare ones can say "nothing here".
4. **Decoder.** Two transformer layers. In each, the queries first attend to each other (so two queries don't both claim the same line) and then to the tokens (to find the evidence for theirs).
5. **Heads.** Each query becomes three class logits (solid, dashed, no line) and ten lateral positions at fixed distances ahead. The lines of a highway are functions of the distance, so the model predicts only the lateral value at ten stations; MapTR predicts free points, which general roads need, and has to handle the fact that a polyline read from either end is the same line. That is the permutation-equivalent loss: take the smaller of the losses for the two orders. It is an exercise below.

```include
online-mapping/src/staticmap/deep/vectormap.py
```

### The loss

Each query answers for at most one line, and the model has not been told which. So for each scene the loss first finds the best pairing, then trains on it.

- **The matching cost** of giving a true line to a query is how unlikely the query thought the right class was, plus half the mean distance in metres between their points. This is a table of queries by true lines, and the assignment with the least total cost comes from the `hungarian` function written in the classical half. It runs on the CPU and is a constant to the optimizer: the matching has no gradient, and the loss flows through the matched pairs.
- **Matched queries** are trained on their line's class (cross-entropy) and shape (L1, so one badly placed point doesn't dominate).
- **Unmatched queries** are trained on "no line". That is the easy answer, and on an average scene half the queries (four of eight) get it, so at full weight it dominates the loss and pushes the model to say it too readily. Its weight is 0.2.
- **Every decoder layer** is trained, not only the last (deep supervision), which gives the early layers a direct signal.

There is no non-maximum suppression. A duplicate is punished by the loss itself: if two queries sit on one line only one is matched, and the other is trained to say "no line".

The score of a predicted line is the probability that it isn't "no line". The metric is **line AP**: going from the most confident line down, each is a hit if it is within the threshold (Chamfer distance) of a true line nobody has claimed; precision is accumulated over all scenes pooled together, so a confident wrong line in one scene costs the right lines in every other. The tables average the AP over thresholds of 0.5, 1.0 and 1.5 m, as MapTR does, and then show 0.5 m alone, which is the one that a line a metre off fails.

### Vector-map results

`staticmap vectormap` trains the three models below for 1,200 steps on 3,000 scenes and scores them and two baselines on four conditions of 300 scenes each, none of them seen in training. "Worn paint, trucks" is half the paint worn away and two vehicles hiding the road. "Stale prior" is a clean scene whose prior map has one line moved.

```
line AP, averaged over 0.5, 1.0 and 1.5 m (1.0 is perfect)

                                                           clean  worn paint, trucks         stale prior        worn + stale
Classical pipeline                                         0.807               0.269               0.827               0.293
Copy the prior map                                         0.860               0.881               0.792               0.792
LiDAR only                                                 0.983               0.724               0.980               0.750
LiDAR + prior                                              0.987               0.958               0.985               0.936
LiDAR + prior, good priors only                            0.987               0.950               0.974               0.910

line AP at 0.5 m alone

                                                           clean  worn paint, trucks         stale prior        worn + stale
Classical pipeline                                         0.781               0.216               0.803               0.222
Copy the prior map                                         0.600               0.648               0.492               0.473
LiDAR only                                                 0.951               0.391               0.942               0.447
LiDAR + prior                                              0.967               0.889               0.964               0.825
LiDAR + prior, good priors only                            0.966               0.872               0.933               0.747
```

What the tables say, in order:

- **On a clean scene the network is far ahead of the classical pipeline** (0.98 against 0.81). The pipeline fits each line alone and extrapolates what it sees only in part; the network has seen thousands of roads and has learned what lane lines look like together.
- **When the evidence goes, the network degrades more slowly.** With worn paint and trucks the pipeline drops to 0.27 and the LiDAR-only model to 0.72, and at the strict 0.5 m threshold to 0.22 and 0.39. Neither is good, and the difference is real.
- **The prior alone is good and not good enough; combined, it is much better than either.** Copying it scores 0.86 on clean scenes and 0.88 with worn paint, better than any method that uses only the LiDAR there, but 0.60 at 0.5 m: even an accurate map is off by up to half a metre, because the truck's own pose in it isn't known better than that, and it is wrong where road works moved a line (0.79). Fed to the network as a fourth channel, it brings the worn-paint case from 0.72 to 0.96, and makes almost no difference on a clean scene (0.987 against 0.983), where the sensor already sees everything. Its answer is better than either input alone, so it is using both: plausibly lining the map up with the paint where it can see paint, and relying on the map's shape where it can't.

> **Key idea.** The value of a second source of information shows up in the conditions where the first one fails. An average over easy scenes would have said "the prior doesn't help".

### Seed to seed: the vector-map models

Seed 0 is the table above. `--seed 1` and `--seed 2` change the training scenes, the test scenes and the initial weights, and give new tables. The differences between rows, one value per seed (0, 1, 2), are the quantity that matters:

| Difference in line AP, seeds 0 / 1 / 2 | clean | worn paint, trucks | stale prior | worn + stale |
|---|---|---|---|---|
| LiDAR only, minus the classical pipeline | +0.18 / +0.18 / +0.12 | +0.46 / +0.47 / +0.40 | +0.15 / +0.16 / +0.15 | +0.46 / +0.40 / +0.37 |
| LiDAR + prior, minus LiDAR only | +0.00 / +0.01 / +0.04 | +0.23 / +0.23 / +0.26 | +0.01 / +0.01 / +0.02 | +0.19 / +0.22 / +0.28 |
| LiDAR + prior, minus good priors only | 0.00 / -0.02 / 0.00 | +0.01 / -0.02 / -0.02 | +0.01 / 0.00 / +0.01 | +0.03 / -0.02 / +0.01 |
| the same, at 0.5 m alone | 0.00 / -0.05 / 0.00 | +0.02 / -0.05 / -0.06 | +0.03 / +0.01 / +0.02 | +0.08 / -0.04 / 0.00 |

- **The large gaps are not seed noise.** The network beats the classical pipeline by 0.12 to 0.18 on clean scenes and by 0.37 to 0.47 where evidence is missing, in every seed. The prior adds 0.19 to 0.28 where paint is worn or hidden, in every seed.
- **The small gaps are within seed noise.** The prior adds 0 to 0.04 on clean scenes. The last two rows, the ones that test the prior-map shortcut in the next section, change sign from seed to seed.
- **A single cell moves a lot.** LiDAR only on worn + stale scored 0.75, 0.67 and 0.65. Read the absolute numbers to one decimal place and trust the differences that repeat.

### What this doesn't show

The scenes are drawn from the same simulator in training and testing, so nothing here measures how the model would handle a road that its authors did not think of; that is a different (and the hardest) question, and the next sections come back to it. The model is also small and trained for a minute. A real one sees images as well, has far more data and is judged on far more conditions.

## Fusing a prior map

A prior map is the most informative input a mapping system has and the most dangerous one. It is nearly always right, which is exactly why a network trained on data where it is nearly always right can learn to *copy it*: it has little reason to look at the paint, until the day the paint and the map disagree.

That is what the last row of the tables tests. "Good priors only" is the same architecture trained on the same scenes, but with the prior replaced by an accurate one (still with the pose error) in every training scene. The "LiDAR + prior" model saw a mix: 50% accurate, 25% stale and 25% missing, drawn at random per scene.

In this simulator, the shortcut is **not demonstrated**. I expected that the "LiDAR + prior" model would beat "good priors only" on the stale columns, and most clearly at the strict 0.5 m threshold. The last two rows of the seed table are the answer:

- **Stale prior** (clean paint, one line moved): ahead at 0.5 m in all three seeds, by +0.03, +0.01 and +0.02, and by 0.01 or less on the mean AP. That is the direction predicted, and about the size of the noise elsewhere in the table.
- **Worn + stale** (the case where the model most needs to know): +0.08, -0.04 and 0.00 at 0.5 m. No effect.

Two reasons I would offer, neither tested here. With the paint visible, both models can see where the line moved, and the sensor evidence is strong enough to outvote a prior that is a metre away. Where the paint is gone, nothing in either model's input says the line has moved, so both repeat the map, however they were trained. A test that separates the two needs partial evidence, such as the paint visible for only a short stretch of the moved line (an exercise).

The result is worth having for what it is. A plausible failure mode was predicted, checked on a stale slice with three seeds, and not found in this setup; that's a different statement from "it can't happen", and the check is cheap enough (a column in a table) to run on every model that takes a prior. What does hold in every seed is the value of the prior itself: +0.19 to +0.28 in line AP where the paint is worn or hidden.

How to build in a prior map without it becoming a shortcut:

| Practice | Why |
|---|---|
| Train with a realistic mix of accurate, outdated and missing priors | The model has to learn when to trust it. The share of stale priors in training is a decision about risk, not a detail |
| Drop the prior channel at random during training (a dropout on the whole input) | The model keeps a working LiDAR-only path, which is also the fallback when the map is unavailable |
| Perturb the prior's alignment (pose error) in training, as the scenes do | The alignment at runtime is never exact, so the model must register the map to what it sees |
| Evaluate on a stale-prior slice, and report it next to the average | A slice is where the shortcut shows up; an average over accurate priors hides it |
| Keep a LiDAR-only model or the classical pipeline running as a cross-check | When the fused output disagrees with it, something is wrong with the map or the model |
| Do not use the network's output to update the map without confirmation | A model that copies the map confirms it: the error feeds back into the thing it trusted |

> **Pitfall.** A prior map is also a label leak in disguise: if the training labels were made by an offline system that used the same map, the model can score well by reproducing the map. Check where the labels come from before trusting a prior-fused number.

## Diffusion and flow matching

A network that regresses the road ahead with a squared error learns the *average* of the roads that could follow. When the futures fall into a few distinct groups (a lane that continues, a lane that exits, a lane that merges) the average is a road between them that nobody could drive. A **generative model** learns the distribution instead, and returns a different plausible road each time it is asked. Two families dominate: diffusion and flow matching. They are close relatives.

### Diffusion

Take a clean sample `x0` (here, the road ahead) and add noise in `T` small steps until nothing of it is left. The forward process has a closed form, so any noise level can be reached in one step:

```
x_k = sqrt(abar_k) * x_0 + sqrt(1 - abar_k) * eps        eps ~ N(0, I)
```

`abar_k` is how much of the signal is left after `k` steps, falling from 1 to nearly 0 along a schedule (a cosine here, which keeps some signal until late, where a linear schedule with few steps destroys it too soon). **Training** is a regression: pick a random level `k`, noise a training road to it, and ask a network to predict the noise `eps` that was added, from the noisy road, the level and the *context* (the lines that were seen). The loss is the squared error. Predicting the noise is the same as predicting the direction back towards the data (the score).

**Sampling** starts from pure noise and removes it step by step. The original DDPM sampler takes all `T` steps and adds a little fresh noise at each. **DDIM** removes the fresh noise, so the process is deterministic (the same starting noise always gives the same road), and that lets it take big strides and skip most of the steps; the code below uses 5 to 100 evaluations of the network instead of a fixed 100. Each network evaluation is the unit of cost (NFE, number of function evaluations). Better solvers and distilling a many-step model into a few-step student (progressive distillation, consistency models) cut it further.

- **Conditioning** here is concatenation: the context vector goes into the network with the noisy road. Images and text use cross-attention instead.
- **Classifier-free guidance** trains the network with the context dropped at random (so it also learns the unconditional distribution) and, when sampling, extrapolates away from it: `eps = eps(x, none) + w * (eps(x, context) - eps(x, none))`. A weight above 1 makes samples follow the context more closely and vary less. It buys fidelity at the price of diversity, and on a mapping task diversity is the thing you want to measure.
- **Latent diffusion** diffuses in the compressed space of an autoencoder, which is what makes high-resolution images affordable.
- The network can predict the noise, the clean sample, or a mix of the two (v-prediction). They are equivalent in theory and differ in how well they train at different noise levels.

### Flow matching

Instead of a noising process with a schedule, draw a straight line from a noise sample `x0` to a data sample `x1`, and ask the network for the velocity along it:

```
x_t = (1 - t) * x_0 + t * x_1        velocity = x_1 - x_0        loss = || v(x_t, t, context) - (x_1 - x_0) ||^2
```

**Sampling** integrates `dx/dt = v(x, t)` from `t = 0` (noise) to `t = 1` (a road), with Euler steps or any ODE solver. There is no schedule to design and the loss is one line. This straight-line version is the *rectified flow*. The network is trained on one line per noise-and-data pair, but at any point many such lines cross, so the velocity it must learn is their average, which is curved, and a single large step cuts the corner. More steps follow the curve more faithfully. Retraining on the model's own pairs ("reflow") straightens the paths, so fewer steps are needed.

| | Diffusion (DDPM, DDIM) | Flow matching |
|---|---|---|
| The network predicts | The noise (or the clean sample, or v) | The velocity from noise to data |
| Design choices | Noise schedule, parameterization, loss weighting | The path (a straight line is the default) |
| Sampling | A reverse process, stochastic or deterministic | An ODE, deterministic |
| Steps | Tens, down to a few with distillation or a good solver | Similar; a few if the paths are straight |
| In practice | Mature, widely tuned | Simpler to write down; used by several recent image generators |

### The code

[generative.py](#/tech/online-mapping/files/src/staticmap/deep/generative.py) has both. The network is shared: an MLP of four hidden layers of 256 units (224,000 parameters) that takes the noisy road, the context and a sine and a cosine of the time at each of sixteen frequencies, and returns a vector the size of the road. Training is 12,000 steps of AdamW on 50,000 random three-lane roads, with a cosine learning-rate decay and an exponential moving average of the weights. The task: given the four lane lines at six distances from 4 to 24 m, produce the six distances from 28 to 48 m. Roads are expressed as offsets from the last seen point of each line.

```include
online-mapping/src/staticmap/deep/generative.py
```

The task and the classical forecasters are in [roadahead.py](#/tech/online-mapping/files/src/staticmap/roadahead.py). The polynomial is fitted to what was seen and extended; to give it an uncertainty, which a point forecast needs before it can be compared, its spread is the standard deviation of its own errors on a separate set of roads, by line and by distance. The Gaussian process fits a straight line to the seen part and a GP to what is left, so that it doesn't drift back to the mean beyond the data; its length scale and signal size are chosen on the validation set.

```include
online-mapping/src/staticmap/roadahead.py
```

### How to score a forecast that is a distribution

RMSE of one answer ignores what makes the model generative. Three numbers, computed from 64 samples per road:

- **RMSE of the sample mean**: how good the centre is.
- **CRPS** (continuous ranked probability score): the integral of the squared distance between the forecast's cumulative distribution and a step at the true value. It is in metres, it is lowest for a forecast that is both sharp and right, and for a single-valued forecast it is just the absolute error. It can be computed from samples, so it compares a diffusion model with a Gaussian process on equal terms.
- **Coverage and width of the 90% interval**: how often the truth fell inside the 5th to 95th percentile of the samples (ideally 0.90) and how wide the interval was. A narrow interval with low coverage is overconfident; a wide one with full coverage is cautious and not very useful.

### Road-ahead results

`staticmap generate` trains one model of each kind (about 35 seconds each) and scores everything on 500 new roads, once like the training roads and once with 2.5 times their curvature, which the models never saw.

```
completing the road from 28 to 48 m, given the lines seen out to 24 m (metres)

                                                  like training                       2.5x sharper curves
                                        rmse   CRPS  90% cover  width    rmse   CRPS  90% cover  width
Polynomial + error spread             0.401  0.165      0.88   0.97   0.996  0.410      0.68   0.97
Gaussian process                      0.497  0.240      0.75   0.88   1.402  0.728      0.44   0.88
Diffusion (DDIM), 5 steps             0.376  0.158      0.85   0.89   0.939  0.414      0.63   0.83
Diffusion (DDIM), 20 steps            0.349  0.149      0.88   0.87   0.976  0.450      0.56   0.80
Diffusion (DDIM), 100 steps           0.349  0.149      0.90   0.91   0.986  0.456      0.56   0.84
Flow matching (Euler), 1 step         0.349  0.166      0.92   1.22   0.990  0.430      0.79   1.47
Flow matching (Euler), 4 steps        0.345  0.147      0.81   0.58   0.947  0.417      0.57   0.66
Flow matching (Euler), 16 steps       0.345  0.145      0.87   0.77   0.940  0.406      0.61   0.83
Flow matching (Euler), 64 steps       0.345  0.145      0.89   0.83   0.935  0.401      0.63   0.89
```

- **On roads like the training roads the generative models win, modestly.** With enough steps (20 for diffusion, 4 for flow) the RMSE is 0.345 to 0.349 against 0.401 for the polynomial, 13 to 14% lower, and the CRPS 0.145 to 0.149 against 0.165, 10 to 12% lower. The Gaussian process is worst: all it knows is smoothness.
- **The modest margin is the honest result.** Roads here have no branches, so the future given the past is close to one cloud, and a polynomial with a fitted error is a hard baseline. The case for a generative model is a future with distinct possibilities, which this simulator doesn't have (an exercise adds them). Report this kind of result as it came out.
- **Steps matter for the spread, not the mean.** The RMSE of the mean is 0.345 to 0.349 for every flow step count, so a mean-only metric would say that steps don't matter. The width and coverage say otherwise. With one Euler step the flow is an average of its paths: if the network were perfect, every noise draw would land on the same point, the conditional mean, and the spread left over (width 1.22) is the network's imperfect cancellation of the noise, not uncertainty. With four steps the intervals are too narrow (coverage 0.81). By 64 they approach the honest 0.89. Diffusion needs fewer: 20 steps and 100 give the same RMSE and CRPS, with coverage 0.88 against 0.90.
- **Beyond the training distribution everything breaks, and the models say nothing about it.** On roads curving 2.5 times as sharply as any in training, every method's RMSE grows two and a half to three times, to about 1 m (1.4 for the Gaussian process), and the 90% intervals cover between 44% and 79% of the truth, mostly 56% to 68%. The generative models' CRPS is no longer clearly better than the polynomial's (0.40 to 0.46 against 0.41), and their intervals barely change width (0.80 to 0.89 m on the sharper roads, 0.77 to 0.91 m on ordinary ones, for diffusion with 20 steps or more and flow with 16 or more). A sample from a trained generative model is a plausible road *of the kind it was trained on*. Plausible and wrong is the dangerous combination.

> **Pitfall.** The distribution of a generative model is the distribution of its training data, not an estimate of what it doesn't know. A forecast that looks calibrated on held-out data from the same source can be badly overconfident on a case from outside it. Evaluate on slices that you know the training data lacked, and monitor the input as well as the output.

### Seed to seed: the road-ahead models

Seed 0 is the table above; seeds 1 and 2 give new training roads, new test roads and new initial weights. What repeated:

- **The ranking on roads like the training roads.** CRPS was 0.139 to 0.149 for diffusion at 20 steps and 0.131 to 0.145 for flow at 16, against 0.150 to 0.165 for the polynomial and 0.216 to 0.240 for the Gaussian process. The margin over the polynomial was 0.011 to 0.021 for diffusion and 0.019 to 0.024 for flow, and the sign never changed. The RMSE ranking was the same.
- **The step pattern.** One Euler step: interval width 1.22 to 1.25 m. Four steps: 0.58 to 0.59 m and coverage 0.81 to 0.85. Sixty-four steps: coverage 0.89 to 0.90.
- **Beyond the training curvature, no consistent winner.** CRPS on the sharper roads was 0.398 to 0.440 for flow at 64 steps and 0.439 to 0.456 for diffusion at 20, against 0.410 to 0.462 for the polynomial. Per seed, flow was ahead of the polynomial by 0.009 to 0.022; diffusion was behind it by 0.040 and 0.025 in two seeds and ahead by 0.006 in the third. Coverage of the 90% intervals was 0.52 to 0.63 for the generative models and 0.62 to 0.68 for the polynomial.

### Where this is used, and where it is risky

In driving, diffusion and flow models are used to predict how other road users will move (several futures, not one), to produce plans (sampling trajectories and picking one by a cost), to complete maps beyond sensor range, to generate rare scenes for simulation and augmentation, and to denoise occupancy and sensor data. They are attractive where the answer is a set of possibilities.

Their hazards are the reverse of their appeal. They always return something that looks fine: a hallucinated lane line is as crisp as a real one, and a hallucinated lane is more dangerous than a gap, because a gap is visibly unknown. Defences: condition strongly on measured evidence and check that samples agree with it; use the spread over samples (or over an ensemble) as a signal and test that it tracks error; keep the generative output a *proposal* that a verifier scores against the sensors and the rules of the road; cap its authority (the map can be completed in a place where nothing safety-critical depends on it); and keep the check made of something that doesn't share its blind spots.

## Training and evaluating for the real world

A model that scores well on a benchmark has passed the easiest test. The work in a job like this is mostly what surrounds the model.

### Where the labels come from

Hand-labelling lane lines in 3D does not scale, so labels are usually made by the offline system: accumulate the scans of a whole drive with smoothed poses (the pose graph from the classical half), fit the map there with all the time and compute it wants, and use that as the target for a network that has to produce the same thing live, from one moment of sensing. The labels are better than the network's input because they use the future, which is what makes this useful.

Two things follow. The model can't be better than its labels, so label error is a ceiling that has to be measured (a human audit of a sample). And the labels are wrong in structured ways (where the offline pipeline fails, so does the target), so the places where the model and the labels disagree are as likely to be label errors as model errors. Look at them before training on them.

### The long tail

Most of the road is easy. The cases that decide whether the system is safe are rare: road works that move a lane, paint that was never repainted after resurfacing, glare, snow, a truck that hides the line you need. Random sampling of logs under-represents them. The usual loop:

1. Run the current model over logs and collect where it is uncertain, where it disagrees with the prior map or with the classical pipeline, and where the output flickers from frame to frame.
2. Label or auto-label those, check the labels, add them to training.
3. Measure on a fixed test set that is sliced by condition, and watch the slices, not the average.

### Slices, not averages

The result tables above have four columns because the average would hide the finding. The same model has a clean AP above 0.95 and, with worn paint and two trucks, one near 0.7. A single number says "good" for both. Decide the slices before you look (lighting, weather, range, road type, construction, occlusion, whether the prior is stale), keep enough examples in each for an interval to mean something, and report the worst slice next to the mean.

> **Rule of thumb.** If you can't say which slice a number came from, you can't say what it means. Make the simulator or the log tool produce slice labels for free.

### Is the difference real?

Training is random, so two runs of the same code give two different models. Before believing that one approach beats another by 0.02: compare on the same test scenes (a paired comparison, so scene difficulty cancels), train with more than one seed and look at the spread, and ask whether the difference is bigger than the spread. The tables on this page give seed 0 and, next to it, how far two other seeds moved. Where a gap is smaller than that, treat it as a tie.

### Uncertainty and out-of-distribution inputs

The confidence a network reports is not a probability until it has been checked. The calibration tools of the classical half carry over: reliability curves, expected calibration error, temperature scaling on a validation set. Beyond that:

| Technique | What it does | Cost |
|---|---|---|
| Deep ensemble | Train several models from different seeds; their disagreement estimates what the data left undetermined | Several times the compute at training and inference |
| Monte Carlo dropout | Keep dropout on at inference and sample | Several forward passes; a rougher estimate |
| Predicting a variance | A head outputs a mean and a variance, trained with a Gaussian likelihood | Cheap; captures noise in the data, not the model's ignorance |
| Distance in feature space | How far the input's embedding is from the training embeddings | Cheap; needs a good embedding |
| Cross-checks | Agreement with the classical pipeline, the prior map, plausibility rules | Cheap, and fails differently from the network |

None of these can tell the network about a situation that its training never touched. That is why the last row matters: a watchdog made of other methods does not share the network's blind spots.

### Open loop and closed loop

An **open-loop** (offline) evaluation replays a log and scores the model's output against the labels, as the tables here do. It is cheap and repeatable, and it leaves out the thing that matters most: in the vehicle the model's output changes what happens next. A **closed-loop** evaluation runs the model inside a simulator that responds to it, so small errors can compound. A model can improve open-loop AP and make the vehicle behave worse, for example by being right on average and jittery from frame to frame. **Shadow mode** is the bridge: the new model runs in the vehicle, its output is logged and compared with the production system's, and it controls nothing.

### The applied-research workflow

The posting for a job like this asks for work from conception to publication or productization. In practice it is a loop, and each step has an artifact:

1. **Define success** before building: the metric, the slices, the latency and compute budget, and the number to beat (the baseline).
2. **Reproduce** the baseline, including its seed variance, so that you know what noise looks like.
3. **Change one thing at a time** (data, loss, architecture, schedule), with several seeds and an ablation table.
4. **Do error analysis**: look at the worst scenes of every slice and sort the failures into causes. This is where the next experiment comes from.
5. **Find the limits**: sweep a condition (paint wear, occlusion, curvature) until the model breaks and report where. Knowing where a system stops working is a deliverable, and the scene generator was built so that these sweeps are a loop over one argument.
6. **Productize**: a reproducible training pipeline, regression tests and golden outputs, a model card (what it was trained on, the slices, known failures), a rollout plan with a way back.

## Real time and safety

Python is where these methods are prototyped and evaluated; on the vehicle they usually run in C++.

| Python here | Usual C++ library |
|---|---|
| NumPy linear algebra | Eigen |
| Geometry, RANSAC, clustering on point clouds | PCL |
| Camera models, homography, PnP | OpenCV |
| Pose graphs and nonlinear least squares | Ceres, GTSAM, g2o |
| Exported models | ONNX Runtime, TensorRT, LibTorch |

| Concern | What to do |
|---|---|
| Latency | Budget each stage and measure the 99th percentile, not the mean |
| Nearest neighbours | k-d trees or voxel hashing instead of brute force |
| Unbounded work | Cap iterations (RANSAC, ICP, EM) and input size |
| Determinism | Seed random samplers so a failure can be replayed |
| Allocation | Preallocate; avoid it in the loop |
| Failure | Every stage reports when it has no answer, and something downstream handles that |
| Silent errors | Independent monitors: residuals, gating rates, agreement with the prior |
| Regressions | Replay recorded drives and compare metrics on every change |

## Running a network on a vehicle

A model is one number about accuracy and several about cost. [deploy.py](#/tech/online-mapping/files/src/staticmap/deep/deploy.py) measures the cost ones for the LiDAR-plus-prior model, one scene at a time (the real-time case) on one CPU thread:

```
  271,005 parameters, 118 MFLOPs per scene
  eager    median 2.0 ms, 99th percentile 2.4 ms
  exported median 2.4 ms, 99th percentile 2.8 ms
  the exported graph differs from the original by at most 3e-06
```

```include
online-mapping/src/staticmap/deep/deploy.py
```

What those numbers say, and what they don't:

- **Parameters** set the memory and the size of the file; **FLOPs** (counted here by PyTorch, with a multiply-add as two) estimate the arithmetic. Neither predicts latency by itself: a model with few FLOPs and many small, sequential operations can be slower than one with more arithmetic in big matrix products.
- **The median is the typical frame; the 99th percentile is the one you size for.** A system running at 10 Hz sees a 1-in-100 frame every ten seconds. The percentile is itself noisy: the same code gave 2.7 ms in one run and 2.4 ms in another, so measure many frames and quote the slowest tail you can resolve.
- **Exporting is about portability, not speed.** The exported graph is a standalone program with no Python class behind it, the thing a C++ runtime loads. Here it is not faster (2.4 ms against 2.0), because it runs the same operations on the same CPU. The speed comes from the runtime it is handed to, which can fuse operations, plan memory and use lower precision.
- **The check that matters is the last line.** The exported graph and the original agree to 3e-06, which is rounding error. If a number like that were 0.1, the export would have changed the model, and every evaluation you did would be about a different model.
- **None of this is the vehicle.** A laptop CPU and Python are not an automotive computer. On the real hardware, the camera and LiDAR pre-processing, the post-processing and the transfers between devices often cost more than the network, and the first frames and thermal throttling cost more than a warmed-up average.

### Making it smaller and faster

| Technique | How | What to watch |
|---|---|---|
| Lower precision | float16 or bfloat16 for most layers is nearly free. int8 needs ranges for every activation, found on a calibration set (post-training quantization), or simulated rounding during training (quantization-aware training) | Accuracy on every slice, not the average. Softmax, normalization and regression heads are the sensitive parts. On a small model int8 can even be slower, because converting between formats costs more than the smaller multiplies save |
| Pruning | Remove weights (unstructured) or whole channels and heads (structured) | Unstructured sparsity rarely speeds up real hardware; structured does |
| Distillation | Train a small student on the outputs of a large teacher, which carry more information than hard labels | The student inherits the teacher's mistakes. An offline model that sees the future is a natural teacher for an online one |
| A cheaper design | Fewer tokens or a coarser grid, sparse or deformable attention, reusing features from the previous frame | Every one of them changes accuracy on thin, far-away structure first |
| A compiler or runtime | Operator fusion, memory planning, kernel tuning (TensorRT, ONNX Runtime, others) | Needs the exact operators the model uses; engines are built for one device |

### Getting it out of Python

The route is to export the model to a portable format and run it with a runtime written for the target: ONNX (or an equivalent graph) into ONNX Runtime or TensorRT, or LibTorch from C++. In the PyTorch version used here, `torch.jit.trace` is gone and `torch.export` is the supported way to capture a graph, which is a reminder that the tooling changes faster than the models do.

The usual problems are:

- **Operator support.** Standard layers export; custom ones (deformable attention, sparse convolution, a hand-written matching step) need a custom kernel or a rewrite in supported operations. Check this at the design stage; a model that cannot be exported is not a result.
- **Numerics.** Float arithmetic isn't associative, so a different order of the same additions gives slightly different results, and half precision gives larger differences. Compare outputs on a fixed set of inputs against a tolerance, not for equality, and do it for every slice you evaluate on.
- **Dynamic shapes** (a variable number of points, cameras or lines) are harder for compilers than fixed ones. Pad to a fixed size where you can.
- **Determinism.** Some GPU kernels give a different answer on each run. A failure that can't be replayed can't be debugged, so decide which parts must be deterministic and seed and test them.

### The safety argument

For a classical estimator the argument can go through the code: here is the filter, here is its covariance, here is the gate. For a network it can't, and the engineering around it makes the argument instead.

- **Two standards, two kinds of hazard.** ISO 26262 (functional safety) is about hazards from faults in electrical and electronic systems. ISO 21448 (SOTIF, safety of the intended functionality) is about hazards when nothing has failed and the design is not good enough: a faded lane that the network reads confidently as a different lane is a SOTIF problem. Perception models live in the second category. A safety case adds a statement of the operating domain, evidence about the performance in it (by slice), the monitors and fallbacks, and the process.
- **Monitors.** Cheap, independent checks of the output: lanes should be 2.5 to 4.5 m wide and roughly parallel, curvature should be physical, the output shouldn't jump between frames, it should agree with the prior map and with the classical pipeline to within what they can disagree by, and the input should look like the training data. A monitor has to be simpler than what it watches, and has to fail differently.
- **Fallbacks.** When a monitor trips, something has to happen: use the previous good map with a growing uncertainty, switch to the classical pipeline, slow down, hand over. Every fallback has to be tested as much as the model, because it runs rarely and so is the part nobody has exercised.
- **Releases.** Version the model, the training data, the code and the configuration together; run a new model in shadow mode first; roll it out in stages; keep the way back. Log what the model and the monitors saw, so a failure can be replayed.

> **Interview tip.** Asked "is the model good enough to ship?", don't answer with its accuracy. Answer with the slices and the worst of them, the tail latency on the target hardware, the exported model's agreement with the reference, what the monitors do and what happens when they trip, and how you would find out in shadow mode that you were wrong.

## Tests

The tests use the libraries you'd use in production as referees. Exact algorithms (naive Bayes, DBSCAN, the Hungarian algorithm, the Gaussian process) must give the same answers; ones with randomness or their own solvers must be as good. Jacobians are checked against finite differences.

```include
online-mapping/tests/test_models.py
```

```include
online-mapping/tests/test_estimation.py
```

The deep half is tested differently, because a network has no exact answer to compare with. The tests check what must be true whatever the weights are: the loss is the same if the queries are shuffled, the matching finds the query that already holds a line, a flipped scene is a valid scene, an exported graph agrees with the model, a flow that learned nothing returns its noise, and a model can memorize eight scenes. They skip themselves if PyTorch isn't installed.

```include
online-mapping/tests/test_deep.py
```

| File | Covers |
|---|---|
| [test_robust.py](#/tech/online-mapping/files/tests/test_robust.py) | RANSAC's iteration formula and outlier tolerance, Huber, ridge, plane, Hough, Gaussian process |
| [test_cluster.py](#/tech/online-mapping/files/tests/test_cluster.py) | DBSCAN, k-means, a mixture with a 3% component, voxels |
| [test_geometry.py](#/tech/online-mapping/files/tests/test_geometry.py) | Kabsch, ICP with outliers, the aperture problem, homography, road coordinates |
| [test_metrics.py](#/tech/online-mapping/files/tests/test_metrics.py) | AP, ROC AUC, calibration, group splits, Chamfer against Fréchet |
| [test_pipeline.py](#/tech/online-mapping/files/tests/test_pipeline.py) | Each stage of the drive, judged against the truth |
| [test_scenes.py](#/tech/online-mapping/files/tests/test_scenes.py) | Scenes are reproducible and shaped as documented, lines are ordered and a lane wide, wear and trucks remove paint, the three kinds of prior, the classical baseline on clean scenes |
| [test_roadahead.py](#/tech/online-mapping/files/tests/test_roadahead.py) | A polynomial continues a polynomial exactly, a Gaussian process is less sure further from its data, an interval from draws holds its stated share, CRPS rewards an honest spread |

> **Rule of thumb.** Test an estimator on data generated from known parameters and check that it recovers them. It catches sign errors and wrong Jacobians that real data hides.

> **Rule of thumb.** Test a network by its invariants, and have a test that overfits a tiny batch. If the loss isn't unchanged when you shuffle the queries, or the network can't memorize eight examples, the training code has a bug, and no accuracy number will find it.

## Best practices checklist

- Start with the simplest baseline and keep it as the number to beat.
- Split by whatever makes rows alike: object, drive, place, time.
- Fit every preprocessing step on training data only.
- Choose metrics from the cost of each mistake, and report an interval.
- Read the confusion matrix and look at individual failures.
- Calibrate any probability something else will use.
- Make training features the same way serving makes them.
- Expect outliers: gate, use robust losses or RANSAC, and check the fitted model is plausible.
- Carry uncertainty with estimates, and check it against the errors you see.
- Know what your data can't observe.
- Seed randomness and replay recorded data on every change.
- Build the data generator, the metric and a respectable baseline before the network, and keep the baseline as the number to beat.
- Overfit a tiny batch before training for real, and check the loss at initialization.
- Train with several seeds and report the spread; a gap smaller than it is a tie.
- Slice the evaluation by condition and report the worst slice next to the average.
- Train on the failures you expect at run time (worn paint, occlusion, stale priors) and keep a stale-prior slice for the test.
- Score a generative model on its distribution (CRPS, interval coverage and width), at several step counts, and on inputs outside its training data.
- Measure the tail latency on the target hardware, and check the exported model against the reference on a fixed set of inputs.
- Keep independent monitors and a tested fallback; roll out in shadow mode with a way back.

## Common mistakes

| Mistake | What goes wrong | Instead |
|---|---|---|
| A random split of video frames | Scores inflated by near-duplicates | Split by drive and place |
| Accuracy on imbalanced data | A model that finds nothing looks excellent | Precision, recall, average precision |
| Forgetting to scale features | k-NN, SVM and k-means follow the largest unit | Standardize; trees are the exception |
| Tuning on the test set | The reported score is optimistic | A validation set or nested cross-validation |
| Resampling before splitting | Copies of a row on both sides | Resample the training fold only |
| Not wrapping angles | A filter jumps by 360 degrees | Normalize every angle difference |
| Least squares on raw detections | One wrong match bends the whole fit | Gating, RANSAC, a robust loss |
| Greedy matching in crowded scenes | Swapped identities | Hungarian, with gating |
| ICP from a bad starting guess | A confident wrong answer | A prediction or a global method first |
| A tiny Q or R in a filter | It ignores new evidence and diverges | Check the NIS |
| Trusting impurity importance | Continuous features look important | Permutation importance |
| A transformer with no warmup, or a learning rate never swept | Loss diverges or stalls; one setting looks like "the model doesn't work" | Warmup, cosine decay, gradient clipping, and a sweep of the peak rate |
| Comparing single training runs | A difference that is seed noise is reported as a result | Several seeds on the same test scenes; report the spread |
| One overall metric | A failing condition hides inside a good average | Slices by condition; the worst slice next to the mean |
| A prior map that is always right in training | The model copies it and fails when it is out of date | Mix accurate, stale and missing priors; perturb the alignment; test on a stale slice |
| Judging a generative model by its mean | The uncertainty can be badly wrong and no one sees it | CRPS, coverage and width, by step count |
| Trusting a generative model's spread off its training data | Plausible, confident and wrong | Out-of-distribution slices, and monitors on inputs and outputs |
| Labels that don't follow the augmentation | The model learns a mirrored world | Transform inputs and targets together, and test that |
| Reporting mean latency | The slowest frames miss their deadlines | The 99th percentile, on the target hardware |
| Checking only the PyTorch model | The exported one is what ships and may differ | Compare exported and reference outputs on golden inputs |

## Interview questions

**Explain the bias-variance trade-off.** Error on new data is bias squared plus variance plus noise. A simple model misses structure (bias); a flexible one follows the sample (variance). Diagnose with train against validation error and a learning curve.

**L1 or L2?** L2 shrinks smoothly and is the default. L1 gives exact zeros because its constraint region has corners on the axes, so it selects features; among correlated ones it picks arbitrarily.

**Logistic regression or an SVM?** Both are linear with different losses. Logistic regression gives probabilities; hinge loss ignores points beyond the margin. With a nonlinear kernel and a small dataset, the SVM; with a need for calibrated scores, logistic regression.

**Bagging or boosting?** Bagging averages deep trees trained independently to cut variance. Boosting adds shallow trees in sequence to cut bias. Boosting is usually more accurate and needs more care.

**How does a tree choose a split?** For each feature it sorts the values and scores every threshold with running counts, keeping the largest drop in impurity. O(features times n log n) per node; histogram methods bin first.

**How would you handle 1 positive in 10,000?** Precision-recall metrics, enough positives in the test set, class weights or negative downsampling in training, hard-negative mining, calibration afterwards, and a threshold from the cost of errors. If there are barely any positives, treat it as anomaly detection.

**ROC curve or PR curve?** PR when positives are rare and false alarms matter. ROC doesn't move with the class balance, which is why it can look good while most alarms are false.

**Your model is 95% offline and poor in production. Why?** Leakage in the split, training/serving skew, a shift in the data (new sensor, season, region), a different label definition, or a threshold tuned on the wrong distribution. Compare feature distributions, then replay production inputs through both paths.

**k-means or DBSCAN for LiDAR objects?** DBSCAN: the number of objects is unknown, shapes aren't round and there is noise. Mind the density changing with range.

**What does EM guarantee?** The likelihood never decreases. It does not guarantee the global maximum, so initialize well and try several starts.

**What is PCA, and when does it mislead?** A rotation onto the directions of greatest variance, from an SVD of centred data. It is linear, sensitive to scale and outliers, and variance need not separate classes.

**How many RANSAC iterations?** `log(1-p) / log(1-w^s)`: about 17 for a line with half the data wrong, 72 for a homography. Estimate w as you go and stop early.

**What are the Kalman filter's assumptions, and what if they break?** Linear models, Gaussian white noise, the Markov property. Nonlinear: EKF or UKF. Several hypotheses: particle filter. Correlated noise: add its source to the state.

**When would you use a factor graph instead of a filter?** When you can use past measurements again: offline mapping, loop closures, or a sliding window online. It relinearizes, so it is more accurate, and costs more.

**When does ICP fail?** A poor initial guess, little overlap, moving objects, or degenerate geometry such as a tunnel. Initialize from motion, reject outliers, and inspect the eigenvalues of the normal matrix.

**Greedy or Hungarian assignment?** Greedy takes the best pair first and can force a bad second one. Hungarian minimizes the total, in O(n^3). Either needs gating.

**How is Hungarian matching used in set-prediction detectors?** The model outputs a fixed number of candidates. Each is matched one to one with the ground truth by the cheapest assignment, and the loss is computed on those pairs, so no non-maximum suppression is needed.

**How do you evaluate an online map?** Per element type, AP at Chamfer thresholds, plus lateral error percentiles, topology and temporal stability, sliced by range, weather, road type and construction. Then look at what the planner would have done.

**Design detection of changes against a prior map.** Localize, with a monitor that says when not to trust it. Associate observed elements with mapped ones. Accumulate evidence in log odds, from independent observations, per element. Report changes with a confidence, fall back to the live perception where they disagree, and send them back to update the map after confirmation across vehicles.

**How would you improve a mapping model with a small labelling budget?** Mine the logs: disagreement with the prior map, low or unstable confidence, clusters of embeddings that are underrepresented. Label those, check the label quality, and measure on a fixed test set sliced by condition.

**Why predict a set of candidates and match them, instead of anchors and non-maximum suppression?** The number of lines is unknown and unordered, and a loss needs a pairing. Anchors need hand-designed priors and a suppression step with thresholds. Set prediction has the network emit N candidates and trains it on the cheapest one-to-one pairing with the truth, so a duplicate is punished by the loss and no suppression is needed. The matching is discrete: it is computed without gradients, and the loss flows through the matched pairs.

**In a DETR-style loss, why is "no line" down-weighted?** "No line" is the easy answer, and a large share of the queries get it (four of eight on an average scene here). At full weight it dominates the loss and pushes the model to say it too readily. A weight of about 0.2 balances it.

**Walk through the vector-map model.** A convolutional backbone turns the bird's-eye-view raster into a coarser grid of tokens; a transformer layer lets them exchange information; learned queries, one per candidate line, self-attend (to avoid duplicates) and cross-attend to the tokens (to gather evidence); heads give a class and a polyline for each. Every decoder layer is supervised.

**What does attention cost, and what do you do about it on a large grid?** Time and memory grow with the square of the number of tokens. Shrink the grid with convolutions first, use windows or sparse sampling of locations (deformable attention), and use an exact tiled implementation such as FlashAttention so the score table is never stored.

**Why a warmup and gradient clipping?** At the start, Adam's estimate of the squared gradient is poor and attention is nearly uniform, so full-size steps can wreck the weights. Warmup raises the rate over the first updates. Clipping to a norm bounds the effect of one odd batch.

**A new network's loss won't go down. What do you do?** Compare the first loss with what it should be (the log of the number of classes). Overfit eight examples; if that fails it is a bug. Check that labels still match the inputs after augmentation, that gradients reach every layer, that train and eval modes are right, and that the learning rate isn't off by a factor of ten. Only then look at data, capacity and the schedule.

**How would you feed a prior map into the model, and what could go wrong?** As an extra input channel, aligned to the current pose. The risk is a shortcut: if it is almost always right in training, the model learns to copy it and fails where it is out of date. Train with a realistic mix of accurate, stale and missing priors and with its alignment perturbed, keep a path that works without it, and evaluate on a stale-prior slice.

**The model scores 0.98 AP overall. Is that good?** It says nothing until it is sliced. In the tables here the same kind of model has 0.98 on clean scenes and 0.72 with worn paint and trucks. Ask for the worst slice, its size, an interval over seeds, and what the planner would have done with the errors.

**How do you tell a real improvement from seed noise?** Compare on the same test scenes, train with several seeds, and ask whether the gap is larger than the spread between seeds. Report the spread. A difference smaller than it is a tie.

**Explain how a diffusion model is trained and sampled.** Noise a training example to a random level (it has a closed form), and train a network to predict the noise from the noisy sample, the level and any conditioning, with a squared error. To sample, start from noise and repeatedly use the predicted noise to step towards the data. DDPM does it stochastically in all T steps; DDIM is deterministic and can skip steps.

**How does flow matching differ?** There is no noising schedule. A sample is a point on the straight line from a noise draw to a data point, and the network is trained to output that line's constant velocity. Sampling integrates the learned velocity with an ODE solver. The model learns the average velocity at each point, which is curved where many lines cross, so a few steps cut corners and more steps are more faithful.

**What is classifier-free guidance?** Train the conditional model with the conditioning dropped at random so that it also learns the unconditional one. At sampling time, move away from the unconditional prediction towards the conditional one by a factor greater than 1. Samples follow the condition more closely and become less diverse.

**Why not regress the road ahead with a squared error?** It learns the conditional mean, which for a multimodal future is a road between the modes that doesn't exist. It also gives no uncertainty. If the future has one mode, as in the simulator here, a regression plus an error estimate is a strong baseline and the generative model's margin is small.

**How do you evaluate a generative forecast?** Score the distribution, not one answer: CRPS from samples, the coverage of a 90% interval against the nominal 0.9, and the interval width, split by how far ahead and by slice. The error of the sample mean can look identical at one step and at sixty-four while the uncertainty is wrong at one of them.

**What is the risk of using a generative model in perception?** It always returns a confident-looking sample, so a hallucinated lane line looks as real as a measured one, and its spread reflects its training data rather than what it doesn't know. Keep it as a proposal that is checked against the sensors, monitor its inputs and its outputs, and keep a check that doesn't share its blind spots.

**The model runs in 2 ms in Python on a laptop. What else do you check before it ships?** The 99th percentile on the target hardware, including pre- and post-processing and warm-up; that the exported model matches the reference on a golden set, to a tolerance; accuracy after any quantization on every slice; determinism where it is needed; that the monitors and fallbacks work; and a shadow-mode period with a way back.

**Post-training quantization or quantization-aware training?** Post-training is a calibration pass over some data to choose the ranges; it is quick and often enough for convolutions. When the accuracy drop is unacceptable (attention, small models, regression heads), train with the rounding simulated so the weights adapt. Either way re-measure per slice, and keep sensitive layers in higher precision.

**What is the difference between ISO 26262 and SOTIF?** ISO 26262 covers hazards from faults in electrical and electronic systems. SOTIF (ISO 21448) covers hazards where nothing failed and the intended function is not enough, such as a perception model misreading a faded lane. A learned perception model is mainly a SOTIF problem, argued with operating-domain limits, sliced evidence, monitors and fallbacks.

**Open-loop or closed-loop evaluation?** Open loop replays a log and compares the output with labels. It is cheap and says nothing about what a driving system does with the errors. Closed loop runs the model in a simulator that reacts, so errors compound. Use open loop to iterate and closed loop and shadow mode to decide.

**How would you find where an online mapping system breaks?** Define the slices and a stress parameter for each (paint wear, occlusion, curvature, prior staleness), sweep each until the metric falls off, and report where. Then mine the logs for the real cases that look like the failures, and compare the model with the classical pipeline and the prior map to find disagreements worth labelling.

## Exercises

- Shrink the clustering radius in `find_objects`, or split clusters by height, until the pole at s=132 is found. What else breaks?
- Add the GPS bias to the EKF's state and compare the NIS and the error before and after.
- Replace the pose graph's fixed landmarks with variables (that makes it SLAM) and see how well it recovers them.
- Implement the unscented Kalman filter for the same motion model and compare it with the EKF.
- Add Platt scaling and isotonic regression and compare their calibration with the temperature.
- Make one parked vehicle drive off halfway through the drive and see what the persistence filter does.
- Fit the lane lines with a spline or a clothoid instead of window polynomials, and score with Fréchet distance as well.
- Run `staticmap drive --seed 1` to `--seed 9` and report the mean and spread of each metric. Which result was luck?
- Port `ransac_plane` or `hungarian` to C++ and time it against the NumPy version.
- Predict free (x, y) points for each line instead of a lateral value at fixed distances, and make the loss permutation-equivalent: for each matched pair use the smaller of the losses for the line read forwards and read backwards. Randomly reverse the training lines to see why it is needed.
- Sweep paint wear from 0 to 1 in steps of 0.1 and plot the AP of the pipeline, the LiDAR-only model and the fused model. Where does each stop being useful? Add the same sweep for occlusion and curvature.
- Train the fused model with a prior channel that is dropped to zeros 20% of the time and no stale priors at all, and compare its stale-prior columns with the table. Which protects better?
- Train five seeds of the LiDAR-only model and use their disagreement on a scene as an uncertainty. Does it track the error? Compare with the spread over samples of one model.
- Distil the transformer into a plain CNN with the same heads, using the transformer's outputs as targets. How much of the accuracy remains at what cost in latency?
- Add classifier-free guidance to the road-ahead models (drop the context 10% of the time in training) and plot coverage and width against the guidance weight.
- Make the road-ahead task multimodal: add scenes where one lane forks off beyond 24 m, with the same observed part. Does the polynomial with its error spread still keep up? What do the samples of each model look like?
- Replace the MLP denoiser with a small transformer over the four lines and compare CRPS at equal parameters.
- Export the vector-map model to ONNX and run it with ONNX Runtime (or from C++) and compare its outputs with PyTorch's on 100 scenes. Then quantize it to int8 and measure AP per condition.
- Run `staticmap vectormap --seed 1` and `--seed 2` and report the mean and spread of each column. Which gaps in the table survive?
