"""Retrieval-augmented generation over the team's runbooks.

RAG answers a question from documents the model wasn't trained on: find the passages that
matter (retrieval), put them in the prompt, and have the model answer from them, citing which
passage said what (generation). Almost all of the quality is in the retrieval: the model can't
use a passage it never sees.

The pieces, each simple enough to read in full:

- Chunking by the documents' own structure (one chunk per section, long sections split with
  overlap), each chunk prefixed with its document and section titles.
- Two retrievers that fail differently. BM25 scores exact word overlap, weighted by rarity:
  great for ids, names and jargon. Embeddings compare meaning as vectors: they match a
  paraphrase that shares no words. The default embedder here is a character n-gram hasher that
  runs anywhere with no download; it catches spelling variants but not synonyms. Install the
  `embeddings` extra for a real embedding model.
- Hybrid search: reciprocal rank fusion merges the two rankings using only ranks, so their
  incomparable scores never need calibrating against each other.
- Citations: the passages go to Claude as search_result blocks with citations on, and each
  sentence of the answer comes back tied to the passage it came from.
"""

from __future__ import annotations

import math
import re
import zlib
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Literal, Protocol

import numpy as np

Mode = Literal["bm25", "vector", "hybrid"]


@dataclass(frozen=True)
class Chunk:
    id: str  # "account-takeover#containment", plus "-2" for a long section's second part
    section_id: str  # "account-takeover#containment" for every part of that section
    doc: str  # "account-takeover"
    doc_title: str
    section: str
    text: str

    @property
    def indexed_text(self) -> str:
        """What the retrievers see: the text with its titles in front. A chunk that says
        "Block the address for 24 hours" is findable by "credential stuffing response"."""
        return f"{self.doc_title} > {self.section}\n{self.text}"


def slug(heading: str) -> str:
    """The section's id, as the site makes it: lower case, no punctuation, spaces to hyphens."""
    return re.sub(r"\s+", "-", re.sub(r"[^\w\s-]", "", heading.lower()).strip())


def load_chunks(folder: Path, max_words: int = 160, overlap: int = 40) -> list[Chunk]:
    chunks = []
    for path in sorted(folder.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        title = re.search(r"^# (.+)$", text, re.M).group(1).strip()
        # Split on "## " headings; the text before the first one is the overview.
        parts = re.split(r"^## (.+)$", text, flags=re.M)
        sections = [("Overview", re.sub(r"^# .+$", "", parts[0], flags=re.M))]
        sections += [(parts[i].strip(), parts[i + 1]) for i in range(1, len(parts), 2)]
        for heading, body in sections:
            words = body.split()
            if not words:
                continue
            base = f"{path.stem}#{slug(heading)}"
            # Long sections become overlapping windows, so a sentence on a boundary is whole
            # in at least one of them.
            step = max_words - overlap
            starts = range(0, max(len(words) - overlap, 1), step)
            for n, start in enumerate(starts):
                piece = " ".join(words[start:start + max_words])
                chunk_id = base if n == 0 else f"{base}-{n + 1}"
                chunks.append(Chunk(chunk_id, base, path.stem, title, heading, piece))
    return chunks


STOPWORDS = set("""a an and are as at be by can do does for from has have how i if in is it its
of on or that the their them then there these they this to was we what when where which who
why will with you your our should would""".split())


def tokenize(text: str) -> list[str]:
    tokens = []
    for word in re.findall(r"[a-z0-9]+", text.lower()):
        if word in STOPWORDS:
            continue
        # A very light stemmer: "logins" and "login" should match.
        if len(word) > 4 and word.endswith("s") and not word.endswith("ss"):
            word = word[:-1]
        tokens.append(word)
    return tokens


class BM25:
    """Okapi BM25: term frequency with diminishing returns (k1), normalised for document
    length (b), weighted by inverse document frequency so rare words count more."""

    def __init__(self, docs: list[list[str]], k1: float = 1.5, b: float = 0.75):
        self.k1, self.b = k1, b
        self.tf = [Counter(d) for d in docs]
        self.lengths = np.array([len(d) for d in docs], dtype=float)
        self.avg_len = self.lengths.mean() if docs else 0.0
        df = Counter(term for d in docs for term in set(d))
        n = len(docs)
        self.idf = {t: math.log(1 + (n - f + 0.5) / (f + 0.5)) for t, f in df.items()}

    def scores(self, query: list[str]) -> np.ndarray:
        out = np.zeros(len(self.tf))
        norm = self.k1 * (1 - self.b + self.b * self.lengths / self.avg_len)
        for term in set(query):
            idf = self.idf.get(term)
            if idf is None:
                continue
            tf = np.array([d[term] for d in self.tf], dtype=float)
            out += idf * tf * (self.k1 + 1) / (tf + norm)
        return out


class Embedder(Protocol):
    name: str

    def embed(self, texts: list[str]) -> np.ndarray: ...  # one unit-length row per text


class HashingEmbedder:
    """Character n-grams hashed into a fixed-size vector: no model, no download, deterministic.
    It's the feature-hashing trick, and a stand-in: similar spellings land close together,
    synonyms ("data centre", "hosting provider") do not."""

    name = "hashing"

    def __init__(self, dim: int = 2048):
        self.dim = dim

    def embed(self, texts: list[str]) -> np.ndarray:
        out = np.zeros((len(texts), self.dim))
        for row, text in enumerate(texts):
            for word in tokenize(text):
                padded = f"<{word}>"
                grams = [padded[i:i + n] for n in (3, 4, 5) for i in range(len(padded) - n + 1)]
                for gram in [word, *grams]:
                    h = zlib.crc32(gram.encode())
                    out[row, h % self.dim] += 1.0 if (h >> 31) & 1 else -1.0
        out = np.sign(out) * np.log1p(np.abs(out))  # damp repeated n-grams
        norms = np.linalg.norm(out, axis=1, keepdims=True)
        return out / np.where(norms == 0, 1, norms)


class FastEmbedEmbedder:
    """A real embedding model, run locally with ONNX (`pip install -e .[embeddings]`).
    The first use downloads the model, about 70 MB."""

    def __init__(self, model: str = "BAAI/bge-small-en-v1.5"):
        from fastembed import TextEmbedding

        self.name = model
        self.model = TextEmbedding(model)

    def embed(self, texts: list[str]) -> np.ndarray:
        return np.array(list(self.model.embed(texts)))


def make_embedder(name: str) -> Embedder:
    return FastEmbedEmbedder() if name == "fastembed" else HashingEmbedder()


@dataclass(frozen=True)
class Hit:
    chunk: Chunk
    score: float


def rrf(rankings: list[list[int]], k: int = 60) -> dict[int, float]:
    """Reciprocal rank fusion: each list adds 1 / (k + rank) for every item in it. An item
    near the top of either list rises; one near the top of both rises furthest. k = 60 is the
    value from the original paper, and rarely worth tuning."""
    fused: dict[int, float] = {}
    for ranking in rankings:
        for rank, item in enumerate(ranking, start=1):
            fused[item] = fused.get(item, 0.0) + 1.0 / (k + rank)
    return fused


class Index:
    def __init__(self, chunks: list[Chunk], embedder: Embedder | None = None):
        self.chunks = chunks
        self.by_id = {c.id: c for c in chunks}
        self.bm25 = BM25([tokenize(c.indexed_text) for c in chunks])
        self.embedder = embedder or HashingEmbedder()
        # The whole corpus fits in one matrix, so search is one matrix-vector product. At
        # millions of chunks this becomes an approximate nearest-neighbour index (HNSW, IVF)
        # in a vector database or a pgvector column.
        self.vectors = self.embedder.embed([c.indexed_text for c in chunks])

    @classmethod
    def load(cls, folder: Path, embedder: Embedder | None = None) -> Index:
        return cls(load_chunks(folder), embedder)

    def search(self, query: str, k: int = 5, mode: Mode = "hybrid") -> list[Hit]:
        depth = max(k * 4, 20)  # fuse deeper lists than you return
        bm25 = self.bm25.scores(tokenize(query))
        cosine = self.vectors @ self.embedder.embed([query])[0]
        if mode == "bm25":
            order = [i for i in np.argsort(-bm25)[:k] if bm25[i] > 0]
            return [Hit(self.chunks[i], float(bm25[i])) for i in order]
        if mode == "vector":
            return [Hit(self.chunks[i], float(cosine[i])) for i in np.argsort(-cosine)[:k]]
        lexical = [int(i) for i in np.argsort(-bm25)[:depth] if bm25[i] > 0]
        semantic = [int(i) for i in np.argsort(-cosine)[:depth]]
        fused = rrf([lexical, semantic])
        best = sorted(fused, key=lambda i: -fused[i])[:k]
        return [Hit(self.chunks[i], fused[i]) for i in best]


# Generation -----------------------------------------------------------------------------

ANSWER_SYSTEM = """\
You answer questions from a security team's runbooks. Use only the search results provided.
If they don't contain the answer, say what is missing instead of guessing. Be brief: a short
paragraph or a few bullet points."""


def search_result_blocks(hits: list[Hit]) -> list[dict]:
    """The passages as search_result content blocks. With citations enabled, the API ties
    each claim in the answer to the passage (and the text within it) that supports it."""
    return [{
        "type": "search_result",
        "source": f"runbook://{hit.chunk.id}",
        "title": f"{hit.chunk.doc_title} > {hit.chunk.section}",
        "content": [{"type": "text", "text": hit.chunk.text}],
        "citations": {"enabled": True},
    } for hit in hits]


@dataclass
class Answer:
    text: str
    sources: list[str]  # runbook://... of each cited passage, in order of first citation
    hits: list[Hit]
    usage: Any = None


def answer(question: str, index: Index, model: Any, k: int = 5) -> Answer:
    hits = index.search(question, k=k)
    response = model.create(
        system=ANSWER_SYSTEM,
        messages=[{"role": "user", "content": [
            *search_result_blocks(hits),
            {"type": "text", "text": question},
        ]}],
        max_tokens=4096,
    )
    parts, sources = [], []
    for block in response.content:
        if block.type != "text":
            continue
        parts.append(block.text)
        for citation in getattr(block, "citations", None) or []:
            source = getattr(citation, "source", None)
            if source and source not in sources:
                sources.append(source)
            if source:
                parts.append(f" [{sources.index(source) + 1}]")
    return Answer("".join(parts).strip(), sources, hits, response.usage)
