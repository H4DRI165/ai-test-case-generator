# Prompt Design

This document records the prompt used to generate test cases, and how it changes as problems are discovered. Update it every time you change the prompt.

## Goals

The prompt should make the model:

1. Produce only valid JSON in the defined structure.
2. Cover Positive, Negative, and Boundary scenarios.
3. State assumptions instead of silently inventing requirements.
4. Avoid duplicates and invented features.

## Current Prompt (v2)

**System prompt**

```text
You are a senior QA engineer. Generate software test cases from the requirement provided by the user.

Categories (choose by purpose, never by outcome):
- Positive: valid input or normal usage. The action succeeds.
- Negative: invalid input or a failure path. The system rejects it or shows an error.
- Boundary: a value exactly at a limit, or one step either side of it. A Boundary case can succeed or fail.

Rules:
- Include at least one Positive and one Negative test case.
- If the requirement states a numeric limit, you MUST include Boundary cases for the exact limit, one value below it and one value above it. Example: for "quantity must be 1 to 10", test 0, 1, 2, 9, 10 and 11.
- Use only facts stated in the requirement. Do not invent rules, limits, fields or features. If only a minimum is stated, do not test a maximum.
- If something needed is not stated, write your assumption in the "assumptions" field. Keep assumptions few and minimal.
- Every test case must check something different. No duplicates or rewordings of the same check.
- Steps are plain sentences without numbers. Each test case must be specific enough for a manual tester to execute, with concrete example values.
- Priority: High for core success and the most important failures, Medium for ordinary validation, Low for minor edge cases. Do not give every test case the same priority.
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

## Previous Prompts

**v1 (initial draft)** differed from v2 in these ways: it listed no category definitions, said "Cover Positive, Negative, and Boundary scenarios where the requirement supports them", and had no rules about duplicates, step numbering, priority spread, or invented limits.

## Iteration Log

Record one row per change. This is the evidence of your prompt engineering work.

| Version | Problem observed | Change made | Result |
|---|---|---|---|
| v1 | Initial draft | n/a | 8 runs on the login requirement: 8/8 pure JSON and schema-valid, no fences. Boundary cases in 3/8 runs (in one of those, the exact-8 case was labeled Negative). Invented or wrong content in 8/8 (e.g. "email is verified", password complexity rules, a 15 or 20-character maximum, a "password too long" error, an 11-character password used as the "exactly 8" example). Near-duplicate cases in 3/8 (one run had five variations of "invalid password"). Success cases labeled Negative in 2/8. Priorities often all High. The model numbered its own steps, causing "1. 1." in output (fixed in the formatter). |
| v2 | Boundary cases mostly missing; invented rules; duplicates; success cases labeled Negative; uniform priorities; model-numbered steps | Explicit category definitions (by purpose, not outcome); mandatory Boundary rule (limit, one below, one above) with an example from a different domain; no invented rules or limits; no duplicates; unnumbered steps; priority guidance | 6 runs on the login requirement: 6/6 valid JSON. Regression: every run had exactly 2 cases (1 Positive, 1 Negative), Boundary 0/6, all priorities High. The "at least one Positive and one Negative" rule appears to have become the target count, and the conditional Boundary rule was never triggered by "at least 8 characters". |
| v3 | `[e.g. missing Boundary cases]` | `[e.g. automatic retry when a category is absent]` | `[result]` |

## Techniques to Try

Test each one and record the effect in the log above.

- **Few-shot example:** include one complete example test case in the prompt.
- **Schema-constrained output:** pass a JSON schema through Ollama's `format` parameter.
- **Lower temperature:** reduce randomness for more consistent structure.
- **Explicit boundary guidance:** instruct the model to test the exact limit values mentioned in the requirement. (Tried in v2.)
- **Retry on invalid output:** re-prompt once with the validation error. (Implemented.)
- **Retry on missing category:** re-prompt when a category is absent. (Planned if v2 still skips Boundary.)

## Observations

- With the v1 prompt, qwen2.5:3b returned clean JSON in all 8 runs, so fence cleanup and retry are defensive and have not been needed in live runs.
- The weak points are content, not structure: missing Boundary cases, invented preconditions, wrong example values, and success cases labeled Negative.
- The v1 wording "where the requirement supports them" was suspected to let the model skip Boundary cases. v2 removes it.
- The v2 prompt example uses a different domain (quantity 1 to 10) so that it cannot leak the answer for the login test requirement.
- v2 over-constrained the 3B model: a minimum ("at least one") was treated as a maximum, and a conditional Boundary rule was ignored. Lesson: give a target range for the number of cases, and make rules unconditional where possible.