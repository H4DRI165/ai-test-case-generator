import json
import sys
import urllib.request
from typing import Any, List, Optional, Tuple

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen2.5:3b"
TIMEOUT_SECONDS = 120
MIN_REQUIREMENT_LENGTH = 10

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

# Prompt v1. Keep this in sync with docs/prompt-design.md.
SYSTEM_PROMPT = """You are a senior QA engineer. Generate software test cases from the requirement provided by the user.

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


def call_ollama(requirement: str) -> str:
    """Send the requirement to Ollama and return the model's raw text reply."""
    payload = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Requirement:\n{requirement}"},
        ],
        "stream": False,
    }

    request = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
        body = json.loads(response.read().decode("utf-8"))

    return body["message"]["content"]


def parse_response(raw: str) -> Tuple[Optional[Any], Optional[str]]:
    """Parse the raw model reply as JSON. Return (data, error_message)."""
    try:
        return json.loads(raw), None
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

        case_id = case.get("test_case_id")
        if case_id is not None:
            if case_id in seen_ids:
                errors.append(f"Duplicate test_case_id: {case_id!r}.")
            seen_ids.add(case_id)

    return errors


def find_warnings(data: dict) -> List[str]:
    """Return non-fatal quality warnings for structurally valid data."""
    warnings: List[str] = []
    present = {case["category"] for case in data["test_cases"]}
    for category in ALLOWED_CATEGORIES:
        if category not in present:
            warnings.append(f"No '{category}' test cases were generated.")
    return warnings


def main() -> None:
    requirement = get_requirement()

    error = validate_requirement(requirement)
    if error:
        print(f"Error: {error}")
        sys.exit(1)

    print("\nGenerating...\n")
    raw = call_ollama(requirement)

    data, parse_error = parse_response(raw)
    if parse_error:
        print(f"Error: {parse_error}")
        print("\n--- Raw model output ---")
        print(raw)
        sys.exit(1)

    errors = validate_response(data)
    if errors:
        print("Error: the response does not match the expected structure:")
        for message in errors:
            print(f"  - {message}")
        print("\n--- Raw model output ---")
        print(raw)
        sys.exit(1)

    print(json.dumps(data, indent=2))

    for message in find_warnings(data):
        print(f"\nWarning: {message}")


if __name__ == "__main__":
    main()
