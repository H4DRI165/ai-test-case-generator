# Data Model

The application asks the model to return test cases in a fixed JSON structure so the output can be parsed, validated, and later exported.

## Example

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

## Fields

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

## Test Categories

| Category | Purpose | Example (password must be at least 8 characters) |
|---|---|---|
| Positive | Valid input and expected usage | Log in with a valid email and a 10-character password |
| Negative | Invalid input or failure paths | Log in with a wrong password |
| Boundary | Behavior at the limits; may succeed or fail | Password of exactly 7 characters (rejected) vs. exactly 8 characters (accepted) |

## Validation Rules

The application checks that:

1. The response parses as JSON.
2. `test_cases` exists and is a non-empty list.
3. Every test case has all required fields.
4. `category` is one of the three allowed values.
5. `priority` is one of the three allowed values.
6. `steps` is a non-empty list.
7. `test_case_id` values are unique.

Beyond the rules above, the code also checks that `assumptions` is a list of strings, and that `scenario`, `preconditions`, and `expected_result` are strings.

Missing categories are reported as a **warning**, not an error: a requirement may not support all three. Validation covers structure only, not whether the test content is correct.

## Notes

- Priority is the model's suggestion, not a risk assessment.
- Structure is enforced by validation; the correctness of the content still needs human review.
