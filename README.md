# AI Test Case Generator

A Python CLI tool that turns natural-language software requirements into structured QA test cases using a locally hosted LLM (Ollama + Qwen 2.5 3B). No cloud API key or per-request cost.

> **Status:** MVP in development. See [Current Status](#current-status).

## Demo

```text
$ python app.py
Enter requirement: Users log in with email and password. Password must be at least 8 characters.

[paste real terminal output or add a screenshot here]
```

## Features

- Generates **Positive, Negative, and Boundary** test cases from a plain-text requirement
- Returns **structured JSON** (scenario, preconditions, steps, expected result, priority)
- Lists **assumptions** the model made when the requirement was incomplete
- Runs fully **offline** using a local model
- Validates input, strips markdown fences from model output, validates the JSON structure, and retries once with the validation errors if the reply is invalid

## Quick Start

**Requirements:** Python [tested version]+, [Ollama](https://ollama.com)

```bash
git clone [your-repo-url]
cd ai-test-case-generator
ollama pull qwen2.5:3b
python app.py
```

## Example Output

```json
{
  "assumptions": ["A registered user account already exists."],
  "test_cases": [
    {
      "test_case_id": "TC001",
      "category": "Positive",
      "scenario": "Login with valid credentials",
      "preconditions": "A registered user account exists.",
      "steps": ["Open the login page.", "Enter a valid email.", "Enter the correct password.", "Click Login."],
      "expected_result": "The user is redirected to the dashboard.",
      "priority": "High"
    }
  ]
}
```

## Current Status

| Feature | Status |
|---|---|
| CLI requirement input | Done |
| Test case generation via Ollama | Done |
| Structured JSON output | Done |
| Output validation and error handling | In progress (input and JSON validation, retry done; Ollama connection errors planned) |
| CSV / JSON export | Planned |

## Key Results

[Fill in after evaluation, e.g. "Tested on 5 requirements: 4/5 returned valid JSON on first attempt; average generation time ~X s on [hardware]." Details in [docs/evaluation.md](docs/evaluation.md).]

## Limitations

- A small 3B model means quality varies; outputs can contain duplicates or wrong assumptions.
- Priorities are suggestions, not risk assessments.
- Generated tests are **not executed** and must be reviewed by a human QA engineer.

## Documentation

- [Architecture](docs/architecture.md)
- [Data model](docs/data-model.md)
- [Prompt design](docs/prompt-design.md)
- [Evaluation](docs/evaluation.md)
- [Roadmap](docs/roadmap.md)

## License

MIT