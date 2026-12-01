# Account-takeover alert triage

A small, complete LLM system for a trust and safety team: synthetic login telemetry with attacks
hidden in it, a DuckDB pipeline that turns it into point-in-time features, a risk model that
raises alerts, retrieval over the team's runbooks, an agent that investigates an alert and
proposes a verdict for a person to approve, and an MCP server that gives any MCP client the same
read-only tools.

It's the project for the **LLM systems: an agent that triages security alerts** page of the
practice app (Tech in the top bar, or `tech/02_llm_triage.md`), which walks through the code.

Needs Python 3.12 or newer. With [uv](https://docs.astral.sh/uv/):

```
uv sync                                   # .venv with the locked versions
uv run triage generate                    # synthetic telemetry in data/
uv run triage pipeline                    # ingest, label user agents, features, train, alerts
uv run triage alerts                      # the highest-risk alerts
uv run triage investigate <alert id>      # the agent, on the offline stand-in model
uv run triage investigate <alert id> --review   # then approve its actions and grade it
uv run triage ask "When do we lock an account?"
uv run triage eval retrieval              # recall@k and MRR for each retriever
uv run triage eval agent                  # the agent against the ground truth
uv run pytest
uv run ruff check
```

Without uv: `python -m venv .venv`, activate it, `pip install -e . pytest ruff`, then run the
same commands without `uv run`.

Every command that calls a model runs on an offline stand-in unless you pass `--model claude`
(`ask`, `investigate`, `eval agent`) or `--labeler claude` (`pipeline`, `label-uas`, which
print an estimate and ask before submitting a batch), so nothing is billed by accident. Claude
is called with the credentials the SDK finds (`ANTHROPIC_API_KEY`, or a profile from
`ant auth login`).

Retrieval uses a small hashing embedder by default, so nothing is downloaded. For a real
embedding model (about 65 MB, run locally): `uv sync --extra embeddings`, then add
`--embedder fastembed` to `ask`, `investigate` or `eval`.

`TRIAGE_DATA_DIR` moves the data folder; the tests use a temporary one.

The MCP server:

```
uv run triage-mcp                         # stdio, for Claude Code, Claude Desktop or an IDE
uv run triage-mcp --http --port 8765      # Streamable HTTP on 127.0.0.1
```

`.mcp.json` registers it with Claude Code when you open this folder.
