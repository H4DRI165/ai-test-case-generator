# Evaluation

This document measures how well the generator works and what each phase actually changed. Fill it in from real runs only. Even a small evaluation shows that output quality was checked, not assumed.

## Method

1. Use a fixed set of sample requirements (below). Do not change them between configurations.
2. Run each requirement through each configuration `[N]` times (suggested: 5).
3. Record the metrics below.
4. Review the generated test cases manually and note issues.
5. Record the environment and versions with every table so results can be reproduced.

`eval/run_eval.py` automates the runs and saves results under `eval/results/<timestamp>/`: `results.csv` (one row per run, manual columns blank), `summary.csv`, `meta.json` (model, Ollama version, prompt texts) and `raw/` (the raw model replies). Each run is one model call with no retry, so Valid JSON and Schema valid measure first-attempt reliability. Manual columns are filled in by hand.

**Environment:** `[CPU model]`, 32 GB DDR5-5600 RAM, NVIDIA GeForce RTX 4060 Laptop GPU (8 GB VRAM), Windows `[10/11]`, Ollama `[version]`, prompt version `[vX]`

Note on hosted free tiers: limits and available models change over time. Record the provider, model name, and date of each run.

## Sample Requirements

| ID | Requirement | Why it is included |
|---|---|---|
| R1 | User login (email and password) | Standard case with clear rules |
| R2 | User registration | Multiple fields and validation |
| R3 | Password reset | Multi-step flow |
| R4 | Shopping cart quantity limits | Numeric boundaries |
| R5 | A deliberately vague requirement | Tests how assumptions are handled |
| R6 | A longer spec document (several paragraphs) | Used from Phase 6 to test RAG grounding |

The full text of R1-R5 is stored in `examples/` (`R1.txt` to `R5.txt`, one line each). The pilot's R1 wording may differ from `examples/R1.txt`, so the pilot is not directly comparable. R6 is added in Phase 6.

## Metrics

| Metric | Definition | Measured by |
|---|---|---|
| Valid JSON rate | Responses that parse as JSON on the first attempt | Automatic |
| Schema valid rate | Responses that pass all validation rules | Automatic |
| Category coverage | Whether Positive, Negative, and Boundary are all present | Automatic |
| Boundary correctness | Boundary cases use the exact limit values from the requirement (limit, one below, one above) | Manual |
| Duplicate rate | Test cases that use the same input class and check the same outcome as another case | Manual |
| Invented-content rate | Test cases that assert a rule, limit, field, or behavior not in the requirement or spec and not listed in `assumptions` | Manual |
| Relevance | Test cases that match the stated requirement | Manual |
| Grounded rate (Phase 6+) | Test cases whose `source_refs` point to a chunk that actually supports them | Semi-automatic |
| Tool-call success (Phase 7+) | Tool calls that were well-formed and returned a usable result | Automatic |
| Generation time | Seconds per request | Automatic |
| LLM calls per request | Number of model calls (matters for agents) | Automatic |
| Cost | Expected to be $0; record anything else explicitly | Manual |

## Results

### Pilot (prompt v1, `qwen2.5:3b`, R1 only)

| Runs | Valid JSON | Schema valid | All 3 categories | Boundary cases present | Invented content | Near-duplicates |
|---|---|---|---|---|---|---|
| 6 | 6/6 | 6/6 | `[not recorded]` | 2/6 | 6/6 | 3/6 |

This pilot is the baseline the later phases try to improve.

### Baseline (Phase 3): prompt v1 vs v2, `qwen2.5:3b`

| Requirement | Prompt | Valid JSON | Schema valid | All 3 categories | Duplicates | Invented cases | Time (s) |
|---|---|---|---|---|---|---|---|
| R1 | v1 | | | | | | |
| R1 | v2 | | | | | | |
| R2 | v1 | | | | | | |
| R2 | v2 | | | | | | |
| R3 | v1 | | | | | | |
| R3 | v2 | | | | | | |
| R4 | v1 | | | | | | |
| R4 | v2 | | | | | | |
| R5 | v1 | | | | | | |
| R5 | v2 | | | | | | |

**Summary:** `[e.g. "v2 raised Boundary coverage from X/Y to X/Y runs; invented content fell from X to Y."]`

### Model and provider comparison (Phase 4)

| Provider | Model | Prompt | Valid JSON | Invented-content rate | Duplicate rate | Avg time (s) | Notes |
|---|---|---|---|---|---|---|---|
| Ollama | qwen2.5:3b | | | | | | |
| Ollama | qwen2.5:7b | | | | | | |
| `[free hosted provider]` | `[model]` | | | | | | |

### RAG ablation (Phase 6)

| Requirement | RAG | Invented-content rate | Grounded rate | Boundary correctness | Notes |
|---|---|---|---|---|---|
| R6 | Off | | n/a | | |
| R6 | On | | | | |

### Agent vs single prompt (Phase 7)

| Mode | Duplicate rate | Boundary correctness | Invented-content rate | LLM calls | Avg time (s) | Notes |
|---|---|---|---|---|---|---|
| Single prompt | | | | 1 | | |
| Agent workflow | | | | | | |

If the agent workflow is not better, say so here and explain why.

## Failure Modes

List the real problems you observe. Known from the v1 pilot:

- Boundary cases missing or using wrong limits
- Invented requirements not in the input (e.g. a maximum length that was never stated)
- Near-duplicate scenarios with different wording

Add others as they appear, for example:

- `[JSON wrapped in markdown fences]`
- `[Vague steps that a tester could not execute]`
- `[Malformed tool calls from small models]`
- `[Rate limit errors from a hosted free tier]`

## Limitations of This Evaluation

- Small sample size.
- Manual metrics are judged by one reviewer, so they are subjective.
- Results apply to the hardware, models, providers, and prompt versions recorded with each table.
- Hosted free-tier behavior can change between runs.
