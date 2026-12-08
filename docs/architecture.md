# Architecture

This document describes how the AI Test Case Generator is structured, how it will evolve, and why key technical choices were made. Sections are marked **Current** (implemented) or **Planned** (with the roadmap phase).

## Overview

The project starts as a Python CLI that sends a software requirement to a local LLM and validates the structured reply. It evolves into a small full-stack application: web UI, REST API, database, RAG, and a multi-agent workflow.

## Current Architecture (Phases 1-2)

```mermaid
flowchart TD
    A[User] --> B[Python CLI]
    B --> C[Input Validation]
    C --> D[Prompt Construction]
    D --> E[Ollama HTTP API]
    E --> F[Qwen 2.5 3B]
    F --> E
    E --> G[Raw Model Response]
    G --> H[JSON Parsing and Validation]
    H -->|invalid, retry once| D
    H --> I[Output Display]
```

| Component | Responsibility |
|---|---|
| Python CLI (`app.py`) | User interaction and orchestration |
| Input validation | Rejects empty or too-short requirements |
| Prompt construction | System prompt plus the requirement |
| Ollama HTTP API (`/api/chat`, `stream: false`) | Local access to the model |
| JSON parsing and validation | Strips fences, parses JSON, checks the structure |
| Retry | One retry that sends the model its reply plus the validation errors |
| Output display | Readable text or raw JSON (`--json`) |

## Target Architecture (Planned, Phases 4-9)

```mermaid
flowchart LR
    UI["React UI"] -->|REST| API["FastAPI"]
    N8N["n8n workflow"] -->|REST| API
    CRON["Scheduled evaluation job"] -->|REST| API
    API --> GEN["Generation service"]
    GEN --> AG["LangGraph workflow"]
    AG --> RET["Retriever"]
    RET --> DB[("PostgreSQL + pgvector")]
    AG --> LLM["LLM provider layer"]
    GEN --> LLM
    LLM --> OL["Ollama (local)"]
    LLM --> HOST["Free hosted APIs"]
    LLM -.-> PAID["Optional: OpenAI / Claude"]
    API --> DB
```

| Component | Responsibility | Phase |
|---|---|---|
| React UI | Submit requirements, upload specs, view, filter, and export test cases | 8 |
| FastAPI | REST API, request validation, background jobs | 4, 9 |
| Pydantic models | Single source of truth for the output schema and validation | 4 |
| LLM provider layer | One interface over Ollama and hosted providers; config-driven | 4 |
| PostgreSQL | Requirements, runs, test cases | 5 |
| pgvector | Stores chunk embeddings for retrieval | 6 |
| Retriever | Chunking, embedding, top-k search | 6 |
| LangGraph workflow | Generator, reviewer, coverage and duplicate checks, tool calls | 7 |
| n8n | Workflow automation around the API | 9 |
| Scheduler | Periodic evaluation runs | 9 |
| Docker Compose | Runs all services together | 5, 8, 10 |
| GitHub Actions | Lint and tests on each push | 9 |

## Planned Repository Layout

```text
ai-test-case-generator/
├── app.py                  # current CLI (kept working until the Phase 4 refactor)
├── src/testgen/
│   ├── api/                # FastAPI routes
│   ├── llm/                # provider interface and implementations
│   ├── rag/                # chunking, embeddings, retrieval
│   ├── agents/             # LangGraph graph and tools
│   ├── db/                 # SQLAlchemy models, migrations
│   ├── schemas.py          # Pydantic models
│   ├── prompts.py          # prompt versions
│   └── export.py           # JSON / CSV export
├── frontend/               # React app
├── eval/                   # evaluation scripts and results
├── examples/               # sample requirements
├── tests/
├── docs/
└── docker-compose.yml
```

## Data Flow (Planned, full pipeline)

1. The user (UI, n8n, or API client) submits a requirement, optionally with an uploaded spec document.
2. The API validates the request and stores the requirement.
3. If RAG is enabled, the retriever finds the most relevant spec chunks in pgvector.
4. The generation service builds the prompt (system instructions, requirement, retrieved chunks).
5. Single-prompt mode: one call through the provider layer. Agent mode: the LangGraph workflow runs generate, review, coverage and duplicate checks, with a limit on loops.
6. The reply is parsed and validated with Pydantic. Invalid output triggers the retry logic.
7. The run (provider, model, prompt version, latency, status) and the test cases are stored.
8. The result is returned to the caller and can be exported as JSON or CSV.

## Design Decisions

### Why Ollama?
- Runs models locally: no API key and no per-request cost.
- Simple HTTP API; easy to swap models and compare them.
- Supports a JSON-schema `format` parameter and tool calling on supported models. `[Confirm after testing which of these you rely on.]`

Trade-off: speed and quality depend on local hardware.

### Why Qwen 2.5 3B first, and then larger models?
- Small enough to run on a typical laptop, so anyone can reproduce the project.
- Instruction following is reasonable for its size, but weaker than larger models, so output validation is required.
- The development machine (see [evaluation.md](evaluation.md)) has a dedicated GPU with 8 GB of VRAM, which may allow a 7B model. Planned: compare 3B, 7B, and a larger hosted model on the same requirements. `[Add your reasoning after testing.]`

### Why one provider interface with an OpenAI-compatible client?
- Many providers, including Ollama and several free hosted APIs, expose an OpenAI-compatible endpoint. One client with a configurable base URL and API key covers them all.
- The same code can later target OpenAI or Claude by changing configuration (Claude via its own SDK if the compatible route is not enough).
- Keeps the project at $0 while teaching the same skills: system prompts, structured outputs, and tool calling.

### Why Pydantic and schema-constrained output?
- The hand-written validator works but duplicates the schema in prose and code. Pydantic makes the schema the single source of truth and gives clear error messages.
- Constraining output with a JSON schema (where the provider supports it) is more reliable than prompt wording alone. Validation and retry remain as a safety net.

### Why PostgreSQL with pgvector?
- One database for relational data (runs, test cases) and vector search (chunks).
- Enables hybrid search (full-text plus vector) later without adding another service.

### Why LangGraph for agents?
- Explicit graph with state, loops, and tools makes the workflow inspectable and testable.
- The agent version is evaluated against the simple single-prompt version. If it is not better, that is documented rather than hidden.

### Why n8n and cron for automation?
- n8n is self-hostable and free, and shows workflow integration around the API.
- A scheduled job keeps evaluation repeatable and catches regressions.

### Why Docker Compose?
- One command starts the API, database, frontend, and n8n, which makes the project reproducible and reviewable.

### Why the Python standard library for the current CLI?
Keeps the MVP dependency-free. This stops being the right choice in Phase 4, when the project adopts FastAPI, Pydantic, and an LLM client library.

## Cost Policy

- **Default: $0.** Ollama locally, plus free hosted API tiers where useful.
- Free-tier limits and availability change often. Check each provider's current terms before relying on them, and do not hard-code limits in code or docs.
- Paid providers (OpenAI, Claude) and a rented VPS are **optional**. If used, set a spend cap in the provider dashboard first.
- Every phase must remain runnable with local models only.

## Security and Secrets

- API keys live in environment variables or an untracked `.env` file. `.env` is already in `.gitignore`; only `.env.example` is committed.
- Uploaded documents have a size limit and an allowed-type check.
- Generated output is treated as untrusted text: never executed, and escaped when rendered in the UI.

## Error Handling

| Failure | Handling | Status |
|---|---|---|
| Empty or too-short input | Reject with a clear message before calling the model | Done |
| Response is not valid JSON | Strip fences and surrounding text; retry once with the errors; then fail and show the raw output | Done |
| JSON valid but fields missing or wrong | Validate fields and report which are invalid | Done |
| Ollama not running | Catch the connection error and tell the user to start Ollama | Planned (Phase 3) |
| Model not downloaded | Report the missing model and show the `ollama pull` command | Planned (Phase 3) |
| Request timeout | Fail with a timeout message | Planned (Phase 3) |
| Hosted API rate limit (429) | Exponential backoff, then a clear error; optional fallback to a local model | Planned (Phase 4) |
| Invalid provider configuration or key | Fail fast at startup with a clear message | Planned (Phase 4) |
| Retrieval returns nothing useful | Generate without grounding and flag it in the run | Planned (Phase 6) |
| Agent loop does not converge | Stop at the loop limit and return the best result with a warning | Planned (Phase 7) |
| Database unavailable | Return a service error; do not lose the generated result silently | Planned (Phase 5) |

## Known Limitations

- The tool does not execute generated tests.
- Valid JSON does not guarantee correct or useful test content.
- Quality depends on the model and the clarity of the requirement.
- Free hosted tiers can change or disappear; results are tied to the provider, model, and prompt version recorded with each run.
