import json
import sys
import urllib.request
from typing import Optional

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen2.5:3b"
TIMEOUT_SECONDS = 120
MIN_REQUIREMENT_LENGTH = 10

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


def main() -> None:
    requirement = get_requirement()

    error = validate_requirement(requirement)
    if error:
        print(f"Error: {error}")
        sys.exit(1)

    print("\nGenerating...\n")
    result = call_ollama(requirement)
    print(result)


if __name__ == "__main__":
    main()
