"""A small vectorized-map transformer, in the style of DETR and MapTR.

    bird's-eye-view raster -> CNN -> tokens -> transformer encoder
                          learned queries -> transformer decoder -> one lane line per query

Each query ends up as a class (solid, dashed, or "no line") and the lateral position of its line
at ten distances ahead. There is no non-maximum suppression and no clustering: the network is
trained to put each true line on exactly one query, and every other query on "no line".

Which query should answer for which true line is not given. The loss finds the cheapest
assignment (the Hungarian algorithm from association.py) and trains only on that one.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np
import torch
from torch import nn
from torch.nn import functional as F

from .. import scenes
from ..association import hungarian
from ..metrics import pooled_line_ap

NO_LINE = 2  # classes: 0 solid, 1 dashed, 2 no line
POINTS = scenes.POINTS
STATIONS = torch.tensor(scenes.LINE_X, dtype=torch.float32)


def block(inputs: int, outputs: int, stride: int) -> nn.Sequential:
    return nn.Sequential(
        nn.Conv2d(inputs, outputs, 3, stride, 1, bias=False),
        nn.GroupNorm(8, outputs),  # not BatchNorm: the statistics of a batch of 1 mean nothing
        nn.ReLU(),
    )


class VectorMapNet(nn.Module):
    """About 0.2 M parameters. `use_prior` adds the prior map as a fourth input channel."""

    def __init__(self, use_prior: bool, queries: int = 8, width: int = 64, layers: int = 2):
        super().__init__()
        self.use_prior = use_prior
        self.backbone = nn.Sequential(
            block(3 + use_prior, 24, 1),
            block(24, 32, 2),
            block(32, width, 2),  # 96 x 48 cells become 24 x 12 tokens of 2 m by 2 m
            block(width, width, 1),
        )
        self.position = nn.Parameter(torch.randn(1, 24 * 12, width) * 0.02)
        self.encoder = nn.TransformerEncoderLayer(
            width, 4, 4 * width, dropout=0.0, batch_first=True, norm_first=True
        )
        self.query = nn.Parameter(torch.randn(1, queries, width) * 0.5)
        self.decoder = nn.ModuleList(
            nn.TransformerDecoderLayer(
                width, 4, 4 * width, dropout=0.0, batch_first=True, norm_first=True
            )
            for _ in range(layers)
        )
        self.norm = nn.LayerNorm(width)
        self.kind = nn.Linear(width, 3)
        self.shape = nn.Sequential(nn.Linear(width, width), nn.ReLU(), nn.Linear(width, POINTS))

    def forward(self, bev: torch.Tensor, prior: torch.Tensor | None = None):
        """Returns class logits (layers, batch, queries, 3) and lateral positions in metres
        (layers, batch, queries, 10): the answer after every decoder layer, so every layer can be
        trained directly (deep supervision)."""
        if self.use_prior:
            bev = torch.cat([bev, prior], dim=1)
        tokens = self.backbone(bev).flatten(2).transpose(1, 2) + self.position
        memory = self.encoder(tokens)
        x = self.query.expand(len(bev), -1, -1)
        logits, lateral = [], []
        for layer in self.decoder:
            x = layer(x, memory)
            h = self.norm(x)
            logits.append(self.kind(h))
            lateral.append(8.0 * self.shape(h))
        return torch.stack(logits), torch.stack(lateral)


def make_model(use_prior: bool, seed: int) -> VectorMapNet:
    """A freshly initialised model. Seeded, because training a transformer from scratch is
    sensitive to the initial weights, and a result you can't reproduce is not a result."""
    torch.manual_seed(seed)
    return VectorMapNet(use_prior)


@dataclass
class Data:
    """A set of scenes as arrays: inputs, and the true lines padded to MAX_LINES."""

    bev: np.ndarray
    prior: np.ndarray
    lateral: np.ndarray  # (n, MAX_LINES, 10)
    kind: np.ndarray  # (n, MAX_LINES): 0, 1, or 2 where there is no line
    count: np.ndarray

    @classmethod
    def of(cls, items: list[scenes.Scene]) -> Data:
        n = len(items)
        lateral = np.zeros((n, scenes.MAX_LINES, POINTS), dtype=np.float32)
        kind = np.full((n, scenes.MAX_LINES), NO_LINE, dtype=np.int64)
        for i, s in enumerate(items):
            lateral[i, : len(s.lines)] = s.lines[:, :, 1]
            kind[i, : len(s.lines)] = s.dashed
        return cls(
            np.stack([s.bev for s in items]),
            np.stack([s.prior for s in items]),
            lateral,
            kind,
            np.array([len(s.lines) for s in items]),
        )

    def __len__(self):
        return len(self.bev)

    def take(self, index, flip: bool = False):
        """Tensors for a batch. Flipping left and right gives a different, equally valid scene
        for free, so the model sees both turns and both lane layouts equally often."""
        bev, prior = self.bev[index], self.prior[index]
        lateral = self.lateral[index]
        if flip:
            bev, prior, lateral = bev[..., ::-1], prior[..., ::-1], -lateral
        return (
            torch.from_numpy(np.ascontiguousarray(bev)),
            torch.from_numpy(np.ascontiguousarray(prior)),
            torch.from_numpy(np.ascontiguousarray(lateral)),
            torch.from_numpy(self.kind[index]),
        )


def match(logits, lateral, truth_lateral, truth_kind, count, class_cost=1.0, shape_cost=0.5):
    """For each scene, the Hungarian assignment of true lines to queries.

    The cost of giving a true line to a query is how unlikely the query thought its class was,
    plus how far (in metres) its line is. Returns (scene, query, true line) index arrays."""
    with torch.no_grad():
        probability = logits.softmax(-1)  # (batch, queries, 3)
        wanted = truth_kind.clamp(max=1)[:, None, :].expand(-1, probability.shape[1], -1)
        class_term = -probability.gather(2, wanted)
        shape_term = (lateral[:, :, None, :] - truth_lateral[:, None, :, :]).abs().mean(-1)
        cost = (class_cost * class_term + shape_cost * shape_term).numpy()
    scene, query, line = [], [], []
    for b, n in enumerate(count):
        for q, g in hungarian(cost[b, :, :n]):
            scene.append(b)
            query.append(q)
            line.append(g)
    return np.array(scene), np.array(query), np.array(line)


def set_loss(logits, lateral, truth_lateral, truth_kind, count, empty_weight: float = 0.2):
    """Set prediction loss, summed over decoder layers.

    Matched queries are trained on their line's class and shape (L1, which doesn't let one
    outlier dominate). Unmatched queries are trained on "no line", down-weighted because there
    are more of them than lines, or the network learns to answer "no line" for everything."""
    weight = torch.tensor([1.0, 1.0, empty_weight])
    total, kinds, shapes = 0.0, 0.0, 0.0
    lines = max(int(count.sum()), 1)
    for layer in range(len(logits)):
        scene, query, line = match(logits[layer], lateral[layer], truth_lateral, truth_kind, count)
        target = torch.full(logits.shape[1:3], NO_LINE, dtype=torch.long)
        target[scene, query] = truth_kind[scene, line]
        kind_loss = F.cross_entropy(logits[layer].flatten(0, 1), target.flatten(), weight=weight)
        shape_loss = (lateral[layer][scene, query] - truth_lateral[scene, line]).abs().mean(-1)
        total = total + kind_loss + shape_loss.sum() / lines
        kinds += kind_loss.item()
        shapes += shape_loss.sum().item() / lines
    return total, kinds, shapes


def learning_rate(step: int, steps: int, peak: float, warmup: int = 40) -> float:
    """Linear warmup, then a cosine down to a tenth of the peak. Transformers need the warmup:
    at the start the attention is nearly uniform and large steps wreck the optimizer's moments."""
    if step < warmup:
        return peak * (step + 1) / warmup
    progress = (step - warmup) / max(steps - warmup, 1)
    return peak * (0.1 + 0.9 * 0.5 * (1 + math.cos(math.pi * progress)))


def train(model, data: Data, steps: int, seed: int, batch: int = 32, peak: float = 1e-3):
    """AdamW with weight decay, warmup and cosine decay, and gradient clipping. Returns the loss
    history, one number per 20 steps."""
    generator = np.random.default_rng(seed)
    torch.manual_seed(seed)
    optimizer = torch.optim.AdamW(model.parameters(), lr=peak, weight_decay=1e-2)
    history = []
    model.train()
    for step in range(steps):
        for group in optimizer.param_groups:
            group["lr"] = learning_rate(step, steps, peak)
        index = generator.choice(len(data), batch, replace=False)
        bev, prior, lateral, kind = data.take(index, flip=bool(generator.random() < 0.5))
        logits, predicted = model(bev, prior)
        loss, _, _ = set_loss(logits, predicted, lateral, kind, data.count[index])
        optimizer.zero_grad()
        loss.backward()
        nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        optimizer.step()
        if step % 20 == 0:
            history.append(loss.item())
    return history


@torch.no_grad()
def predict(model, data: Data, batch: int = 100):
    """For each scene: lines (queries, 10, 2), a confidence per line (1 - P(no line)), and
    whether each is dashed."""
    model.eval()
    out = []
    for start in range(0, len(data), batch):
        index = np.arange(start, min(start + batch, len(data)))
        bev, prior, _, _ = data.take(index)
        logits, lateral = model(bev, prior)
        probability = logits[-1].softmax(-1).numpy()
        lateral = lateral[-1].numpy()
        for b in range(len(index)):
            lines = np.stack([np.broadcast_to(scenes.LINE_X, lateral[b].shape), lateral[b]], -1)
            out.append(
                (lines, 1 - probability[b, :, NO_LINE], probability[b, :, 1] > probability[b, :, 0])
            )
    return out


def average_precision(predictions, items: list[scenes.Scene], thresholds=(0.5, 1.0, 1.5)):
    """Line AP, averaged over three Chamfer thresholds as MapTR does."""
    return float(
        np.mean(
            [
                pooled_line_ap(
                    [(p[0], p[1], s.lines) for p, s in zip(predictions, items, strict=True)], t
                )
                for t in thresholds
            ]
        )
    )
