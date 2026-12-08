import csv
import json

from app import CSV_COLUMNS, export_csv, export_json

SAMPLE = {
    "assumptions": ["A registered user account exists."],
    "test_cases": [
        {
            "test_case_id": "TC001",
            "category": "Positive",
            "scenario": "Login with valid credentials",
            "preconditions": "A registered user account exists.",
            "steps": ["Open the login page.", "2. Enter valid email.", "Click Login."],
            "expected_result": "User sees the dashboard.",
            "priority": "High",
        },
        {
            "test_case_id": "TC002",
            "category": "Negative",
            "scenario": "=1+1",
            "preconditions": "None, café ✓",
            "steps": ["Enter a wrong password."],
            "expected_result": "Error shown.",
            "priority": "Medium",
        },
    ],
}


def read_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


def test_export_json_round_trip(tmp_path):
    path = tmp_path / "out.json"
    export_json(SAMPLE, str(path))
    assert json.loads(path.read_text(encoding="utf-8")) == SAMPLE


def test_export_json_keeps_unicode(tmp_path):
    path = tmp_path / "out.json"
    export_json(SAMPLE, str(path))
    assert "café ✓" in path.read_text(encoding="utf-8")


def test_export_creates_parent_folders(tmp_path):
    path = tmp_path / "a" / "b" / "out.csv"
    export_csv(SAMPLE, str(path))
    assert path.exists()


def test_export_csv_header_and_row_count(tmp_path):
    path = tmp_path / "out.csv"
    export_csv(SAMPLE, str(path))
    rows = read_csv(path)
    assert len(rows) == 2
    assert tuple(rows[0].keys()) == CSV_COLUMNS


def test_export_csv_steps_numbered_without_double_numbers(tmp_path):
    path = tmp_path / "out.csv"
    export_csv(SAMPLE, str(path))
    steps = read_csv(path)[0]["steps"]
    assert steps == "1. Open the login page.\n2. Enter valid email.\n3. Click Login."


def test_export_csv_neutralises_formulas(tmp_path):
    path = tmp_path / "out.csv"
    export_csv(SAMPLE, str(path))
    assert read_csv(path)[1]["scenario"] == "'=1+1"


def test_export_csv_keeps_unicode(tmp_path):
    path = tmp_path / "out.csv"
    export_csv(SAMPLE, str(path))
    assert read_csv(path)[1]["preconditions"] == "None, café ✓"


def test_export_csv_does_not_change_input(tmp_path):
    path = tmp_path / "out.csv"
    export_csv(SAMPLE, str(path))
    assert SAMPLE["test_cases"][1]["scenario"] == "=1+1"
