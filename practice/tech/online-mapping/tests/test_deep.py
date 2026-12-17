"""The PyTorch half. Skipped if PyTorch is not installed (uv sync --extra deep)."""

import numpy as np
import pytest

torch = pytest.importorskip("torch")

from staticmap import roadahead, scenes  # noqa: E402
from staticmap.deep import deploy, generative, vectormap  # noqa: E402


@pytest.fixture(scope="module")
def data():
    rng = np.random.default_rng(0)
    return vectormap.Data.of([scenes.make_scene(rng) for _ in range(16)])


def test_the_model_answers_every_decoder_layer(data):
    model = vectormap.make_model(use_prior=True, seed=0)
    bev, prior, _, _ = data.take(np.arange(4))
    logits, lateral = model(bev, prior)
    assert logits.shape == (2, 4, 8, 3) and lateral.shape == (2, 4, 8, scenes.POINTS)


def test_flipping_left_and_right_is_a_valid_scene(data):
    bev, _, lateral, _ = data.take(np.arange(2))
    bev_f, _, lateral_f, _ = data.take(np.arange(2), flip=True)
    assert torch.equal(bev_f, bev.flip(-1)) and torch.equal(lateral_f, -lateral)


def test_the_loss_does_not_care_which_query_gave_which_answer(data):
    model = vectormap.make_model(use_prior=False, seed=1)
    index = np.arange(4)
    bev, prior, lateral, kind = data.take(index)
    with torch.no_grad():
        logits, shape = model(bev, prior)
        order = torch.randperm(logits.shape[2], generator=torch.Generator().manual_seed(0))
        a = vectormap.set_loss(logits, shape, lateral, kind, data.count[index])[0]
        b = vectormap.set_loss(
            logits[:, :, order], shape[:, :, order], lateral, kind, data.count[index]
        )[0]
    assert torch.isclose(a, b, atol=1e-5)


def test_matching_finds_the_query_that_is_already_right(data):
    index = np.arange(3)
    _, _, lateral, kind = data.take(index)
    count = data.count[index]
    queries = 8
    shape = torch.full((3, queries, scenes.POINTS), 30.0)  # far from everything
    logits = torch.zeros(3, queries, 3)
    for b in range(3):  # put true line g on query (g + 2) % queries
        for g in range(count[b]):
            shape[b, (g + 2) % queries] = lateral[b, g]
            logits[b, (g + 2) % queries, int(kind[b, g])] = 5.0
    scene, query, line = vectormap.match(logits, shape, lateral, kind, count)
    assert len(scene) == count.sum()
    assert all(q == (g + 2) % queries for q, g in zip(query, line, strict=True))


def test_a_model_can_overfit_one_batch(data):
    """The first debugging step for any network: if it can't memorise 8 examples, nothing else
    matters yet."""
    model = vectormap.make_model(use_prior=True, seed=0)
    subset = vectormap.Data(
        *(getattr(data, f)[:8] for f in ("bev", "prior", "lateral", "kind", "count"))
    )
    history = vectormap.train(model, subset, steps=121, seed=0, batch=8, peak=2e-3)
    assert history[-1] < 0.5 * history[0]


def test_the_exported_graph_is_the_model(data):
    model = vectormap.make_model(use_prior=True, seed=0)
    bev, prior, _, _ = data.take(np.arange(1))
    report = deploy.report(model, bev, prior)
    assert report["export_difference"] < 1e-4
    assert report["parameters"] > 1e5 and report["megaflops"] > 10
    assert report["eager_p99_ms"] >= report["eager_median_ms"]


def test_sampling_shapes_and_determinism():
    seen = roadahead.dataset(3, seed=0)[:, :, roadahead.SEEN]
    net = generative.Denoiser().eval()
    for sample in (generative.sample_flow, generative.sample_ddim):
        a, b = sample(net, seen, 5, 4, 0), sample(net, seen, 5, 4, 0)
        assert a.shape == (3, 5, 4, 6) and np.array_equal(a, b)
        assert sample(net, seen, 5, 4, 1).std() > 0 and not np.array_equal(
            a, sample(net, seen, 5, 4, 1)
        )


def test_a_flow_that_does_nothing_returns_the_noise():
    class Still(torch.nn.Module):
        def forward(self, x, t, context):
            return torch.zeros_like(x)

    seen = np.zeros((200, 4, 6))
    out = generative.sample_flow(Still(), seen, 20, 8, 0)
    # Noise in units of 4 m, around the last seen point (0): the model's "road" is pure noise.
    assert abs(out.std() - 4.0) < 0.2 and abs(out.mean()) < 0.2


def test_a_short_training_run_beats_not_training():
    train = roadahead.dataset(4000, seed=1)
    seen, ahead = train[:, :, roadahead.SEEN], train[:, :, roadahead.AHEAD]
    bar = generative.cosine_schedule()
    context, target = generative.to_context(seen), generative.to_target(seen, ahead)
    torch.manual_seed(0)
    cold = generative.Denoiser()
    losses = {"flow": [], "diffusion": []}
    for kind in losses:
        net = generative.train(kind, seen, ahead, steps=300, seed=0)
        for model in (cold, net):
            torch.manual_seed(5)
            with torch.no_grad():
                loss = (
                    generative.flow_loss(model, target, context)
                    if kind == "flow"
                    else generative.diffusion_loss(model, bar, target, context)
                )
            losses[kind].append(loss.item())
        assert losses[kind][1] < losses[kind][0]
