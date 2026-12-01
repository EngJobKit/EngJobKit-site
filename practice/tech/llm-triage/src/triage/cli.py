"""The command line: `triage <command>`. Each command is a thin wrapper over one module."""

from __future__ import annotations

import argparse
import sys

from . import agent, config, detect, enrich, evals, features, generate, llm, pipeline, rag


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="triage", description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("generate", help="make synthetic telemetry in data/")
    p.add_argument("--accounts", type=int, default=5000)
    p.add_argument("--days", type=int, default=21)
    p.add_argument("--seed", type=int, default=7)

    p = sub.add_parser("pipeline", help="ingest, label user agents, features, train, alerts")
    p.add_argument("--labeler", choices=["rules", "claude"], default="rules")
    p.add_argument("--yes", action="store_true", help="don't ask before a billed batch")

    p = sub.add_parser("ingest", help="raw JSON lines to Parquet partitions")
    p.add_argument("--full", action="store_true", help="rebuild from all raw files")
    p = sub.add_parser("label-uas", help="label distinct user agents")
    p.add_argument("--labeler", choices=["rules", "claude"], default="rules")
    p.add_argument("--yes", action="store_true")
    sub.add_parser("features", help="rebuild every day's features")
    p = sub.add_parser("train", help="train and evaluate the risk model")
    p.add_argument("--alerts-per-day", type=int, default=20)
    sub.add_parser("score", help="raise alerts on the live period")

    p = sub.add_parser("alerts", help="list alerts, highest score first")
    p.add_argument("--limit", type=int, default=20)

    p = sub.add_parser("ask", help="answer a question from the runbooks")
    p.add_argument("question")
    _model_args(p)

    p = sub.add_parser("investigate", help="run the agent on one alert")
    p.add_argument("alert_id")
    p.add_argument("--review", action="store_true", help="approve actions and grade the verdict")
    _model_args(p)

    p = sub.add_parser("eval", help="run an eval")
    p.add_argument("which", choices=["retrieval", "agent"])
    p.add_argument("--limit", type=int, help="agent: at most this many alerts")
    _model_args(p)

    sub.add_parser("mcp", help="run the MCP server on stdio (same as triage-mcp)")

    args = parser.parse_args(argv)
    settings = config.load()
    handlers = {
        "generate": _generate, "pipeline": _pipeline, "ingest": _ingest,
        "label-uas": _label, "features": _features, "train": _train, "score": _score,
        "alerts": _alerts, "ask": _ask, "investigate": _investigate, "eval": _eval,
        "mcp": _mcp,
    }
    handlers[args.command](settings, args)


def _model_args(p: argparse.ArgumentParser) -> None:
    p.add_argument("--model", choices=["offline", "claude"], default="offline",
                   help="offline (default, free) or claude (calls the API)")
    p.add_argument("--embedder", choices=["hashing", "fastembed"], default="hashing")


def _generate(settings, args) -> None:
    r = generate.generate(settings, args.accounts, args.days, args.seed)
    print(f"{r.accounts:,} accounts, {r.events:,} events, {r.incidents} incidents; "
          f"{r.raw_rows:,} raw rows in {r.raw_files} files under {settings.raw_dir}")


def _ingest(settings, args) -> pipeline.IngestReport:
    r = pipeline.ingest(settings, full=getattr(args, "full", False))
    if not r.files:
        print("ingest: no new raw files")
    else:
        print(f"ingest: {r.files} files, {r.rows_read:,} rows read, {r.quarantined} "
              f"quarantined, {r.duplicates:,} duplicates dropped, {len(r.days_written)} days "
              f"written, {r.events_stored:,} events stored")
    return r


def _label(settings, args) -> enrich.LabelReport | None:
    if args.labeler == "claude":
        labeler = enrich.ClaudeBatchLabeler(settings.labeler_model)
        if not args.yes:
            pending = enrich.pending_user_agents(settings, labeler.name)
            print(f"label-uas: {labeler.estimate(pending)}")
            if pending and input("Submit the batch? [y/N] ").strip().lower() != "y":
                return None
    else:
        labeler = enrich.RuleLabeler()
    r = enrich.label_user_agents(settings, labeler)
    print(f"label-uas: {r.events:,} events, {r.distinct} distinct user agents, {r.cached} "
          f"already labelled, {r.sent} sent to {labeler.name}, {r.labelled} labelled")
    return r


def _features(settings, args, days=None) -> None:
    r = features.build(settings, days)
    print(f"features: {r.rows:,} scored events over {len(r.days)} days")


def _train(settings, args) -> None:
    r = detect.train(settings, alerts_per_day=getattr(args, "alerts_per_day", 20))
    print(f"train: {r.train_rows:,} events to train on, {r.test_rows:,} to test "
          f"({r.test_positives} malicious over {r.test_days} days)")
    print(f"  average precision {r.average_precision:.3f} (rules baseline "
          f"{r.rules_average_precision:.3f})")
    print(f"  at threshold {r.threshold:.4f}: precision {r.precision:.2f}, recall "
          f"{r.recall:.2f}, {r.alerts_per_day:.1f} flagged events a day")


def _score(settings, args) -> None:
    r = detect.score(settings)
    print(f"score: {r.scored:,} live events scored, {r.alerts} alerts in {settings.alerts_path}")


def _pipeline(settings, args) -> None:
    ingested = _ingest(settings, args)
    labelled = _label(settings, args)
    # Rebuild only what changed. New labels change a feature on every day; new events change
    # their own days and the lookback days after them; nothing new changes nothing.
    days = None
    if any(settings.features_dir.glob("*/*.parquet")) and not (labelled and labelled.labelled):
        days = features.affected_days(settings, ingested.days_written)
    if days == []:
        print("features: up to date")
    else:
        _features(settings, args, days)
    _train(settings, args)
    _score(settings, args)


def _alerts(settings, args) -> None:
    from . import db

    rows = db.rows(db.connect(settings),
                   "SELECT * FROM alerts ORDER BY score DESC LIMIT ?", [args.limit])
    for a in rows:
        print(f"{a['alert_id']}  {a['score']:.3f}  {a['account_id']}  {a['trigger_ts']}  "
              f"{'; '.join(a['signals'])}")


def _ask(settings, args) -> None:
    index = rag.Index.load(settings.knowledge_dir, rag.make_embedder(args.embedder))
    if args.model == "offline":
        print("The offline model doesn't write answers; these are the passages a model would "
              "answer from (pass --model claude for an answer):\n")
        for hit in index.search(args.question, k=5):
            print(f"[{hit.chunk.id}] {hit.chunk.doc_title} > {hit.chunk.section}")
            print(f"  {hit.chunk.text[:300]}{'...' if len(hit.chunk.text) > 300 else ''}\n")
        return
    model = llm.ClaudeModel(settings.agent_model, effort="medium")
    result = rag.answer(args.question, index, model)
    print(result.text + "\n")
    for n, source in enumerate(result.sources, 1):
        print(f"[{n}] {source}")


def _investigate(settings, args) -> None:
    index = rag.Index.load(settings.knowledge_dir, rag.make_embedder(args.embedder))
    investigator = agent.Investigator(settings, index)
    model = llm.make(args.model, settings.agent_model)
    run = agent.investigate(args.alert_id, model, investigator, traces=settings.traces_dir)
    if args.review:
        agent.review(run, investigator, settings)
    else:
        print(agent.render(run))


def _eval(settings, args) -> None:
    index = rag.Index.load(settings.knowledge_dir, rag.make_embedder(args.embedder))
    if args.which == "retrieval":
        cases = evals.load_cases(settings.evals_dir / "retrieval.jsonl")
        print(f"{len(cases)} questions, embedder {index.embedder.name}\n")
        print(f"{'retriever':<10} {'recall@1':>9} {'recall@5':>9} {'MRR':>6}")
        for s in evals.retrieval(index, cases):
            print(f"{s.mode:<10} {s.recall_at_1:>9.2f} {s.recall_at_5:>9.2f} {s.mrr:>6.2f}")
        return
    model = llm.make(args.model, settings.agent_model)
    s = evals.agent(settings, model, args.limit, agent.Investigator(settings, index))
    print(f"{s.alerts} alerts ({s.attacks} attacks) investigated by {s.model}")
    print(f"  attacks: {s.caught} caught, {s.missed} missed (called benign)")
    print(f"  honest:  {s.cleared} cleared, {s.false_alarms} false alarms")
    print(f"  escalated to a person: {s.escalated}; ungrounded verdicts: {s.ungrounded}")
    print(f"  per alert: {s.turns:.1f} turns, {s.tool_calls:.1f} tool calls, "
          f"{s.seconds:.1f} s")
    tokens = s.usage.input_tokens + s.usage.cache_read_tokens + s.usage.cache_write_tokens
    if tokens:
        print(f"  tokens: {tokens:,} input ({s.usage.cache_read_tokens:,} from cache), "
              f"{s.usage.output_tokens:,} output; about ${s.cost:.2f}")


def _mcp(settings, args) -> None:
    from . import mcp_server

    sys.argv = ["triage-mcp"]
    mcp_server.main()


if __name__ == "__main__":
    main()
