"""Generative models of the road ahead: diffusion and flow matching.

Both learn to turn noise into a plausible continuation of the lane lines, given the part that
was seen. They differ in what the network is asked to predict and how a sample is drawn:

    diffusion        a forward process adds noise to a road; the network predicts that noise;
                     sampling removes it step by step (DDPM stochastic, DDIM deterministic)
    flow matching    a straight path runs from noise to a road; the network predicts the
                     velocity along it; sampling integrates the velocity (Euler steps)

A model that draws samples rather than one answer can be scored on whether the spread is honest.
"""

from __future__ import annotations

import math

import numpy as np
import torch
from torch import nn

from .. import roadahead

SIZE = 4 * 6  # the 4 lines at 6 distances ahead
CONTEXT = 4 * 6  # the 4 lines at 6 distances seen
STEPS = 100  # diffusion time steps used in training


def to_context(seen: np.ndarray) -> torch.Tensor:
    return torch.tensor(seen.reshape(len(seen), -1) / 6.0, dtype=torch.float32)


def to_target(seen: np.ndarray, ahead: np.ndarray) -> torch.Tensor:
    """The lines ahead as an offset from the last seen point of each, in units of 4 m: a
    network does better on numbers of order one, and an offset is smaller than a position."""
    return torch.tensor((ahead - seen[:, :, -1:]).reshape(len(seen), -1) / 4.0, dtype=torch.float32)


def from_target(seen: np.ndarray, target: torch.Tensor) -> np.ndarray:
    return target.numpy().reshape(len(seen), 4, 6) * 4.0 + seen[:, :, -1:]


class Denoiser(nn.Module):
    """The network both methods share: an MLP from (noisy road, context, time) to a vector of
    the same size as the road. Only the meaning of its output differs."""

    def __init__(self, hidden: int = 256, depth: int = 4):
        super().__init__()
        layers, width = [], SIZE + CONTEXT + 32
        for _ in range(depth):
            layers += [nn.Linear(width, hidden), nn.SiLU()]
            width = hidden
        self.net = nn.Sequential(*layers, nn.Linear(hidden, SIZE))
        self.register_buffer("frequency", torch.exp(torch.linspace(0, math.log(500), 16)))

    def forward(self, x, t, context):
        angle = t[:, None] * self.frequency
        time = torch.cat([angle.sin(), angle.cos()], dim=1)  # t in [0, 1] as 16 sines and cosines
        return self.net(torch.cat([x, context, time], dim=1))


def cosine_schedule(steps: int = STEPS) -> torch.Tensor:
    """alpha_bar[k]: how much of the original signal is left after k noising steps. A cosine
    keeps some signal until late, where a linear beta schedule destroys it too early when there
    are few steps."""
    k = torch.arange(steps + 1) / steps
    bar = torch.cos((k + 0.008) / 1.008 * math.pi / 2) ** 2
    return (bar / bar[0]).clamp(min=2e-3)


def diffusion_loss(net, bar, x0, context):
    """Noise a road to a random level, ask the network what noise was added, penalise the
    squared error. x_k = sqrt(bar_k) x_0 + sqrt(1 - bar_k) eps."""
    k = torch.randint(1, len(bar), (len(x0),))
    noise = torch.randn_like(x0)
    b = bar[k][:, None]
    noisy = b.sqrt() * x0 + (1 - b).sqrt() * noise
    return ((net(noisy, k / (len(bar) - 1), context) - noise) ** 2).mean()


def flow_loss(net, x1, context):
    """Flow matching with straight paths (rectified flow): x_t = (1 - t) noise + t data moves at
    the constant velocity data - noise, which is what the network is trained to output."""
    t = torch.rand(len(x1))
    noise = torch.randn_like(x1)
    x = (1 - t[:, None]) * noise + t[:, None] * x1
    return ((net(x, t, context) - (x1 - noise)) ** 2).mean()


def train(kind: str, seen: np.ndarray, ahead: np.ndarray, steps: int, seed: int, batch: int = 256):
    """Train a 'diffusion' or 'flow' model. Returns the network with an exponential moving
    average of its weights, which samples better than the last noisy iterate."""
    torch.manual_seed(seed)
    generator = np.random.default_rng(seed)
    context, target = to_context(seen), to_target(seen, ahead)
    net = Denoiser()
    average = Denoiser()
    average.load_state_dict(net.state_dict())
    optimizer = torch.optim.AdamW(net.parameters(), lr=2e-3, weight_decay=1e-4)
    bar = cosine_schedule()
    for step in range(steps):
        for group in optimizer.param_groups:
            group["lr"] = 2e-3 * (0.02 + 0.98 * 0.5 * (1 + math.cos(math.pi * step / steps)))
        index = torch.from_numpy(generator.choice(len(seen), batch, replace=False))
        loss = (
            diffusion_loss(net, bar, target[index], context[index])
            if kind == "diffusion"
            else flow_loss(net, target[index], context[index])
        )
        optimizer.zero_grad()
        loss.backward()
        nn.utils.clip_grad_norm_(net.parameters(), 1.0)
        optimizer.step()
        with torch.no_grad():
            for a, p in zip(average.parameters(), net.parameters(), strict=True):
                a.mul_(0.995).add_(p, alpha=0.005)
    return average.eval()


@torch.no_grad()
def sample_flow(net, seen: np.ndarray, count: int, steps: int, seed: int) -> np.ndarray:
    """Euler integration of the learned velocity from noise (t = 0) to a road (t = 1).
    Returns (scenes, count, 4, 6)."""
    generator = torch.Generator().manual_seed(seed)
    context = to_context(seen).repeat_interleave(count, 0)
    x = torch.randn(len(context), SIZE, generator=generator)
    for i in range(steps):
        t = torch.full((len(x),), i / steps)
        x = x + net(x, t, context) / steps
    return from_target(np.repeat(seen, count, 0), x).reshape(len(seen), count, 4, 6)


@torch.no_grad()
def sample_ddim(net, seen: np.ndarray, count: int, steps: int, seed: int) -> np.ndarray:
    """DDIM: jump from noise to a road in `steps` evenly spaced strides instead of all 100.

    At each stride, guess the clean road implied by the predicted noise, then re-noise that
    guess to the next level, with no fresh randomness, so the same noise gives the same road."""
    generator = torch.Generator().manual_seed(seed)
    bar = cosine_schedule()
    context = to_context(seen).repeat_interleave(count, 0)
    x = torch.randn(len(context), SIZE, generator=generator)
    levels = torch.linspace(STEPS, 0, steps + 1).round().long()
    for k, k_next in zip(levels[:-1], levels[1:], strict=True):
        noise = net(x, torch.full((len(x),), float(k) / STEPS), context)
        clean = (x - (1 - bar[k]).sqrt() * noise) / bar[k].sqrt()
        clean = clean.clamp(-5, 5)  # a guess from a very noisy x can be wild
        noise = (x - bar[k].sqrt() * clean) / (1 - bar[k]).sqrt()  # the noise that guess implies
        x = bar[k_next].sqrt() * clean + (1 - bar[k_next]).sqrt() * noise
    return from_target(np.repeat(seen, count, 0), x).reshape(len(seen), count, 4, 6)


def score(samples: np.ndarray, ahead: np.ndarray) -> dict[str, float]:
    return roadahead.score_samples(samples, ahead)
