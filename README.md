# AI Test Case Generator

Turns natural-language software requirements into structured QA test cases using LLMs. The project is growing from a single-file CLI into a small full-stack AI application (API, database, RAG, multi-agent workflow, web UI), built with **free and open-source tools only**.

> **Status:** In development. Phases 1-2 (CLI, structured output, validation, retry) are done. Phase 3 (MVP baseline and evaluation) is next. See [Current Status](#current-status) and the [roadmap](docs/roadmap.md).

## Why this project

A first version using a small local model produced valid JSON, but the *content* had problems: invented rules, near-duplicate cases, and missing boundary tests. Each later phase targets one of those measured problems:

| Observed problem | Planned fix | Phase |
|---|---|---|
| Fragile, hand-written JSON validation | Pydantic models and schema-constrained output | 4 |
| Invented rules not in the requirement | RAG: ground test cases in retrieved spec passages | 6 |
| Duplicates, wrong limits, missing boundaries | Multi-agent workflow (generator, reviewer, coverage and dedupe tools) | 7 |

Every phase is evaluated against the same sample requirements, so the effect of each change is measured, not assumed. See [evaluation](docs/evaluation.md).

## Demo

```text
$ python app.py
Enter requirement: Users log in with email and password. Password must be at least 8 characters.

[TODO: paste real terminal output or add a screenshot here]
```

## Features

**Available now (CLI)**

- Generates **Positive, Negative, and Boundary** test cases from a plain-text requirement
- Returns **structured JSON** (scenario, preconditions, steps, expected result, priority)
- Lists **assumptions** the model made when the requirement was incomplete
- Runs fully **offline** using a local model (Ollama + Qwen 2.5 3B)
- Validates input, strips markdown fences from model output, validates the JSON structure, and retries once with the validation errors if the reply is invalid

**Planned (see [roadmap](docs/roadmap.md))**

- JSON and CSV export
- REST API (FastAPI) with switchable LLM providers (local and free hosted)
- Persistence in PostgreSQL
- RAG over uploaded requirement or spec documents (pgvector)
- Multi-agent generation and review (LangGraph) with tool calling
- React web UI
- Workflow automation (n8n), scheduled evaluation runs, CI
- Docker Compose deployment

## Tech Stack

| Layer | Now | Planned |
|---|---|---|
| Language | Python (standard library only) | Python 3.x, FastAPI, Pydantic |
| LLM | Ollama, `qwen2.5:3b` | Ollama (3B/7B) plus free hosted APIs behind one provider interface |
| Storage | None | PostgreSQL + pgvector |
| Retrieval | None | Local embeddings, vector search |
| Agents | None | LangGraph |
| Frontend | None | React (Vite) |
| Automation | None | n8n, scheduled jobs |
| Ops | None | Docker Compose, GitHub Actions |

## Cost

**The project is designed to run at $0.** Ollama runs locally, and the hosted LLM APIs used for comparison are free tiers that need no payment. Paid providers (OpenAI, Claude) and a rented VPS are optional extras, never required. Details are in [architecture](docs/architecture.md#cost-policy).

## Quick Start (current CLI)

**Requirements:** Python [TODO: tested version]+, [Ollama](https://ollama.com)

```bash
git clone [your-repo-url]
cd ai-test-case-generator
ollama pull qwen2.5:3b
python app.py            # readable output
# python app.py --json   # raw JSON output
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

| Phase | Scope | Status |
|---|---|---|
| 1 | CLI + Ollama call | Done |
| 2 | Structured JSON, validation, retry, input validation | Done |
| 3 | Export, Ollama error handling, tests, baseline evaluation, prompt v2 | Next |
| 4 | Package, Pydantic, FastAPI, provider abstraction | Planned |
| 5 | PostgreSQL + Docker Compose | Planned |
| 6 | RAG | Planned |
| 7 | Multi-agent (LangGraph) | Planned |
| 8 | React UI | Planned |
| 9 | Automation, scheduling, CI | Planned |
| 10 | Deployment and polish | Planned |

## Key Results

Full evaluation is not done yet. Pilot only (prompt v1, login requirement, 6 runs, `qwen2.5:3b`):

- 6/6 responses were valid, schema-valid JSON
- Boundary cases appeared in only 2/6 runs
- Invented or wrong content appeared in 6/6 runs
- Near-duplicate test cases appeared in 3/6 runs

[TODO: replace with results across R1-R5 and each configuration once Phase 3 and later phases are evaluated. See [docs/evaluation.md](docs/evaluation.md).]

## Limitations

- Small models mean quality varies; outputs can contain duplicates or wrong assumptions.
- Priorities are suggestions, not risk assessments.
- Generated tests are **not executed** and must be reviewed by a human QA engineer.
- Free hosted API tiers have rate limits that change over time; results depend on the provider and model used.

## Documentation

- [Roadmap](docs/roadmap.md)
- [Architecture](docs/architecture.md)
- [Data model](docs/data-model.md)
- [Prompt design](docs/prompt-design.md)
- [Evaluation](docs/evaluation.md)
- [Learning plan](docs/learning-plan.md)

## License

MIT (a `LICENSE` file is still to be added; see roadmap Phase 10)
