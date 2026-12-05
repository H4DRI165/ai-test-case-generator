import json
import urllib.request

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen2.5:3b"
TIMEOUT_SECONDS = 120

# Temporary prompt for Phase 1. It is replaced by the real prompt in Step 2.2.
SYSTEM_PROMPT = (
    "You are a senior QA engineer. "
    "Write software test cases for the requirement provided by the user."
)


def get_requirement() -> str:
    """Ask the user for a software requirement and return it."""
    return input("Enter requirement: ").strip()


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
    print("\nGenerating... (this can take a while on a laptop)\n")
    result = call_ollama(requirement)
    print(result)


if __name__ == "__main__":
    main()
