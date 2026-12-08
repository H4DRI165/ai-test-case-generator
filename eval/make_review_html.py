"""Build one readable HTML review page from an evaluation results folder.

    python eval/make_review_html.py eval/results/<folder>

Reads results.csv (including the manual columns), meta.json and raw/*.txt.
Writes review.html into the same folder. Open it in a browser. Run it again
after editing results.csv to refresh the verdicts.
"""

import csv
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import app  # noqa: E402

STEP_NUMBER = re.compile(r"^\s*\d+[.)]\s*")

LOOK_FOR = {
    "R1": "Password limit 8: look for 7, 8 and 9 characters, with 9 accepted. "
    "A maximum length or complexity rule is invented.",
    "R2": "Username limits 3 and 20 (2/3/4 and 19/20/21). Password limit 8 "
    "(7/8/9). A maximum password length, character rules or a confirmation "
    "email are invented.",
    "R3": "Link valid 30 minutes (29/30/31), single use. New password limit 8 "
    "(7/8/9). Email length limits, domain rules, outages and auto-login are "
    "invented.",
    "R4": "Quantity 1 to 10: look for 0, 1, 2 and 9, 10, 11. Only 0 and 11 "
    "are rejected.",
    "R5": "No limits are stated. A file size, resolution or format limit is "
    "invented unless the assumptions declare it. Rejecting non-image files "
    "is not counted.",
}

CSS = """
:root{--bg:#f4f5f7;--surface:#fff;--ink:#1b2430;--muted:#596273;--line:#d8dde5;
--pos:#17694f;--neg:#a63a2c;--bnd:#2f4fa3;--bad:#a63a2c;--good:#17694f;
--hint:#fff6df;color-scheme:light dark}
@media (prefers-color-scheme:dark){:root{--bg:#14181f;--surface:#1c222c;
--ink:#e6e9ef;--muted:#9aa4b5;--line:#2e3644;--pos:#5fc29f;--neg:#ee8d7f;
--bnd:#8fa8ee;--bad:#ee8d7f;--good:#5fc29f;--hint:#2b2616}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);
font:15px/1.5 system-ui,"Segoe UI",sans-serif}
.wrap{max-width:1100px;margin:0 auto;padding:16px}
header.top{display:flex;flex-wrap:wrap;gap:12px;align-items:center;
justify-content:space-between;padding:8px 0 16px}
header.top h1{font-size:20px;margin:0}
nav a{margin-right:12px;color:var(--bnd);font-weight:600;text-decoration:none}
nav a:hover{text-decoration:underline}
button{font:inherit;padding:4px 10px;border:1px solid var(--line);
background:var(--surface);color:var(--ink);border-radius:4px;cursor:pointer}
button:focus-visible,summary:focus-visible,a:focus-visible{
outline:2px solid var(--bnd);outline-offset:2px}
.req-head{position:sticky;top:0;z-index:2;background:var(--bg);
border-bottom:2px solid var(--ink);padding:10px 0;margin-top:28px}
.req-head h2{margin:0 0 4px;font-size:17px}
.req-head p{margin:2px 0;max-width:80ch}
.look{background:var(--hint);padding:6px 10px;border-left:3px solid var(--bnd)}
details.run{background:var(--surface);border:1px solid var(--line);margin:10px 0}
details.run>summary{cursor:pointer;padding:8px 12px;display:flex;
flex-wrap:wrap;gap:4px 14px;align-items:baseline}
summary .id{font:600 14px ui-monospace,Consolas,monospace}
.chip{color:var(--muted)}
.chip.good{color:var(--good);font-weight:600}
.chip.bad{color:var(--bad);font-weight:600}
.body{padding:4px 12px 12px;border-top:1px solid var(--line)}
.note{background:var(--hint);padding:6px 10px;margin:8px 0;max-width:90ch}
.assume{color:var(--muted);margin:8px 0}
.scroll{overflow-x:auto}
table{border-collapse:collapse;width:100%;min-width:720px}
th,td{text-align:left;vertical-align:top;padding:8px;border-top:1px solid var(--line)}
th{font-weight:600;color:var(--muted);border-top:0}
td.id{font:600 13px ui-monospace,Consolas,monospace;white-space:nowrap}
.cat{font-weight:600}
.cat-positive{color:var(--pos)}
.cat-negative{color:var(--neg)}
.cat-boundary{color:var(--bnd)}
.pri{color:var(--muted);font-size:13px}
.pre{color:var(--muted);font-size:13px;margin-top:4px}
ol{margin:0;padding-left:18px}
.invalid{color:var(--bad);margin:8px 0}
@media (max-width:640px){.wrap{padding:10px}}
"""

SCRIPT = """
function setAll(open){
  document.querySelectorAll('details.run').forEach(function(d){d.open=open;});
}
"""


def esc(value) -> str:
    return html.escape(str(value), quote=True)


def chip(text: str, kind: str = "") -> str:
    return f'<span class="chip {kind}">{esc(text)}</span>'


def verdict_chips(row: dict) -> str:
    chips = []
    boundary = (row.get("boundary_correct") or "").strip()
    if boundary:
        kind = {"Y": "good", "N": "bad"}.get(boundary, "")
        chips.append(chip(f"boundary correct: {boundary}", kind))
    for label, key in (("duplicates", "duplicates"), ("invented", "invented_cases")):
        value = (row.get(key) or "").strip()
        if value != "":
            chips.append(chip(f"{label}: {value}", "" if value == "0" else "bad"))
    return "".join(chips) or chip("not reviewed")


def render_cases(cases: list) -> str:
    rows = []
    for case in cases:
        steps = "".join(
            f"<li>{esc(STEP_NUMBER.sub('', step))}</li>" for step in case["steps"]
        )
        rows.append(
            "<tr>"
            f"<td class='id'>{esc(case['test_case_id'])}</td>"
            f"<td><span class='cat cat-{esc(case['category'].lower())}'>"
            f"{esc(case['category'])}</span><br>"
            f"<span class='pri'>{esc(case['priority'])}</span></td>"
            f"<td><strong>{esc(case['scenario'])}</strong>"
            f"<div class='pre'>Pre: {esc(case['preconditions'])}</div></td>"
            f"<td><ol>{steps}</ol></td>"
            f"<td>{esc(case['expected_result'])}</td>"
            "</tr>"
        )
    return (
        "<div class='scroll'><table><thead><tr>"
        "<th>ID</th><th>Category</th><th>Scenario</th><th>Steps</th>"
        "<th>Expected</th></tr></thead><tbody>"
        + "".join(rows)
        + "</tbody></table></div>"
    )


def render_run(row: dict, folder: Path) -> str:
    run_id = row["run_id"]
    raw_path = folder / "raw" / f"{run_id}.txt"
    raw = raw_path.read_text(encoding="utf-8") if raw_path.exists() else ""
    data, errors = app.check_response(raw)

    head = f'<span class="id">{esc(run_id)}</span>' + chip(f"prompt {row['prompt']}")
    if data is None:
        head += chip("schema invalid", "bad")
        body = f'<p class="invalid">{esc(" | ".join(errors))}</p>'
    else:
        head += chip(f"{len(data['test_cases'])} cases")
        assumptions = " | ".join(data["assumptions"]) or "none"
        body = (
            f'<p class="assume"><strong>Assumptions:</strong> {esc(assumptions)}</p>'
            + render_cases(data["test_cases"])
        )

    head += verdict_chips(row)
    note = (row.get("notes") or "").strip()
    note_html = (
        f'<p class="note"><strong>Reviewer note:</strong> {esc(note)}</p>'
        if note
        else ""
    )
    return (
        f'<details class="run"><summary>{head}</summary>'
        f'<div class="body">{note_html}{body}</div></details>'
    )


def main() -> None:
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)

    folder = Path(sys.argv[1])
    meta = json.loads((folder / "meta.json").read_text(encoding="utf-8"))
    with open(folder / "results.csv", newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))

    by_requirement: dict = {}
    for row in rows:
        by_requirement.setdefault(row["requirement"], []).append(row)

    nav = "".join(f'<a href="#{esc(r)}">{esc(r)}</a>' for r in by_requirement)
    parts = [
        "<!doctype html><html lang='en'><head><meta charset='utf-8'>",
        "<meta name='viewport' content='width=device-width, initial-scale=1'>",
        f"<title>Evaluation review</title><style>{CSS}</style></head><body>",
        "<div class='wrap'><header class='top'>",
        f"<h1>Evaluation review ({esc(meta['model'])})</h1>",
        f"<nav>{nav}</nav>",
        "<div><button onclick='setAll(true)'>Expand all</button> ",
        "<button onclick='setAll(false)'>Collapse all</button></div></header>",
    ]

    for rid, items in by_requirement.items():
        parts.append(
            f'<section id="{esc(rid)}"><div class="req-head"><h2>{esc(rid)}</h2>'
            f"<p>{esc(meta['requirements'][rid])}</p>"
        )
        if rid in LOOK_FOR:
            parts.append(
                f'<p class="look"><strong>Look for:</strong> {esc(LOOK_FOR[rid])}</p>'
            )
        parts.append("</div>")
        parts.extend(render_run(item, folder) for item in items)
        parts.append("</section>")

    parts.append(f"</div><script>{SCRIPT}</script></body></html>")

    out = folder / "review.html"
    out.write_text("\n".join(parts), encoding="utf-8")
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
