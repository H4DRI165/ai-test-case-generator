"""Baseline evaluation: run prompt versions over examples/R*.txt, save results.

Run from the repo root with Ollama running:
    python eval/run_eval.py --runs 1      # smoke test
    python eval/run_eval.py               # 5 runs, prompts v1 and v2, R1-R5

Each run is ONE model call with no retry, so the numbers show first-attempt
reliability. A failed call (for example Ollama HTTP 500) is recorded as a
failed run and the evaluation continues. Manual columns in results.csv are
left blank on purpose.
"""

import argparse
import csv
import json
import platform
import sys
import time
import urllib.request
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import app  # noqa: E402

EXAMPLES_DIR = ROOT / "examples"
RESULTS_DIR = ROOT / "eval" / "results"
MAX_CONSECUTIVE_FAILURES = 3

FIELDS = [
    "run_id",
    "requirement",
    "prompt",
    "run",
    "model",
    "valid_json",
    "schema_valid",
    "num_cases",
    "positive",
    "negative",
    "boundary",
    "all_3_categories",
    "boundary_present",
    "time_s",
    "llm_calls",
    "errors",
    "call_failed",  # 1 = Ollama call itself failed (HTTP 500, timeout, ...)
    # Manual review columns. Fill in by hand.
    "boundary_correct",  # Y / N / n-a (n-a = requirement has no limit)
    "duplicates",  # number of test cases that duplicate another case
    "invented_cases",  # number of test cases asserting unstated rules
    "notes",
]


def load_requirements(ids: list[str]) -> dict[str, str]:
    requirements = {}
    for rid in ids:
        path = EXAMPLES_DIR / f"{rid}.txt"
        if not path.exists():
            raise SystemExit(f"Missing file: {path}")
        text = path.read_text(encoding="utf-8").strip()
        error = app.validate_requirement(text)
        if error:
            raise SystemExit(f"{path.name}: {error}")
        requirements[rid] = text
    return requirements


def get_ollama_version() -> str:
    url = app.OLLAMA_URL.replace("/api/chat", "/api/version")
    try:
        with urllib.request.urlopen(url, timeout=5) as response:
            return json.loads(response.read().decode("utf-8")).get("version", "unknown")
    except Exception:
        return "unknown"


def failed_metrics(message: str, elapsed: float) -> dict:
    """Metrics for a run where the Ollama call itself failed."""
    return {
        "valid_json": 0,
        "schema_valid": 0,
        "num_cases": 0,
        "positive": 0,
        "negative": 0,
        "boundary": 0,
        "all_3_categories": 0,
        "boundary_present": 0,
        "time_s": round(elapsed, 1),
        "llm_calls": 1,
        "errors": f"Ollama call failed: {message}",
        "call_failed": 1,
    }


def run_once(requirement: str, prompt: str) -> tuple[dict, str]:
    """One model call, no retry. Return (metrics, raw reply)."""
    messages = app.build_messages(requirement, prompt)

    start = time.perf_counter()
    try:
        raw = app.call_ollama(messages)
    except app.OllamaError as exc:
        return failed_metrics(str(exc), time.perf_counter() - start), ""
    elapsed = time.perf_counter() - start

    _, parse_error = app.parse_response(raw)
    data, errors = app.check_response(raw)

    counts = Counter()
    if data is not None:
        counts = Counter(case["category"] for case in data["test_cases"])

    metrics = {
        "valid_json": int(parse_error is None),
        "schema_valid": int(data is not None),
        "num_cases": len(data["test_cases"]) if data is not None else 0,
        "positive": counts["Positive"],
        "negative": counts["Negative"],
        "boundary": counts["Boundary"],
        "all_3_categories": int(all(counts[c] > 0 for c in app.ALLOWED_CATEGORIES)),
        "boundary_present": int(counts["Boundary"] > 0),
        "time_s": round(elapsed, 1),
        "llm_calls": 1,
        "errors": " | ".join(errors),
        "call_failed": 0,
    }
    return metrics, raw


def summarize(rows: list[dict]) -> list[dict]:
    groups = defaultdict(list)
    for row in rows:
        groups[(row["requirement"], row["prompt"])].append(row)

    summary = []
    for (requirement, prompt), items in groups.items():
        ok = [i for i in items if not i["call_failed"]]
        avg_time = round(sum(i["time_s"] for i in ok) / len(ok), 1) if ok else 0
        summary.append(
            {
                "requirement": requirement,
                "prompt": prompt,
                "runs": len(items),
                "valid_json": sum(i["valid_json"] for i in items),
                "schema_valid": sum(i["schema_valid"] for i in items),
                "all_3_categories": sum(i["all_3_categories"] for i in items),
                "boundary_present": sum(i["boundary_present"] for i in items),
                "call_failed": sum(i["call_failed"] for i in items),
                "avg_time_s": avg_time,
            }
        )
    return summary


def print_summary(summary: list[dict]) -> None:
    print(
        f"\n{'Req':<4} {'Prompt':<6} {'JSON':>6} {'Schema':>7} "
        f"{'All 3':>6} {'Bound.':>7} {'Failed':>7} {'Avg s':>6}"
    )
    for s in summary:
        n = s["runs"]
        print(
            f"{s['requirement']:<4} {s['prompt']:<6} "
            f"{str(s['valid_json']) + '/' + str(n):>6} "
            f"{str(s['schema_valid']) + '/' + str(n):>7} "
            f"{str(s['all_3_categories']) + '/' + str(n):>6} "
            f"{str(s['boundary_present']) + '/' + str(n):>7} "
            f"{s['call_failed']:>7} "
            f"{s['avg_time_s']:>6}"
        )
    print("Avg s excludes runs where the Ollama call failed.")


def write_summary_csv(path: Path, summary: list[dict]) -> None:
    if not summary:
        return
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=list(summary[0]))
        writer.writeheader()
        writer.writerows(summary)


def parse_args() -> argparse.Namespace:
    default_ids = sorted(p.stem for p in EXAMPLES_DIR.glob("R*.txt"))
    parser = argparse.ArgumentParser(description="Evaluate prompts on R1-R5.")
    parser.add_argument(
        "--runs", type=int, default=5, help="runs per requirement and prompt"
    )
    parser.add_argument(
        "--prompts", nargs="+", choices=sorted(app.PROMPTS), default=sorted(app.PROMPTS)
    )
    parser.add_argument("--reqs", nargs="+", default=default_ids, help="e.g. R1 R4")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if args.runs < 1:
        raise SystemExit("--runs must be at least 1")

    requirements = load_requirements(args.reqs)
    total = len(requirements) * len(args.prompts) * args.runs

    out_dir = RESULTS_DIR / datetime.now().strftime("%Y-%m-%d_%H%M%S")
    raw_dir = out_dir / "raw"
    raw_dir.mkdir(parents=True)

    meta = {
        "date": datetime.now().isoformat(timespec="seconds"),
        "model": app.MODEL,
        "ollama_version": get_ollama_version(),
        "python": platform.python_version(),
        "platform": platform.platform(),
        "runs_per_config": args.runs,
        "prompts": args.prompts,
        "requirements": requirements,
        "prompt_texts": {v: app.PROMPTS[v] for v in args.prompts},
        "options": "Ollama defaults (no temperature set in app.py)",
        "retry": "none: one model call per run",
        "failed_calls": "recorded as failed runs; stop after "
        f"{MAX_CONSECUTIVE_FAILURES} in a row",
    }
    (out_dir / "meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")

    print(f"Results folder: {out_dir}")
    print(f"{total} runs. Model: {app.MODEL}. Warming up...")

    rows: list[dict] = []
    done = 0
    consecutive_failures = 0
    try:
        app.call_ollama([{"role": "user", "content": "Reply with OK."}])

        with open(out_dir / "results.csv", "w", newline="", encoding="utf-8-sig") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()

            for rid, text in requirements.items():
                for prompt in args.prompts:
                    for run in range(1, args.runs + 1):
                        done += 1
                        run_id = f"{rid}_{prompt}_{run}"
                        metrics, raw = run_once(text, prompt)
                        (raw_dir / f"{run_id}.txt").write_text(
                            raw or metrics["errors"], encoding="utf-8"
                        )

                        row: dict[str, object] = {name: "" for name in FIELDS}
                        row.update(
                            run_id=run_id,
                            requirement=rid,
                            prompt=prompt,
                            run=run,
                            model=app.MODEL,
                            **metrics,
                        )
                        rows.append(row)
                        writer.writerow(row)
                        f.flush()

                        if metrics["call_failed"]:
                            consecutive_failures += 1
                            print(
                                f"[{done}/{total}] {rid} {prompt} run {run}: "
                                f"CALL FAILED. {metrics['errors']}"
                            )
                        else:
                            consecutive_failures = 0
                            print(
                                f"[{done}/{total}] {rid} {prompt} run {run}: "
                                f"json={metrics['valid_json']} "
                                f"schema={metrics['schema_valid']} "
                                f"cases={metrics['num_cases']} "
                                f"time={metrics['time_s']}s"
                            )

                        if consecutive_failures >= MAX_CONSECUTIVE_FAILURES:
                            raise app.OllamaError(
                                f"{MAX_CONSECUTIVE_FAILURES} failed calls in a row. "
                                "Is Ollama still running?"
                            )
    except app.OllamaError as exc:
        print(f"\nError: {exc}\nStopping. Partial results are saved.")
    except KeyboardInterrupt:
        print("\nStopped by user. Partial results are saved.")

    if not rows:
        return 1

    summary = summarize(rows)
    write_summary_csv(out_dir / "summary.csv", summary)
    print_summary(summary)
    print(f"\nSaved to {out_dir}")
    return 0 if done == total else 1


if __name__ == "__main__":
    sys.exit(main())
