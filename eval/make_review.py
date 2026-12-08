"""Merge the raw replies of one evaluation run into a readable review file.

    python eval/make_review.py eval/results/<folder>            # all requirements
    python eval/make_review.py eval/results/<folder> R1 R4      # selected ones

Writes review.md (or review_R1_R4.md) into the results folder.
"""

import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import app  # noqa: E402


def render_run(run_id: str, raw: str) -> list[str]:
    lines = [f"### {run_id}"]
    data, errors = app.check_response(raw)
    if data is None:
        lines.append(f"SCHEMA INVALID: {' | '.join(errors)}")
        return lines

    if data["assumptions"]:
        lines.append("Assumptions: " + " | ".join(data["assumptions"]))
    else:
        lines.append("Assumptions: (none)")

    for case in data["test_cases"]:
        lines.append(
            f"- {case['test_case_id']} [{case['category']}, {case['priority']}] "
            f"{case['scenario']}"
        )
        lines.append(f"  pre: {case['preconditions']}")
        lines.append(f"  steps: {' / '.join(case['steps'])}")
        lines.append(f"  expected: {case['expected_result']}")
    return lines


def main() -> None:
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)

    folder = Path(sys.argv[1])
    wanted = set(sys.argv[2:])

    meta = json.loads((folder / "meta.json").read_text(encoding="utf-8"))
    with open(folder / "results.csv", newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))

    out: list[str] = []
    current = None
    for row in rows:
        rid = row["requirement"]
        if wanted and rid not in wanted:
            continue
        if rid != current:
            current = rid
            out.append(f"## {rid}: {meta['requirements'][rid]}")
            out.append("")
        raw = (folder / "raw" / f"{row['run_id']}.txt").read_text(encoding="utf-8")
        out.extend(render_run(row["run_id"], raw))
        out.append("")

    name = "review_" + "_".join(sorted(wanted)) + ".md" if wanted else "review.md"
    path = folder / name
    path.write_text("\n".join(out), encoding="utf-8")
    print(f"Wrote {path}")


if __name__ == "__main__":
    main()
