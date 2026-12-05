# Evaluation

This document measures how well the generator works. Fill it in after the MVP runs end to end. Even a small evaluation shows that the output quality was actually checked.

## Method

1. Prepare 5 sample requirements of varying complexity.
2. Run each requirement through the generator `[N]` times.
3. Record the metrics below.
4. Review the generated test cases manually and note issues.

**Environment:** `[CPU model]`, 32 GB DDR5-5600 RAM, NVIDIA GeForce RTX 4060 Laptop GPU (8 GB VRAM), Windows `[10/11]`, Ollama `[version]`, model `qwen2.5:3b`, prompt version `[vX]`

## Sample Requirements

| ID | Requirement | Why it is included |
|---|---|---|
| R1 | User login (email and password) | Standard case with clear rules |
| R2 | User registration | Multiple fields and validation |
| R3 | Password reset | Multi-step flow |
| R4 | Shopping cart quantity limits | Numeric boundaries |
| R5 | A deliberately vague requirement | Tests how assumptions are handled |

Store the full text of each in `examples/`.

## Metrics

| Metric | Definition |
|---|---|
| Valid JSON rate | Responses that parse as JSON on the first attempt |
| Schema valid rate | Responses that pass all validation rules |
| Category coverage | Whether Positive, Negative, and Boundary are all present |
| Duplicate rate | Test cases that are near-duplicates of another |
| Relevance | Test cases that match the stated requirement (manual review) |
| Generation time | Seconds per request |

## Results

| Requirement | Valid JSON | Schema valid | All 3 categories | Duplicates | Irrelevant cases | Time (s) |
|---|---|---|---|---|---|---|
| R1 | | | | | | |
| R2 | | | | | | |
| R3 | | | | | | |
| R4 | | | | | | |
| R5 | | | | | | |

**Summary:** `[e.g. "4 of 5 requirements produced schema-valid JSON on the first attempt; average generation time was X s."]`

## Failure Modes

List the real problems you observe. Examples of what to look for:

- `[JSON wrapped in markdown fences]`
- `[Boundary cases missing or using wrong limits]`
- `[Invented requirements not in the input]`
- `[Duplicate scenarios with different wording]`
- `[Vague steps that a tester could not execute]`

## Model Comparison (optional)

| Model | Valid JSON | Avg time (s) | Notes |
|---|---|---|---|
| qwen2.5:3b | | | |
| `[another model]` | | | |

## Limitations of This Evaluation

- Small sample size.
- Relevance is judged manually by one reviewer.
- Results apply to this hardware, model, and prompt version only.
