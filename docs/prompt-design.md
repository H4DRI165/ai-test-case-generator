# Prompt Design

This document records the prompts used to generate test cases, and how they change as problems are discovered. Update it every time a prompt changes. The code in `app.py` (`SYSTEM_PROMPT`) must match the version marked as current here.

## Goals

The prompt should make the model:

1. Produce only valid JSON in the defined structure.
2. Cover Positive, Negative, and Boundary scenarios.
3. State assumptions instead of silently inventing requirements.
4. Avoid duplicates and invented features.
5. (Phase 6) Ground each test case in retrieved spec text and cite it.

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

## v2 Draft (planned for Phase 3, not yet tested)

The changes target the problems seen in v1. This is a draft: do not move it to "Current" or claim an effect until it has been run and logged below.

Rules to change or add:

```text
- For every numeric limit in the requirement, include Boundary test cases for the exact limit, one below it, and one above it.
- Use only rules, limits, and behaviors stated in the requirement. If a detail you need is not stated, put it in "assumptions" and do not treat it as a fact in a test case.
- Every test case must be distinct. Do not write more than one test case for the same kind of input and the same expected outcome.
```

## Iteration Log

Record one row per change. This is the evidence of the prompt engineering work. Fill in results only from real runs.

| Version | Problem observed | Change made | Result |
|---|---|---|---|
| v1 | Initial draft | n/a | 6 runs on the login requirement: 6/6 pure JSON and schema-valid, no fences. Boundary cases in only 2/6 runs. Invented or wrong content in 6/6 (e.g. "email is verified", password complexity rules, a 20-character maximum, a "password too long" error). Near-duplicate test cases in 3/6, with one run producing five variations of "invalid password". |
| v2 | Boundary cases missing; invented rules; duplicates | Explicit limit / one-below / one-above rule; stricter no-invention rule with an assumptions escape hatch; distinct-cases rule | `[result after running on R1-R5]` |
| v3 | `[problem observed after v2]` | `[change]` | `[result]` |
| v4 (Phase 6) | Invented content persists without source text | Add retrieved chunks and require `source_refs` | `[result: with vs without RAG]` |
| v5 (Phase 7) | `[problem observed in single-prompt version]` | Separate generator and reviewer prompts | `[result: agent vs single prompt]` |

## Techniques to Try

Test each one and record the effect in the log above.

| Technique | Status |
|---|---|
| Explicit boundary guidance (limit, one below, one above) | Planned in v2 |
| Stricter rule against inventing details, with assumptions as the place for unknowns | Planned in v2 |
| Schema-constrained output (JSON schema via Ollama `format` or a provider's structured-output option) | Not tried |
| Lower temperature for more consistent structure | Not tried |
| Few-shot example: one complete example test case in the prompt | Not tried |
| Retry on invalid output with the validation errors | Implemented in code; not needed in live runs so far |
| Grounding prompt: retrieved chunks plus required citations (`source_refs`) | Planned (Phase 6) |
| Reviewer prompt: a second pass that checks limits, duplicates, and unsupported claims | Planned (Phase 7) |
| Reasoning before output (chain-of-thought) for the reviewer, kept separate from the JSON the app parses | Planned (Phase 7) |
| ReAct-style tool use (reason, call a tool, observe) in the agent workflow | Planned (Phase 7) |

Note on reasoning: asking for free-text reasoning in the same reply as the JSON can break "JSON only". Put reasoning in a separate step or a dedicated field and record which approach worked.

## Observations

- With the v1 prompt, qwen2.5:3b returned clean JSON in every run so far, so fence cleanup and retry are defensive and have not been needed in live runs.
- The weak points are content, not structure: missing Boundary cases, invented preconditions, and wrong example values.
- The "where the requirement supports them" wording in v1 may let the model skip Boundary cases. v2 names the exact values to test (limit, one below, one above).
- Structural reliability (JSON) and content quality (relevance, no invention) need different fixes: schema constraints help the first, grounding and review help the second.
