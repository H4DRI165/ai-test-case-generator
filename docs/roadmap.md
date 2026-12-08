# Roadmap

Check items off only when they are done in the repository. This file should always match the real state of the code.

## Principles

1. **Each phase ends with something that runs, is documented, and is measured.** Do not start the next phase until the docs and evaluation for the current one are updated.
2. **$0 by default.** Every phase must work with Ollama and/or free hosted API tiers. Paid options are optional and marked as such.
3. **Evidence over features.** Record the effect of each phase in [evaluation.md](evaluation.md) and each prompt change in [prompt-design.md](prompt-design.md).
4. **Time-box.** The estimates below are rough part-time guides. If a phase runs over, cut scope, not quality of the write-up.

## Overview

| Phase | Theme | Status | Rough time | Main skills |
|---|---|---|---|---|
| 1 | Basic generation | Done | | Python, HTTP, Ollama |
| 2 | Structured output and validation | Done | | JSON, validation, retry |
| 3 | MVP baseline | Next | 1-2 weeks | Testing, evaluation, prompt iteration |
| 4 | API and provider abstraction | Planned | 2 weeks | FastAPI, Pydantic, LLM APIs, structured outputs |
| 5 | Database and containers | Planned | 1-2 weeks | PostgreSQL, Docker, Linux |
| 6 | RAG | Planned | 2-3 weeks | Embeddings, pgvector, retrieval grounding |
| 7 | Multi-agent workflow | Planned | 2-3 weeks | LangGraph, tool calling, orchestration |
| 8 | Web UI | Planned | 2 weeks | React, REST integration |
| 9 | Automation, scheduling, CI | Planned | 1-2 weeks | n8n, async jobs, cron, GitHub Actions |
| 10 | Deployment and polish | Planned | 1 week | Docker Compose, optional VPS, documentation |

---

## Phase 1: Basic generation (done)
- [x] CLI accepts a requirement
- [x] Application calls Ollama and receives a response
- [x] Response is printed

## Phase 2: Structured output and validation (done)
- [x] Prompt requests the defined JSON structure
- [x] Response is parsed and validated
- [x] Malformed output is handled (fence stripping, retry once with validation errors)
- [x] Input validation added

---

## Phase 3: MVP baseline
Goal: finish the CLI, get trustworthy baseline numbers, and fix the biggest content problems with prompt v2.

- [ ] Ollama error handling: server not running, model not downloaded, timeout
- [ ] Export test cases to JSON file
- [ ] Export test cases to CSV file
- [ ] Unit tests (pytest) for `validate_requirement`, `clean_response`, `parse_response`, `validate_response`
- [ ] Sample requirements R1-R5 stored in `examples/`
- [ ] Baseline evaluation of prompt v1 on R1-R5 recorded in [evaluation.md](evaluation.md)
- [ ] Prompt v2 (explicit boundary values, stricter no-invention rule) written, tested, and logged in [prompt-design.md](prompt-design.md)
- [ ] Try Ollama's schema-constrained `format` parameter and record the effect
- [ ] Real demo output in the README

**Done when:** tests pass, v1 vs v2 results exist for all five requirements, and the README shows real output.

## Phase 4: API and provider abstraction
Goal: turn the script into a service and compare models.

- [ ] Move code into a package (e.g. `src/testgen/`); the CLI keeps working
- [ ] Pydantic models replace the hand-written validator (same rules, tests ported)
- [ ] LLM provider interface with at least: Ollama, and one free hosted OpenAI-compatible provider
- [ ] Provider and model chosen by environment variables; `.env.example` added; keys never committed
- [ ] FastAPI app with `GET /health` and `POST /generate`
- [ ] Provider-native structured output where available; clean-and-retry as fallback
- [ ] Rate limit (HTTP 429), timeout, and connection errors handled with backoff and clear API errors
- [ ] Model comparison recorded in evaluation: `qwen2.5:3b` vs `qwen2.5:7b` vs one hosted free model

**Done when:** `POST /generate` works against two providers, the CLI still works, and the comparison table is filled in.

## Phase 5: Database and containers
Goal: persist every run and make the project start with one command.

- [ ] `docker-compose.yml` with the API and PostgreSQL (pgvector-enabled image)
- [ ] Dockerfile for the API
- [ ] SQLAlchemy models and migrations (Alembic)
- [ ] Persist requirement, run metadata (provider, model, prompt version, latency, status, raw output), and test cases
- [ ] `GET /runs` and `GET /runs/{id}`
- [ ] Export endpoints (JSON, CSV)
- [ ] `docker compose up` verified from a fresh clone on Linux (WSL2 or a VM)

**Done when:** a fresh clone starts with `docker compose up`, and a generated run can be retrieved from the database after restart.

## Phase 6: RAG
Goal: reduce invented content by grounding test cases in uploaded source text.

- [ ] Upload endpoint for requirement or spec documents (plain text and Markdown first; PDF optional)
- [ ] Chunking strategy chosen and documented
- [ ] Local embedding model selected; chunks and embeddings stored in pgvector
- [ ] Top-k retrieval with similarity scores
- [ ] Generation prompt includes retrieved chunks; each test case lists `source_refs`
- [ ] Warning when a test case cites no valid chunk
- [ ] Ablation in evaluation: with vs without RAG on the same requirements (invented-content rate, grounded rate)
- [ ] Optional: hybrid search (PostgreSQL full-text + vector)

**Done when:** the ablation table exists and states honestly whether RAG helped.

## Phase 7: Multi-agent workflow
Goal: use agents to fix duplicates, wrong limits, and missing categories.

- [ ] LangGraph workflow: retrieve, generate, review, coverage and duplicate check, finalize
- [ ] Hard limit on review loops to prevent runaway cost and time
- [ ] At least two real tools exposed to the model (e.g. `search_spec`, `check_coverage`); deterministic Python where an LLM is not needed
- [ ] Model choice for tool calling documented (small models can be unreliable at this)
- [ ] Per-node trace logging stored with the run
- [ ] Evaluation: agent workflow vs single-prompt on quality, duplicates, time, and number of LLM calls
- [ ] Optional: a small CrewAI version for comparison

**Done when:** the comparison is recorded, including the case where the agent version is *not* better.

## Phase 8: Web UI
Goal: a usable interface on top of the API.

- [ ] React app (Vite) in `frontend/`
- [ ] Requirement form with provider and mode (single / agent) selection
- [ ] Spec upload for RAG
- [ ] Runs list and run detail table with filters (category, priority)
- [ ] Export buttons
- [ ] Loading and error states; CORS configured
- [ ] Frontend added to Docker Compose

**Done when:** a non-technical user can generate, filter, and export test cases without the terminal.

## Phase 9: Automation, scheduling, CI
Goal: integrations and reliable background work.

- [ ] Long generations run as background jobs with status polling
- [ ] n8n workflow (self-hosted): webhook or form triggers the API and emails the result (use a local mail catcher such as Mailpit for testing)
- [ ] Scheduled job (cron or scheduler) that re-runs the evaluation set and saves results
- [ ] GitHub Actions: lint and tests on every push

**Done when:** the n8n workflow works end to end, the scheduled evaluation produces a results file, and CI is green.

## Phase 10: Deployment and polish
Goal: make the project easy to run, review, and trust.

- [ ] One-command start documented
- [ ] Deployment documented. Option A ($0): Docker Compose on a local Linux environment. Option B (optional, small cost): a rented VPS with HTTPS, firewall, and logs
- [ ] Final evaluation across all configurations; README key results updated
- [ ] Screenshots or short demo recording
- [ ] `LICENSE` file added
- [ ] Documentation matches the code; secrets scan done

---

## Optional extras
- MCP server that exposes the generator as a tool
- Supabase as the hosted PostgreSQL option
- LangChain or LlamaIndex version of the RAG pipeline for comparison
- A run with OpenAI or Claude with a hard spend cap, to compare tool use and structured output
- Multimodal input (e.g. a UI screenshot as the requirement) with a free vision-capable model
- Domain extension: generate interview questions from a job description using the same RAG and agent pipeline

## Future (not planned)
- Multiple requirements in one run
- User accounts and authentication
- Executing generated tests automatically
