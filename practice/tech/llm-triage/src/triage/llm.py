"""The one place that talks to the Claude API, and the arithmetic of what it costs.

Everything else asks for a `Model`: anything with a `create(...)` that takes Messages API
arguments and returns a Messages API response. ClaudeModel calls the API; offline.OfflineModel
is a deterministic stand-in with the same shape, which is how the agent loop, the evals and the
tests run with no network and no bill.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Protocol

import anthropic

# US dollars per million tokens: (input, output, cache read), from the published price list.
# A cache read is a twentieth of the input price on the 5.5 Opus and Sonnet and a tenth on
# Haiku; a cache write (five-minute lifetime) is 1.25x input; the Batch API halves the lot.
# Haiku 5.5's prices apply to prompts up to 100K tokens; longer prompts cost five times more.
PRICES = {
    "claude-opus-5-5": (4.00, 20.00, 0.20),
    "claude-sonnet-5-5": (2.00, 10.00, 0.10),
    "claude-haiku-5-5": (0.10, 0.50, 0.01),
}


class Model(Protocol):
    name: str

    def create(self, **params: Any) -> Any: ...


@dataclass
class Usage:
    """Token counts added up over the calls of one job."""

    input_tokens: int = 0
    output_tokens: int = 0
    cache_read_tokens: int = 0
    cache_write_tokens: int = 0
    calls: int = 0

    def add(self, usage: Any) -> None:
        self.calls += 1
        self.input_tokens += usage.input_tokens
        self.output_tokens += usage.output_tokens
        self.cache_read_tokens += getattr(usage, "cache_read_input_tokens", None) or 0
        self.cache_write_tokens += getattr(usage, "cache_creation_input_tokens", None) or 0

    def cost(self, model: str, batch: bool = False) -> float | None:
        if model not in PRICES:
            return None
        price_in, price_out, price_cache_read = PRICES[model]
        dollars = (
            self.input_tokens * price_in
            + self.cache_read_tokens * price_cache_read
            + self.cache_write_tokens * price_in * 1.25
            + self.output_tokens * price_out
        ) / 1_000_000
        return dollars / 2 if batch else dollars


class ClaudeModel:
    """Messages API calls with the settings every request here wants."""

    def __init__(self, model: str, effort: str = "high", client: Any | None = None):
        self.name = model
        self.effort = effort
        # The SDK finds credentials itself (ANTHROPIC_API_KEY, or an `ant auth login`
        # profile), and retries rate limits, overloads and connection errors with backoff.
        self.client = client or anthropic.Anthropic(max_retries=4)

    def create(self, *, system: str, messages: list, tools: list | None = None,
               output_schema: dict | None = None, max_tokens: int = 16000) -> Any:
        output_config: dict[str, Any] = {"effort": self.effort}
        if output_schema is not None:
            # Structured outputs: the final text is guaranteed to parse against the schema.
            output_config["format"] = {"type": "json_schema", "schema": output_schema}
        params: dict[str, Any] = {
            "model": self.name,
            "max_tokens": max_tokens,
            # The system prompt and tool definitions are identical on every call, and each
            # turn of a conversation repeats the turns before it. Caching that prefix makes
            # later turns cost a twentieth for the repeated part on Opus 5.5, and arrive sooner.
            "cache_control": {"type": "ephemeral"},
            "system": system,
            "messages": messages,
            "output_config": output_config,
            # If a safety classifier declines the request (security work can look like an
            # attack), the API retries it on a fallback model inside the same call.
            "betas": ["server-side-fallback-2026-07-01"],
            "fallbacks": "default",
        }
        if tools:
            params["tools"] = tools
        return self.client.beta.messages.create(**params)


def make(kind: str, model_name: str, effort: str = "high") -> Model:
    """`offline` or `claude`, from the CLI's --model."""
    if kind == "claude":
        return ClaudeModel(model_name, effort=effort)
    from .offline import OfflineModel

    return OfflineModel()


def text_of(message: Any) -> str:
    return "".join(b.text for b in message.content if b.type == "text")
