"""Retrieval and grounded answers: chunking, the two retrievers and their fusion, a recall
floor from the eval set, and the request and citation handling around the model."""

from __future__ import annotations

from types import SimpleNamespace

import pytest

from triage import config, evals, llm, rag

SETTINGS = config.load()


@pytest.fixture(scope="module")
def index() -> rag.Index:
    return rag.Index.load(SETTINGS.knowledge_dir)


def test_chunks_follow_the_document_structure(index):
    chunks = index.chunks
    assert len({c.id for c in chunks}) == len(chunks)
    docs = {c.doc for c in chunks}
    assert docs == {p.stem for p in SETTINGS.knowledge_dir.glob("*.md")}
    assert all(f"{d}#overview" in index.by_id for d in docs)
    assert all(len(c.text.split()) <= 160 for c in chunks)
    # Each chunk carries its document and section, so a passage makes sense on its own.
    chunk = index.by_id["account-takeover#containment"]
    assert chunk.indexed_text.startswith("Account takeover > Containment")


def test_long_sections_become_overlapping_windows(tmp_path):
    words = " ".join(f"w{i}" for i in range(300))
    (tmp_path / "doc.md").write_text(f"# Doc\n\nIntro.\n\n## Long Part\n\n{words}\n")
    chunks = rag.load_chunks(tmp_path, max_words=160, overlap=40)
    assert [c.id for c in chunks] == ["doc#overview", "doc#long-part", "doc#long-part-2",
                                      "doc#long-part-3"]
    assert {c.section_id for c in chunks[1:]} == {"doc#long-part"}
    first, second = chunks[1].text.split(), chunks[2].text.split()
    assert first[-40:] == second[:40]  # the last 40 words of one start the next


def test_tokenize_drops_stopwords_and_plurals():
    assert rag.tokenize("When do we lock the accounts?") == ["lock", "account"]


def test_bm25_prefers_rare_matching_terms():
    bm25 = rag.BM25([["payout", "hold"], ["account", "lock"], ["account", "email"]])
    scores = bm25.scores(["payout"])
    assert scores.argmax() == 0 and scores[1] == scores[2] == 0


def test_rrf_rewards_agreement():
    fused = rag.rrf([[1, 2, 3], [2, 1, 4]])
    assert fused[1] == fused[2] > fused[3] > 0  # 1 and 2 are near the top of both lists
    assert 5 not in fused


@pytest.mark.parametrize("mode", ["bm25", "vector", "hybrid"])
def test_search_modes_return_k_hits(index, mode):
    hits = index.search("credential stuffing from one address", k=3, mode=mode)
    assert len(hits) == 3
    assert hits[0].chunk.doc == "credential-stuffing"


def test_retrieval_eval_floor(index):
    """A floor, not a target: a change that drops below it broke retrieval."""
    cases = evals.load_cases(SETTINGS.evals_dir / "retrieval.jsonl")
    scores = {s.mode: s for s in evals.retrieval(index, cases)}
    assert scores["hybrid"].recall_at_5 >= 0.8
    assert scores["hybrid"].mrr >= scores["vector"].mrr


def test_search_result_blocks(index):
    hits = index.search("lock an account", k=2)
    blocks = rag.search_result_blocks(hits)
    assert blocks[0]["type"] == "search_result"
    assert blocks[0]["source"] == f"runbook://{hits[0].chunk.id}"
    assert blocks[0]["citations"] == {"enabled": True}
    assert blocks[0]["content"] == [{"type": "text", "text": hits[0].chunk.text}]


def test_answer_numbers_its_citations(index):
    def cited(text, *sources):
        return SimpleNamespace(type="text", text=text,
                               citations=[SimpleNamespace(source=s) for s in sources])

    response = SimpleNamespace(usage=None, content=[
        cited("Lock the account"), cited(" and revert the changes.", "runbook://a"),
        cited(" Hold payouts for 72 hours.", "runbook://b"), cited(" Locking needs approval.",
                                                                     "runbook://a"),
    ])
    model = SimpleNamespace(create=lambda **params: response)
    result = rag.answer("When do we lock an account?", index, model)
    assert result.sources == ["runbook://a", "runbook://b"]
    assert result.text == ("Lock the account and revert the changes. [1] Hold payouts for 72 "
                           "hours. [2] Locking needs approval. [1]")


class Recorder:
    def __init__(self):
        self.params = None
        self.beta = SimpleNamespace(messages=SimpleNamespace(create=self.create))

    def create(self, **params):
        self.params = params
        return "response"


def test_claude_requests_carry_the_settings_every_call_wants():
    client = Recorder()
    model = llm.ClaudeModel("claude-opus-5-5", effort="high", client=client)
    model.create(system="s", messages=[], tools=[{"name": "t"}], output_schema={"type": "object"})
    p = client.params
    assert p["cache_control"] == {"type": "ephemeral"}
    assert p["output_config"] == {"effort": "high", "format": {
        "type": "json_schema", "schema": {"type": "object"}}}
    assert p["fallbacks"] == "default" and p["betas"] == ["server-side-fallback-2026-07-01"]
    assert p["tools"] == [{"name": "t"}]
    assert "temperature" not in p and "thinking" not in p


def test_citations_requests_leave_out_the_output_format():
    # Citations and structured outputs can't be combined in one request.
    client = Recorder()
    llm.ClaudeModel("claude-opus-5-5", effort="medium", client=client).create(
        system="s", messages=[])
    assert client.params["output_config"] == {"effort": "medium"}
    assert "tools" not in client.params


def test_cost_prices_cache_reads_and_batches():
    usage = llm.Usage(input_tokens=1_000_000, cache_read_tokens=1_000_000,
                      cache_write_tokens=1_000_000, output_tokens=100_000)
    # $4 input + $0.20 cache read + $5 cache write + $2 output, on Opus 5.5.
    assert usage.cost("claude-opus-5-5") == pytest.approx(11.20)
    assert usage.cost("claude-opus-5-5", batch=True) == pytest.approx(5.60)
    assert usage.cost("offline") is None
