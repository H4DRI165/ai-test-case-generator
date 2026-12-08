# Prompt Design

This document records the prompts used to generate test cases, and how they change as problems are discovered. Update it every time a prompt changes. The code in `app.py` (`SYSTEM_PROMPT`) must match the version marked as current here.

## Goals

The prompt should make the model:

1. Produce only valid JSON in the defined structure.
2. Cover Positive, Negative, and Boundary scenarios.
3. State assumptions instead of silently inventing requirements.
4. Avoid duplicates and invented features.
5. (Phase 6) Ground each test case in retrieved spec text and cite it.

## Prompt v1 (initial draft, baseline)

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

## Current Prompt (v2: in code, baseline measured)

`app.py` runs v2 by default; v1 stays available with `--prompt v1`. v2 was measured in the Phase 3 baseline; see the iteration log below.

Changes from v1:

- Categories are defined by purpose, not outcome. A Boundary case can succeed or fail.
- Test count is 6 to 10, and all three categories are requested.
- For every limit, write three Boundary cases: one below, one exactly at, one above. No limit stated means no Boundary cases.
- Stricter no-invention rule: if only a minimum is stated, do not test a maximum. Unknowns go in `assumptions`.
- Every test case must check something different.
- Steps are plain sentences without numbers, with concrete example values.
- Priority guidance: do not give every test case the same priority.

Full text: see `PROMPT_V2` in `app.py`.

## Iteration Log

Record one row per change. This is the evidence of the prompt engineering work. Fill in results only from real runs.

| Version | Problem observed | Change made | Result |
|---|---|---|---|
| v1 | Initial draft | n/a | 6 runs on the login requirement: 6/6 pure JSON and schema-valid, no fences. Boundary cases in only 2/6 runs. Invented or wrong content in 6/6 (e.g. "email is verified", password complexity rules, a 20-character maximum, a "password too long" error). Near-duplicate test cases in 3/6, with one run producing five variations of "invalid password". |
| v2 | Boundary cases missing; invented rules; duplicates | Category definitions by purpose; 6-10 cases; limit / one-below / one-above rule; stricter no-invention rule with an assumptions escape hatch; distinct-cases rule; priority guidance | Phase 3 baseline, 5 runs x R1-R5, `qwen2.5:3b` (see evaluation.md). Schema valid 21/25 to 24/25; all 3 categories 15/25 to 24/25. Boundary correct 0/16 to 3/19 runs, so mostly unfixed: wrong or missing values, wrong expected results. Duplicates 5/101 to 22/146 cases. Invented cases 16/101 to 30/146, worst on R5 (8/18 to 20/31). |
| v3 | v2 invents limits when none exist (R5 gets Boundary cases in 5/5 runs), pads to 6-10 cases and duplicates, and still misses exact boundary values | `[change]` | `[result]` |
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
