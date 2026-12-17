# A road map with classical and deep machine learning

A simulated truck drives 300 m of highway with noisy odometry, satellite positioning and LiDAR.
From those readings the code builds a map of the road (lane lines, stop line, crosswalk, poles
and signs) and reports how it differs from the old map the truck carries. Every classical
technique is written out in NumPy: RANSAC, Gaussian mixtures, DBSCAN, PCA, seven classifiers,
Kalman and particle filters, pose graph optimization, the Hungarian and Viterbi algorithms, and
the metrics that score them.

The second half is deep learning, in PyTorch, on random road scenes instead of the one drive:

- a small **vector-map transformer** (CNN, transformer encoder, learned queries, transformer
  decoder) that outputs lane lines directly, trained with a Hungarian set loss, with and without
  an out-of-date prior map as an extra input, against the classical pipeline;
- **diffusion** (DDPM training, DDIM sampling) and **flow matching** models that complete the road
  beyond what was seen, against a polynomial and a Gaussian process, scored with CRPS and interval
  coverage;
- what the network costs to run: parameters, FLOPs, latency and its 99th percentile, and a check
  that the exported graph is the model.

It's the project for the **Machine learning for online mapping: classical and deep** page of the
practice app (Tech in the top bar, or `tech/03_online_mapping.md`), which walks through the code.

Needs Python 3.12 or newer. With [uv](https://docs.astral.sh/uv/):

```
uv sync                    # .venv with the locked versions
uv run staticmap drive     # the whole pipeline, scored against the truth
uv run staticmap models    # seven classifiers on the object clusters
uv run staticmap leakage   # how the wrong train/test split flatters a model
uv run pytest              # the hand-written algorithms against scikit-learn and SciPy
uv run ruff check

uv sync --extra deep                      # adds CPU-only PyTorch (about 200 MB)
uv run --extra deep staticmap vectormap   # trains three models: about 5 minutes on a laptop CPU
uv run --extra deep staticmap generate    # trains two more: about 2 minutes
uv run --extra deep pytest                # now includes the PyTorch tests
```

`--steps` shortens training for a quick look (`uv run --extra deep staticmap vectormap --steps 200`), at the
cost of much worse models. Without uv: `python -m venv .venv`, activate it,
`pip install -e ".[deep]" pytest ruff scikit-learn scipy`, then run the same commands without
`uv run`. (That installs the default PyTorch build, which is larger than the CPU one.)

Everything is generated from a seed (`--seed`), so no data is downloaded or stored. Training on a
CPU is not bit-for-bit repeatable across machines (the order of floating point additions depends
on the thread count), so expect the deep results to move by a few hundredths.
