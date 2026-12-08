# Evaluation

This document measures how well the generator works and what each phase actually changed. Fill it in from real runs only. Even a small evaluation shows that output quality was checked, not assumed.

## Method

1. Use a fixed set of sample requirements (below). Do not change them between configurations.
2. Run each requirement through each configuration `[N]` times (suggested: 5).
3. Record the metrics below.
4. Review the generated test cases manually and note issues.
5. Record the environment and versions with every table so results can be reproduced.

`eval/run_eval.py` automates the runs and saves results under `eval/results/<timestamp>/`: `results.csv` (one row per run, manual columns blank), `summary.csv`, `meta.json` (model, Ollama version, prompt texts) and `raw/` (the raw model replies). Each run is one model call with no retry, so Valid JSON and Schema valid measure first-attempt reliability. Manual columns are filled in by hand.

**Environment:** Intel(R) Core(TM) i7-14650HX, 32 GB DDR5-5600 RAM, NVIDIA GeForce RTX 4060 Laptop GPU (8 GB VRAM), Windows 11, Python 3.14.5, Ollama 0.40.21, model `qwen2.5:3b` with Ollama default options, prompt versions v1 and v2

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

| Requirement | Prompt | Valid JSON | Schema valid | All 3 categories | Boundary correct | Duplicates | Invented cases | Time (s) |
|---|---|---|---|---|---|---|---|---|
| R1 | v1 | 5/5 | 5/5 | 3/5 | 0/5 | 1/20 | 2/20 | 7.9 |
| R1 | v2 | 5/5 | 5/5 | 5/5 | 3/5 | 4/24 | 0/24 | 7.9 |
| R2 | v1 | 5/5 | 3/5 | 1/5 | 0/3 | 1/24 | 2/24 | 13.9 |
| R2 | v2 | 5/5 | 4/5 | 4/5 | 0/4 | 5/28 | 1/28 | 11.6 |
| R3 | v1 | 5/5 | 4/5 | 3/5 | 0/4 | 2/21 | 4/21 | 10.2 |
| R3 | v2 | 5/5 | 5/5 | 5/5 | 0/5 | 2/32 | 9/32 | 11.8 |
| R4 | v1 | 5/5 | 4/5 | 3/5 | 0/4 | 0/18 | 0/18 | 9.4 |
| R4 | v2 | 5/5 | 5/5 | 5/5 | 0/5 | 5/31 | 0/31 | 11.4 |
| R5 | v1 | 5/5 | 5/5 | 5/5 | n/a | 1/18 | 8/18 | 8.5 |
| R5 | v2 | 5/5 | 5/5 | 5/5 | n/a | 6/31 | 20/31 | 11.7 |
| **All** | v1 | 25/25 | 21/25 | 15/25 | 0/16 | 5/101 | 16/101 | 10.0 |
| **All** | v2 | 25/25 | 24/25 | 24/25 | 3/19 | 22/146 | 30/146 | 10.9 |

Environment: 5 runs per cell, one call per run with no retry, `qwen2.5:3b`, Ollama default options. Results folder: `eval/results/2026-12-08_143643`. Boundary correct is runs (R1-R4 only; R5 states no limits). Duplicates and Invented cases are test cases out of all cases in schema-valid runs; schema-invalid runs are excluded. Manual columns: see Limitations.

**Summary:** v2 fixed structure. Schema-valid runs rose from 21/25 to 24/25, and runs with all three categories from 15/25 to 24/25. All 4 v1 schema failures were category text such as `Negative - Invalid Username` or `Positive | Boundary`. The 1 v2 failure was a missing `priority`. Average time rose from 10.0 s to 10.9 s.

v2 did not fix content. Boundary correctness went from 0/16 to 3/19 runs, and all 3 are R1. On R2-R4, v2 usually wrote some limit values but missed the exact below/at/above set (for example no 2 or 9 on R4), or gave wrong expected results (for example a 9-character password expected to fail). Duplicates rose from 5/101 (5%) to 22/146 (15%), partly because v2 writes more cases per valid run (about 6.1 vs 4.8). Invented cases rose from 16/101 (16%) to 30/146 (21%). Without R5 they are about level (8/83 vs 10/115). R5 drives the increase: 8/18 to 20/31. R3 also got worse under v2 (4/21 to 9/32) because of invented email-length limits.

The main v2 regression is R5. The requirement states no limits, v2's rule says write no Boundary cases in that situation, and v2 wrote them in 5/5 runs anyway, inventing size and format limits in 4/5 runs. The rule that says "find every limit" seems to push the 3B model to invent one. v2 also under-delivers on R1, with 4/5 runs below the 6-case minimum.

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

Observed in the Phase 3 baseline (v1 and v2):

- Category field holds free text (`Negative - Invalid Username`, `Positive | Boundary`) instead of one allowed value. 4/25 v1 runs, 0/25 v2 runs.
- Required field omitted (`priority` missing). 1/25 v2 runs.
- Boundary values incomplete (missing below or above value) or with wrong expected results (a valid length expected to fail).
- Boundary-labelled values mislabelled as Negative (R1 v2).
- Limits invented when the requirement has none (R5: file-size and file-format limits), including cases where the model's own assumption said "no restrictions" and then tested a limit anyway.
- Invented email-length limits on the password reset requirement (R3).
- v2 ignores the "no limit, no Boundary cases" rule and pads to 6-10 cases, which creates duplicates.

Add others as they appear, for example:

- `[JSON wrapped in markdown fences]`
- `[Vague steps that a tester could not execute]`
- `[Malformed tool calls from small models]`
- `[Rate limit errors from a hosted free tier]`

## Limitations of This Evaluation

- Small sample size.
- Manual metrics (boundary correctness, duplicates, invented content) were first drafted by an AI reviewer, no changes were needed. The other runs were not independently checked. The reviewer knew which prompt version produced each run, so bias is possible.
- Rules used for manual columns: Boundary correct needs below / at / above for every limit, with correct expected results. Invented means an unstated rule, limit, or behavior not declared in `assumptions`. UI details (redirects, extra clicks) are not counted.
- 5 runs per requirement and prompt, one model, default Ollama options, one machine.
- Results apply to the hardware, models, providers, and prompt versions recorded with each table.
- Hosted free-tier behavior can change between runs.
