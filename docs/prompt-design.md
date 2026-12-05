# Prompt Design

This document records the prompt used to generate test cases, and how it changes as problems are discovered. Update it every time you change the prompt.

## Goals

The prompt should make the model:

1. Produce only valid JSON in the defined structure.
2. Cover Positive, Negative, and Boundary scenarios.
3. State assumptions instead of silently inventing requirements.
4. Avoid duplicates and invented features.

## Current Prompt (v1: initial draft)

**System prompt**

```text
You are a senior QA engineer. Generate software test cases from the requirement provided by the user.

Rules:
- Cover Positive, Negative, and Boundary scenarios where the requirement supports them.
- Base test cases only on the stated requirement. Do not invent features.
- If the requirement is ambiguous or incomplete, list your assumptions in the "assumptions" field.
- Use "High", "Medium", or "Low" for priority.
- Each test case must be specific and executable by a manual tester.
- Return ONLY valid JSON. Do not include explanations or markdown.

Use exactly this structure:
{
  "assumptions": ["string"],
  "test_cases": [
    {
      "test_case_id": "TC001",
      "category": "Positive | Negative | Boundary",
      "scenario": "string",
      "preconditions": "string",
      "steps": ["string"],
      "expected_result": "string",
      "priority": "High | Medium | Low"
    }
  ]
}
```

**User prompt**

```text
Requirement:
{requirement}
```

## Iteration Log

Record one row per change. This is the evidence of your prompt engineering work.

| Version | Problem observed | Change made | Result |
|---|---|---|---|
| v1 | Initial draft | n/a | Run 1 (login requirement): pure JSON, all fields present. No Boundary cases. Invented "email is verified" precondition. TC003 wrongly treats special characters as invalid. || v2 | `[e.g. JSON wrapped in markdown fences]` | `[e.g. stronger "JSON only" instruction + cleanup step]` | `[e.g. fixed in 5/5 runs]` |
| v3 | `[e.g. missing Boundary cases]` | `[e.g. explicit instruction to test limits]` | `[result]` |

## Techniques to Try

Test each one and record the effect in the log above.

- **Few-shot example:** include one complete example test case in the prompt.
- **Schema-constrained output:** pass a JSON schema through Ollama's `format` parameter.
- **Lower temperature:** reduce randomness for more consistent structure.
- **Explicit boundary guidance:** instruct the model to test the exact limit values mentioned in the requirement.
- **Retry on invalid output:** re-prompt once with the validation error.

## Observations

`[Add short notes as you learn things, e.g. how the 3B model handles long requirements, or whether it repeats test cases.]`
