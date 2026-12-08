# Data Model

This document covers two things: the JSON structure the model must return (**Current**), and the Pydantic models and database schema that will be built around it (**Planned**).

## 1. LLM Output Contract (Current)

The application asks the model to return test cases in a fixed JSON structure so the output can be parsed, validated, stored, and exported.

### Example

```json
{
  "assumptions": [
    "A registered user account already exists."
  ],
  "test_cases": [
    {
      "test_case_id": "TC001",
      "category": "Positive",
      "scenario": "Login with valid credentials",
      "preconditions": "A registered user account exists.",
      "steps": [
        "Open the login page.",
        "Enter a valid email address.",
        "Enter the correct password.",
        "Click the login button."
      ],
      "expected_result": "The user is redirected to the dashboard.",
      "priority": "High"
    }
  ]
}
```

### Fields

| Field | Type | Required | Description |
|---|---|---|---|
| `assumptions` | array of strings | Yes | Assumptions made when the requirement was incomplete or ambiguous. May be empty. |
| `test_cases` | array of objects | Yes | The generated test cases. |
| `test_case_id` | string | Yes | Unique identifier, e.g. `TC001`. |
| `category` | string | Yes | One of `Positive`, `Negative`, `Boundary`. |
| `scenario` | string | Yes | Short description of what is being tested. |
| `preconditions` | string | Yes | Conditions that must be true before execution. |
| `steps` | array of strings | Yes | Ordered actions to perform. |
| `expected_result` | string | Yes | Expected system behavior. |
| `priority` | string | Yes | One of `Low`, `Medium`, `High`. |
| `source_refs` | array of strings | No (Planned, Phase 6) | IDs of the retrieved spec chunks that support the test case. |

### Test Categories

| Category | Purpose | Example (password must be at least 8 characters) |
|---|---|---|
| Positive | Valid input and expected usage | Log in with a valid email and a 10-character password |
| Negative | Invalid input or failure paths | Log in with a wrong password |
| Boundary | Behavior at the limits | Password of exactly 7 characters vs. exactly 8 characters |

### Validation Rules

The application checks that:

1. The response parses as JSON.
2. `test_cases` exists and is a non-empty list.
3. Every test case has all required fields.
4. `category` is one of the three allowed values.
5. `priority` is one of the three allowed values.
6. `steps` is a non-empty list.
7. `test_case_id` is a non-empty string, and values are unique.

Beyond the rules above, the code also checks that `assumptions` is a list of strings, and that `scenario`, `preconditions`, and `expected_result` are strings.

Missing categories are reported as a **warning**, not an error: a requirement may not support all three. Validation covers structure only, not whether the test content is correct.

**Implementation status:** these rules are currently implemented by hand in `validate_response` in `app.py`. In Phase 4 they move into Pydantic models (below) and the existing tests are ported.

## 2. Pydantic Models (Planned, Phase 4)

A sketch of the intended models. The class is named `GeneratedTestCase` rather than `TestCase` so pytest does not try to collect it as a test class.

```python
from typing import Literal
from pydantic import BaseModel, Field, model_validator

Category = Literal["Positive", "Negative", "Boundary"]
Priority = Literal["Low", "Medium", "High"]


class GeneratedTestCase(BaseModel):
    test_case_id: str
    category: Category
    scenario: str
    preconditions: str
    steps: list[str] = Field(min_length=1)
    expected_result: str
    priority: Priority
    source_refs: list[str] = Field(default_factory=list)  # Phase 6


class GenerationResult(BaseModel):
    assumptions: list[str]
    test_cases: list[GeneratedTestCase] = Field(min_length=1)

    @model_validator(mode="after")
    def ids_are_unique(self):
        ids = [case.test_case_id for case in self.test_cases]
        if len(ids) != len(set(ids)):
            raise ValueError("test_case_id values must be unique")
        return self
```

The same models can generate the JSON schema passed to providers that support schema-constrained output.

## 3. Database Schema (Planned, Phases 5-6)

```mermaid
erDiagram
    REQUIREMENT ||--o{ RUN : has
    RUN ||--o{ TEST_CASE : produces
    DOCUMENT ||--o{ CHUNK : "split into"
    RUN }o--o| DOCUMENT : "retrieves from"
```

| Table | Key columns | Notes |
|---|---|---|
| `requirements` | `id`, `text`, `created_at` | The input text |
| `documents` | `id`, `filename`, `created_at` | Uploaded spec documents (Phase 6) |
| `chunks` | `id`, `document_id`, `chunk_index`, `content`, `embedding` | `embedding` is a pgvector column; its dimension must match the chosen embedding model (Phase 6) |
| `runs` | `id`, `requirement_id`, `document_id` (nullable), `provider`, `model`, `prompt_version`, `mode` (`single` or `agent`), `rag_enabled`, `status`, `attempts`, `latency_ms`, `raw_output`, `error`, `created_at` | One row per generation; makes every evaluation number traceable |
| `test_cases` | `id`, `run_id`, `test_case_id`, `category`, `scenario`, `preconditions`, `steps` (JSONB), `expected_result`, `priority`, `source_refs` (JSONB) | One row per generated test case |

Evaluation results are stored as files under `eval/` rather than in the database, so they can be committed and reviewed.

## Notes

- Priority is the model's suggestion, not a risk assessment.
- Structure is enforced by validation; the correctness of the content still needs human review.
- Store the provider, model, and prompt version with every run. Without them, results cannot be compared fairly.
