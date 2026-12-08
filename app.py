import argparse
import csv
import json
import re
import socket
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen2.5:3b"
TIMEOUT_SECONDS = 120
MIN_REQUIREMENT_LENGTH = 10
MAX_RETRIES = 1

ALLOWED_CATEGORIES = ("Positive", "Negative", "Boundary")
ALLOWED_PRIORITIES = ("Low", "Medium", "High")
REQUIRED_TEST_CASE_FIELDS = (
    "test_case_id",
    "category",
    "scenario",
    "preconditions",
    "steps",
    "expected_result",
    "priority",
)

# Prompts. Keep these in sync with docs/prompt-design.md.
# v1 is the original draft, kept only so the baseline can be measured.
PROMPT_V1 = """You are a senior QA engineer. Generate software test cases from the requirement provided by the user.

Rules:
- Cover Positive, Negative, and Boundary scenarios where the requirement supports them.
- Base test cases only on the stated requirement. Do not invent features.
- If the requirement is ambiguous or incomplete, list your assumptions in the "assumptions" field.
- Use "High", "Medium", or "Low" for priority.
- Each test case must be specific and executable by a manual tester.
- Return ONLY valid JSON. Do not include explanations or markdown.

Use exactly this structure:
{
  "assumptions": ["string"],
  "test_cases": [
    {
      "test_case_id": "TC001",
      "category": "Positive | Negative | Boundary",
      "scenario": "string",
      "preconditions": "string",
      "steps": ["string"],
      "expected_result": "string",
      "priority": "High | Medium | Low"
    }
  ]
}"""

# v2: category definitions, three boundary cases per limit, stricter
# no-invention rule, distinct-cases rule. Not yet evaluated.
PROMPT_V2 = """You are a senior QA engineer. Generate software test cases from the requirement provided by the user.

Categories (choose by purpose, never by outcome):
- Positive: valid input or normal usage. The action succeeds.
- Negative: invalid input or a failure path. The system rejects it or shows an error.
- Boundary: a value exactly at a limit, or one step either side of it. A Boundary case can succeed or fail.

Rules:
- Generate between 6 and 10 test cases, covering all three categories.
- First find every limit in the requirement. "At least 8" or "minimum 8" means the limit is 8. "At most 20" or "up to 20" means the limit is 20. For each limit, write three Boundary cases: one value just below the limit, one exactly at the limit, and one just above it. Example: for "name must be at most 30 characters", test 29, 30 and 31 characters.
- If the requirement states no limit, write no Boundary cases.
- Use only facts stated in the requirement. Do not invent rules, limits, fields or features. If only a minimum is stated, do not test a maximum.
- If something needed is not stated, write your assumption in the "assumptions" field.
- Every test case must check something different. No duplicates or rewordings of the same check.
- Steps are plain sentences without numbers. Each test case must be specific enough for a manual tester to execute, with concrete example values.
- Priority: High for core success and the most important failures, Medium for ordinary validation, Low for minor edge cases. Do not give every test case the same priority.
- Return ONLY valid JSON. Do not include explanations or markdown.

Use exactly this structure:
{
  "assumptions": ["string"],
  "test_cases": [
    {
      "test_case_id": "TC001",
      "category": "Positive | Negative | Boundary",
      "scenario": "string",
      "preconditions": "string",
      "steps": ["string"],
      "expected_result": "string",
      "priority": "High | Medium | Low"
    }
  ]
}"""

PROMPTS = {"v1": PROMPT_V1, "v2": PROMPT_V2}
DEFAULT_PROMPT_VERSION = "v2"

# JSON schema sent to Ollama's "format" field with --schema.
# Built from the validator constants so the two cannot drift apart.
RESPONSE_SCHEMA = {
    "type": "object",
    "properties": {
        "assumptions": {"type": "array", "items": {"type": "string"}},
        "test_cases": {
            "type": "array",
            "minItems": 1,
            "items": {
                "type": "object",
                "properties": {
                    "test_case_id": {"type": "string"},
                    "category": {"type": "string", "enum": list(ALLOWED_CATEGORIES)},
                    "scenario": {"type": "string"},
                    "preconditions": {"type": "string"},
                    "steps": {
                        "type": "array",
                        "minItems": 1,
                        "items": {"type": "string"},
                    },
                    "expected_result": {"type": "string"},
                    "priority": {"type": "string", "enum": list(ALLOWED_PRIORITIES)},
                },
                "required": list(REQUIRED_TEST_CASE_FIELDS),
            },
        },
    },
    "required": ["assumptions", "test_cases"],
}


def get_requirement() -> str:
    """Ask the user for a software requirement and return it."""
    return input("Enter requirement: ").strip()


def validate_requirement(requirement: str) -> Optional[str]:
    """Return an error message if the requirement is unusable, else None."""
    if not requirement:
        return "Requirement cannot be empty."
    if len(requirement) < MIN_REQUIREMENT_LENGTH:
        return (
            f"Requirement is too short ({len(requirement)} characters). "
            f"Please write at least {MIN_REQUIREMENT_LENGTH} characters."
        )
    return None


def build_messages(
    requirement: str, prompt_version: str = DEFAULT_PROMPT_VERSION
) -> List[Dict[str, str]]:
    """Build the chat messages (system prompt + user requirement)."""
    return [
        {"role": "system", "content": PROMPTS[prompt_version]},
        {"role": "user", "content": f"Requirement:\n{requirement}"},
    ]


class OllamaError(Exception):
    """Raised when Ollama cannot be reached or returns an unusable reply."""


def _read_http_error(exc: urllib.error.HTTPError) -> str:
    """Return the error text from an Ollama HTTP error body, if there is one."""
    try:
        text = exc.read().decode("utf-8", errors="replace")
    except Exception:
        return ""
    try:
        parsed = json.loads(text)
    except json.JSONDecodeError:
        return text.strip()
    if isinstance(parsed, dict) and isinstance(parsed.get("error"), str):
        return parsed["error"]
    return text.strip()


def _timeout_error() -> OllamaError:
    return OllamaError(
        f"Request timed out after {TIMEOUT_SECONDS} seconds. "
        "The model may still be loading, or the machine is busy. "
        "Try again, or raise TIMEOUT_SECONDS in app.py."
    )


def call_ollama(
    messages: List[Dict[str, str]], response_format: Optional[dict] = None
) -> str:
    """Send chat messages to Ollama and return the model's raw text reply.

    If response_format (a JSON schema) is given, Ollama constrains the output to it.
    """
    payload: Dict[str, Any] = {
        "model": MODEL,
        "messages": messages,
        "stream": False,
    }
    if response_format is not None:
        payload["format"] = response_format

    request = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
            body = json.loads(response.read().decode("utf-8"))
        return body["message"]["content"]
    except urllib.error.HTTPError as exc:
        detail = _read_http_error(exc)
        if exc.code == 404 and "not found" in detail.lower():
            raise OllamaError(
                f"Model '{MODEL}' is not downloaded. Run: ollama pull {MODEL}"
            ) from exc
        raise OllamaError(
            f"Ollama returned HTTP {exc.code}: {detail or exc.reason}"
        ) from exc
    except urllib.error.URLError as exc:
        if isinstance(exc.reason, (socket.timeout, TimeoutError)):
            raise _timeout_error() from exc
        raise OllamaError(
            f"Cannot connect to Ollama at {OLLAMA_URL}. "
            "Start it (open the Ollama app or run: ollama serve) and try again."
        ) from exc
    except (socket.timeout, TimeoutError) as exc:
        raise _timeout_error() from exc
    except (ValueError, KeyError, TypeError) as exc:
        raise OllamaError("Ollama returned a reply in an unexpected format.") from exc
    except OSError as exc:
        raise OllamaError(f"Connection to Ollama failed: {exc}") from exc


def clean_response(raw: str) -> str:
    """Remove markdown fences and any text around the JSON object."""
    text = raw.strip()

    # Whole reply wrapped in a fence, with or without a "json" label.
    fenced = re.match(r"^```(?:json)?\s*(.*?)\s*```$", text, re.DOTALL | re.IGNORECASE)
    if fenced:
        text = fenced.group(1).strip()

    # Fallback: keep only the part from the first "{" to the last "}".
    if not text.startswith("{"):
        start = text.find("{")
        end = text.rfind("}")
        if start != -1 and end > start:
            text = text[start : end + 1]

    return text


def parse_response(raw: str) -> Tuple[Optional[Any], Optional[str]]:
    """Clean and parse the raw model reply as JSON. Return (data, error_message)."""
    try:
        return json.loads(clean_response(raw)), None
    except json.JSONDecodeError as exc:
        return None, f"Response is not valid JSON ({exc})."


def validate_response(data: Any) -> List[str]:
    """Check the parsed JSON against the data model. Return a list of errors."""
    errors: List[str] = []

    if not isinstance(data, dict):
        return ["Top-level JSON value must be an object."]

    # assumptions: required, list of strings, may be empty
    assumptions = data.get("assumptions")
    if assumptions is None:
        errors.append("Missing field: 'assumptions'.")
    elif not isinstance(assumptions, list) or not all(
        isinstance(item, str) for item in assumptions
    ):
        errors.append("'assumptions' must be a list of strings.")

    # test_cases: required, non-empty list
    test_cases = data.get("test_cases")
    if test_cases is None:
        errors.append("Missing field: 'test_cases'.")
        return errors
    if not isinstance(test_cases, list) or not test_cases:
        errors.append("'test_cases' must be a non-empty list.")
        return errors

    seen_ids = set()
    for index, case in enumerate(test_cases, start=1):
        label = f"test_cases[{index}]"

        if not isinstance(case, dict):
            errors.append(f"{label} must be an object.")
            continue

        missing = [f for f in REQUIRED_TEST_CASE_FIELDS if f not in case]
        if missing:
            errors.append(f"{label} is missing: {', '.join(missing)}.")

        if case.get("category") not in ALLOWED_CATEGORIES:
            errors.append(
                f"{label} has invalid category {case.get('category')!r} "
                f"(allowed: {', '.join(ALLOWED_CATEGORIES)})."
            )

        if case.get("priority") not in ALLOWED_PRIORITIES:
            errors.append(
                f"{label} has invalid priority {case.get('priority')!r} "
                f"(allowed: {', '.join(ALLOWED_PRIORITIES)})."
            )

        steps = case.get("steps")
        if "steps" in case and (
            not isinstance(steps, list)
            or not steps
            or not all(isinstance(s, str) for s in steps)
        ):
            errors.append(f"{label} 'steps' must be a non-empty list of strings.")

        for field in ("scenario", "preconditions", "expected_result"):
            if field in case and not isinstance(case[field], str):
                errors.append(f"{label} '{field}' must be a string.")

        if "test_case_id" in case:
            case_id = case["test_case_id"]
            if not isinstance(case_id, str) or not case_id.strip():
                errors.append(f"{label} 'test_case_id' must be a non-empty string.")
            elif case_id in seen_ids:
                errors.append(f"Duplicate test_case_id: {case_id!r}.")
            else:
                seen_ids.add(case_id)

    return errors


def check_response(raw: str) -> Tuple[Optional[dict], List[str]]:
    """Parse and validate a raw reply. Return (data, errors); data is None on failure."""
    data, parse_error = parse_response(raw)
    if parse_error:
        return None, [parse_error]

    errors = validate_response(data)
    if errors:
        return None, errors

    return data, []


def find_warnings(data: dict) -> List[str]:
    """Return non-fatal quality warnings for structurally valid data."""
    warnings: List[str] = []
    present = {case["category"] for case in data["test_cases"]}
    for category in ALLOWED_CATEGORIES:
        if category not in present:
            warnings.append(f"No '{category}' test cases were generated.")
    return warnings


def format_test_cases(data: dict) -> str:
    """Render validated test case data as readable text."""
    divider = "=" * 60
    lines: List[str] = []

    assumptions = data["assumptions"]
    if assumptions:
        lines.append("Assumptions:")
        for item in assumptions:
            lines.append(f"  - {item}")
        lines.append("")

    counts = {category: 0 for category in ALLOWED_CATEGORIES}
    for case in data["test_cases"]:
        counts[case["category"]] += 1
    summary = ", ".join(f"{count} {name}" for name, count in counts.items())
    lines.append(f"Test cases ({len(data['test_cases'])}): {summary}")
    lines.append("")

    for case in data["test_cases"]:
        lines.append(divider)
        lines.append(
            f"{case['test_case_id']} | {case['category']} | "
            f"Priority: {case['priority']}"
        )
        lines.append(divider)
        lines.append(f"Scenario:      {case['scenario']}")
        lines.append(f"Preconditions: {case['preconditions']}")
        lines.append("Steps:")
        for number, step in enumerate(case["steps"], start=1):
            step_text = re.sub(r"^\s*\d+[.)]\s*", "", step)
            lines.append(f"  {number}. {step_text}")
        lines.append(f"Expected:      {case['expected_result']}")
        lines.append("")

    return "\n".join(lines)


CSV_COLUMNS = (
    "test_case_id",
    "category",
    "scenario",
    "preconditions",
    "steps",
    "expected_result",
    "priority",
)


def _csv_safe(value: str) -> str:
    """Neutralise spreadsheet formulas: model output is untrusted text."""
    if value and value[0] in ("=", "+", "-", "@", "\t", "\r"):
        return "'" + value
    return value


def _steps_text(steps: List[str]) -> str:
    """Join steps into one numbered, multi-line cell."""
    cleaned = [re.sub(r"^\s*\d+[.)]\s*", "", step) for step in steps]
    return "\n".join(f"{number}. {text}" for number, text in enumerate(cleaned, 1))


def export_json(data: dict, path: str) -> None:
    """Write validated data (assumptions + test cases) to a JSON file."""
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=2, ensure_ascii=False)
        file.write("\n")


def export_csv(data: dict, path: str) -> None:
    """Write the test cases to a CSV file, one row per test case."""
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    # utf-8-sig adds a BOM so Excel on Windows detects UTF-8.
    with target.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=CSV_COLUMNS)
        writer.writeheader()
        for case in data["test_cases"]:
            row = {name: case[name] for name in CSV_COLUMNS}
            row["steps"] = _steps_text(case["steps"])
            writer.writerow({k: _csv_safe(str(v)) for k, v in row.items()})


def generate_test_cases(
    requirement: str,
    prompt_version: str = DEFAULT_PROMPT_VERSION,
    use_schema: bool = False,
) -> Tuple[Optional[dict], List[str], str]:
    """Call the model, retrying with the validation errors if the reply is invalid.

    Returns (data, errors, last_raw_reply). data is None if every attempt failed.
    """
    messages = build_messages(requirement, prompt_version)
    raw = ""
    errors: List[str] = []

    for attempt in range(MAX_RETRIES + 1):
        if attempt > 0:
            print(f"Response was invalid. Retrying ({attempt}/{MAX_RETRIES})...\n")
            problems = "\n".join(f"- {message}" for message in errors)
            messages = messages + [
                {"role": "assistant", "content": raw},
                {
                    "role": "user",
                    "content": (
                        "Your previous reply was rejected for these reasons:\n"
                        f"{problems}\n\n"
                        "Return the corrected JSON only, using exactly the required "
                        "structure. No explanations or markdown."
                    ),
                },
            ]

        if use_schema:
            raw = call_ollama(messages, response_format=RESPONSE_SCHEMA)
        else:
            raw = call_ollama(messages)
        data, errors = check_response(raw)
        if data is not None:
            return data, [], raw

    return None, errors, raw


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate QA test cases from a requirement."
    )
    parser.add_argument("--json", action="store_true", help="print raw JSON")
    parser.add_argument(
        "--schema",
        action="store_true",
        help="constrain model output with a JSON schema (Ollama format field)",
    )
    parser.add_argument(
        "--export-json", metavar="FILE", help="save assumptions and test cases as JSON"
    )
    parser.add_argument("--export-csv", metavar="FILE", help="save test cases as CSV")
    parser.add_argument(
        "--prompt",
        choices=sorted(PROMPTS),
        default=DEFAULT_PROMPT_VERSION,
        help=f"prompt version (default: {DEFAULT_PROMPT_VERSION})",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    requirement = get_requirement()

    error = validate_requirement(requirement)
    if error:
        print(f"Error: {error}")
        sys.exit(1)

    mode = ", schema-constrained" if args.schema else ""
    print(f"\nGenerating (prompt {args.prompt}{mode})...\n")
    try:
        data, errors, raw = generate_test_cases(
            requirement, args.prompt, use_schema=args.schema
        )
    except OllamaError as exc:
        print(f"Error: {exc}")
        sys.exit(1)

    if data is None:
        print("Error: could not get a valid response from the model:")
        for message in errors:
            print(f"  - {message}")
        print("\n--- Last raw model output ---")
        print(raw)
        sys.exit(1)

    if args.json:
        print(json.dumps(data, indent=2))
    else:
        print(format_test_cases(data))

    for message in find_warnings(data):
        print(f"\nWarning: {message}")

    try:
        if args.export_json:
            export_json(data, args.export_json)
            print(f"Saved JSON: {args.export_json}", file=sys.stderr)
        if args.export_csv:
            export_csv(data, args.export_csv)
            print(f"Saved CSV: {args.export_csv}", file=sys.stderr)
    except OSError as exc:
        print(f"Error: could not write export file: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
