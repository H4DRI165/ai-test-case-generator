# Learning Plan

This project doubles as a structured way to learn the skills expected of a full-stack AI engineer. This file maps each phase to the skills it builds, what to study first, and the evidence to collect. It can stay in the repo or be kept private.

A portfolio project is not the same as production experience. The goal is to build real, working, measured projects and to be able to explain the decisions and trade-offs in each one. Only claim skills you actually used.

## Phase to Skill Map

| Phase | Skills practiced | Study first | Evidence to collect |
|---|---|---|---|
| 3 MVP baseline | Python testing, prompt iteration, evaluation habits | pytest basics, how to design a small evaluation | v1 vs v2 table; passing test suite |
| 4 API and providers | FastAPI, Pydantic, REST design, LLM API usage, structured outputs, error handling | FastAPI tutorial, Pydantic models and validators, OpenAI-compatible chat API, JSON-schema output | Working `POST /generate` on two providers; model comparison table |
| 5 Database and containers | PostgreSQL, SQL, migrations, Docker, Docker Compose, Linux basics | SQL joins and JSONB, Alembic, Dockerfile and Compose, WSL2 or Ubuntu command line | `docker compose up` from a fresh clone; runs persisted |
| 6 RAG | Embeddings, chunking, vector search, retrieval grounding | What embeddings are, chunking trade-offs, pgvector basics, cosine similarity | RAG ablation table (invented content with vs without) |
| 7 Multi-agent | LangGraph, tool calling, state and memory, orchestration limits | LangGraph graphs and state, function calling, ReAct pattern | Agent vs single-prompt comparison, including honest negatives |
| 8 Web UI | React, component state, calling a REST API, forms and tables | React fundamentals, hooks, fetch and async state | Working UI with filters and export |
| 9 Automation and CI | n8n workflows, background jobs, cron or scheduler, GitHub Actions | n8n basics, FastAPI background tasks, cron syntax, workflow YAML | Working n8n flow; scheduled evaluation file; green CI |
| 10 Deployment | Reproducible deployment, reverse proxy, HTTPS, logs, secrets handling | Compose in production, basic Linux server hardening, environment management | One-command start; deployment notes |

## Skills Checklist

Tick these when you have real evidence in the repository.

**Backend and APIs**
- [ ] Python (typed, tested, structured as a package)
- [ ] FastAPI service with validation and error handling
- [ ] REST API design
- [ ] Async or background job handling
- [ ] External API integration with retries and backoff

**LLM and AI engineering**
- [ ] System prompt design with a documented iteration log
- [ ] Structured outputs (schema-constrained output and Pydantic validation)
- [ ] Function calling / tool use
- [ ] RAG: embeddings, vector search, grounding, measured effect
- [ ] Multi-agent orchestration (LangGraph)
- [ ] Evaluation of LLM output quality
- [ ] Comparison of at least two model sizes or providers

**Data**
- [ ] PostgreSQL schema and migrations
- [ ] pgvector similarity search
- [ ] Optional: hybrid search (full-text plus vector)

**Frontend**
- [ ] React UI consuming the API

**Automation and operations**
- [ ] Workflow automation (n8n)
- [ ] Scheduled job
- [ ] Git workflow
- [ ] Docker and Docker Compose
- [ ] Linux command-line comfort
- [ ] CI with automated tests
- [ ] Deployment documented (local or VPS)

**Optional extras**
- [ ] MCP server
- [ ] Supabase
- [ ] LangChain or LlamaIndex comparison
- [ ] Claude or OpenAI API run with a spend cap
- [ ] Multimodal input

## Interview Stories to Earn

Fill these in with real numbers after the matching phase. Each should name the problem, the change, the measurement, and the trade-off.

1. **Prompt iteration:** "v1 had X% invented content; after changing Y it fell to Z%."
2. **Structured output:** "Hand-written validation vs Pydantic vs schema-constrained output: what failed, what helped."
3. **RAG:** "Grounding with retrieved chunks changed the invented-content rate from X to Y; here is where it still fails."
4. **Agents:** "The agent workflow was / was not better than a single prompt because ..."
5. **Model comparison:** "3B vs 7B vs hosted model: quality, speed, and cost trade-offs."
6. **Operations:** "What broke when moving from my machine to containers, and how I fixed it."
