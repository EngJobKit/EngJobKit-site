"""The staticmap command."""

from __future__ import annotations

import argparse

from . import experiments, objects, pipeline, world


def show_drive(report: dict):
    r = report["returns"]
    print(f"drive: {r['scans']} scans, {r['points']:,} LiDAR returns, {r['paint']:,} of them paint")
    g = report["ground"]
    print(f"ground (RANSAC): precision {g['precision']:.3f}, recall {g['recall']:.3f}")
    print("\npaint from brightness      precision  recall     F1")
    for name, s in report["paint"].items():
        print(f"  {name:<24} {s['precision']:>9.2f} {s['recall']:>7.2f} {s['f1']:>6.2f}")
    print("\nlocalization               RMSE (m)  worst (m)  heading (deg)")
    for name, s in report["localization"].items():
        heading = "-" if s["heading_deg"] is None else f"{s['heading_deg']:.2f}"
        print(f"  {name:<24} {s['rmse']:>8.2f} {s['max']:>10.2f} {heading:>14}")
    print("\nmap built with     lines  median/95% error (cm)  AP@0.2 AP@0.5 AP@1.0  off prior")
    for name, s in report["maps"].items():
        shift, yaw = report["alignment"][name]
        error = f"{s['median_cm']:.0f} / {s['p95_cm']:.0f}"
        print(
            f"  {name:<16} {s['lines']:>5} {error:>21} {s['ap@0.2']:>7.2f} {s['ap@0.5']:>6.2f}"
            f" {s['ap@1.0']:>6.2f}  {shift:.2f} m, {abs(yaw):.2f} deg"
        )
    m = report["markings"]
    lines = ", ".join(f"d={d:+.1f} {'dashed' if dashed else 'solid'}" for d, dashed in m["lines"])
    print(f"\nlane lines: {lines}")
    stop = "not found" if m["stop_line"] is None else f"s={m['stop_line']:.1f}"
    walk = m["crosswalk"]
    walk = "not found" if walk is None else f"s={walk[0]:.1f} to {walk[1]:.1f}"
    print(f"stop line: {stop}; crosswalk: {walk}")
    print("\nchanged since the prior map:")
    for index, s0, s1, offset in report["changes"]:
        side = "left" if offset > 0 else "right"
        print(
            f"  line at d={world.BOUNDARIES[index]:+.1f}: moved {abs(offset):.2f} m {side}"
            f" from s={s0:.0f} to {s1:.0f}"
        )
    marks = report["landmarks"]
    print(f"  poles and signs: {marks['matched']} of {marks['expected']} mapped ones found")
    for s, d, kind in marks["new"]:
        print(f"  new {kind} at s={s}, d={d}")
    for s, d in marks["missing"]:
        print(f"  missing from the road: s={s}, d={d}")
    found = ", ".join(f"{n} {kind}" for kind, n in report["objects"].items() if n)
    print(f"\nstatic clusters classified as: {found}")
    for name, s in report["ego_lane"].items():
        print(f"ego lane by {name}: {s['accuracy']:.1%} right, {s['switches']} lane changes")


def show_models(result: dict):
    train, valid, test = result["sizes"]
    print(f"{train} training rows, {valid} validation, {test} test, split by object\n")
    print("model                 accuracy (95% interval)  macro F1  log loss    ECE  scaled (T)")
    for name, s in result["models"].items():
        low, high = s["interval"]
        print(
            f"{name:<21} {s['accuracy']:.3f} ({low:.3f} to {high:.3f})  {s['macro_f1']:>8.3f}"
            f" {s['log_loss']:>9.3f} {s['ece']:>6.3f}  {s['ece_scaled']:.3f}"
            f" ({s['temperature']:.2f})"
        )
    print(f"\n{result['best']}, test confusion (rows are the truth):")
    print(" " * 12 + "".join(f"{kind[:7]:>8}" for kind in objects.KINDS))
    for kind, row in zip(objects.KINDS, result["confusion"], strict=True):
        print(f"{kind:<12}" + "".join(f"{n:>8}" for n in row))
    print("\naccuracy lost when a feature is shuffled:")
    for name, drop in result["importance"][:5]:
        print(f"  {name:<12} {drop:.3f}")
    explained = ", ".join(f"{share:.0%}" for share in result["pca_explained"])
    print(f"\nPCA of the standardized features, variance per component: {explained}")


def show_leakage(result: dict):
    print("test accuracy              split by row   split by object")
    for name, s in result.items():
        print(f"  {name:<24} {s['by row']:>12.3f} {s['by object']:>17.3f}")


def show_vectormap(rows: dict, details: dict, cost: dict):
    from .deep import experiments

    heading = f"{'':44}" + "".join(f"{name:>20}" for name in experiments.CONDITIONS)
    for key, title in [
        ("mean", "line AP, averaged over 0.5, 1.0 and 1.5 m (1.0 is perfect)"),
        ("strict", "line AP at 0.5 m alone"),
    ]:
        print(f"{title}\n\n{heading}")
        for name, values in rows.items():
            print(f"{name:<44}" + "".join(f"{v:>20.3f}" for v in values[key]))
        print()
    print("training time: " + ", ".join(f"{t:.0f} s" for t in details["seconds"].values()))
    print("\nthe LiDAR + prior model, one scene at a time on one CPU thread:")
    print(f"  {cost['parameters']:,} parameters, {cost['megaflops']:.0f} MFLOPs per scene")
    for name, key in [("eager   ", "eager"), ("exported", "exported")]:
        median, slowest = cost[f"{key}_median_ms"], cost[f"{key}_p99_ms"]
        print(f"  {name} median {median:.1f} ms, 99th percentile {slowest:.1f} ms")
    print(
        f"  the exported graph differs from the original by at most {cost['export_difference']:.0e}"
    )


def show_generate(results: list, timings: dict):
    print("completing the road from 28 to 48 m, given the lines seen out to 24 m (metres)\n")
    names = list(results[0][1])
    head = "".join(f"  {name:^37}" for name in names)
    print(f"{'':36}{head}")
    columns = "  rmse   CRPS  90% cover  width"
    print(f"{'':36}" + f"  {columns}" * len(names))
    for method, scores in results:
        cells = "".join(
            f"  {s['rmse']:>5.3f}  {s['crps']:>5.3f}  {s['coverage']:>8.2f}  {s['width']:>5.2f} "
            for s in scores.values()
        )
        print(f"{method:<36}{cells}")
    print(f"\ntraining time: diffusion {timings['diffusion']:.0f} s, flow {timings['flow']:.0f} s")


def main(argv=None):
    parser = argparse.ArgumentParser(prog="staticmap", description=__doc__)
    parser.add_argument("command", choices=["drive", "models", "leakage", "vectormap", "generate"])
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument(
        "--steps", type=int, help="training steps for vectormap (default 1200) or generate (12000)"
    )
    args = parser.parse_args(argv)
    if args.command == "drive":
        show_drive(pipeline.run(args.seed))
    elif args.command == "models":
        show_models(experiments.compare(args.seed))
    elif args.command == "leakage":
        show_leakage(experiments.leakage(args.seed))
    else:
        try:
            from .deep import experiments as deep
        except ImportError:
            raise SystemExit(
                "the deep learning commands need PyTorch: uv run --extra deep staticmap ..."
            ) from None
        if args.command == "vectormap":
            rows, details = deep.vectormap_comparison(args.seed, args.steps or 1200)
            cost = deep.deployment(details["models"]["LiDAR + prior"])
            show_vectormap(rows, details, cost)
        else:
            show_generate(*deep.road_ahead(args.seed, args.steps or 12000))


if __name__ == "__main__":
    main()
