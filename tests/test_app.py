"""Unit tests for app.py. No Ollama needed: model calls are faked."""

import io
import json
import socket
import urllib.error

import pytest

import app


def make_case(**overrides):
    case = {
        "test_case_id": "TC001",
        "category": "Positive",
        "scenario": "Login with valid credentials",
        "preconditions": "A registered user account exists.",
        "steps": ["Open the login page.", "Enter valid credentials.", "Click Login."],
        "expected_result": "The user is redirected to the dashboard.",
        "priority": "High",
    }
    case.update(overrides)
    return case


def make_data(**overrides):
    data = {
        "assumptions": ["A registered user account exists."],
        "test_cases": [make_case()],
    }
    data.update(overrides)
    return data


# --- validate_requirement ---------------------------------------------------


def test_requirement_empty():
    assert app.validate_requirement("") == "Requirement cannot be empty."


def test_requirement_whitespace_only_is_rejected():
    assert app.validate_requirement("   ") is not None


def test_requirement_too_short():
    error = app.validate_requirement("too short")  # 9 characters
    assert error is not None
    assert "too short" in error
    assert "9 characters" in error


def test_requirement_at_minimum_length_is_accepted():
    assert app.validate_requirement("a" * app.MIN_REQUIREMENT_LENGTH) is None


def test_requirement_one_below_minimum_is_rejected():
    assert app.validate_requirement("a" * (app.MIN_REQUIREMENT_LENGTH - 1)) is not None


def test_requirement_normal_text_is_accepted():
    text = "Users log in with email and password. Password must be at least 8."
    assert app.validate_requirement(text) is None


# --- clean_response ---------------------------------------------------------


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ('{"a": 1}', '{"a": 1}'),
        ('  {"a": 1}\n', '{"a": 1}'),
        ('```json\n{"a": 1}\n```', '{"a": 1}'),
        ('```\n{"a": 1}\n```', '{"a": 1}'),
        ('```JSON\n{"a": 1}\n```', '{"a": 1}'),
        ('Here you go:\n```json\n{"a": 1}\n```\nHope it helps.', '{"a": 1}'),
        ('Sure! {"a": 1} Done.', '{"a": 1}'),
        ('x {"a": {"b": 2}} y', '{"a": {"b": 2}}'),
        ("no json here", "no json here"),
    ],
    ids=[
        "plain",
        "whitespace",
        "fence-json",
        "fence-no-label",
        "fence-uppercase",
        "text-around-fence",
        "text-around-object",
        "nested-object",
        "no-json",
    ],
)
def test_clean_response(raw, expected):
    assert app.clean_response(raw) == expected


# --- parse_response ---------------------------------------------------------


def test_parse_valid_json():
    data, error = app.parse_response('{"a": 1}')
    assert data == {"a": 1}
    assert error is None


def test_parse_fenced_json():
    data, error = app.parse_response('```json\n{"a": 1}\n```')
    assert data == {"a": 1}
    assert error is None


@pytest.mark.parametrize("raw", ["not json", "", '{"a": 1,}', '{"a": '])
def test_parse_invalid_json(raw):
    data, error = app.parse_response(raw)
    assert data is None
    assert error is not None
    assert "not valid JSON" in error


def test_parse_top_level_array_parses_but_fails_validation():
    data, error = app.parse_response("[1, 2]")
    assert data == [1, 2]
    assert error is None
    assert app.validate_response(data) == ["Top-level JSON value must be an object."]


# --- validate_response ------------------------------------------------------


def test_valid_data_has_no_errors():
    assert app.validate_response(make_data()) == []


def test_empty_assumptions_are_allowed():
    assert app.validate_response(make_data(assumptions=[])) == []


@pytest.mark.parametrize("value", [[], "text", 5, None])
def test_top_level_must_be_object(value):
    assert app.validate_response(value) == ["Top-level JSON value must be an object."]


def test_missing_assumptions():
    data = make_data()
    del data["assumptions"]
    assert app.validate_response(data) == ["Missing field: 'assumptions'."]


@pytest.mark.parametrize("value", ["text", [1], ["ok", 2], {}])
def test_assumptions_wrong_type(value):
    errors = app.validate_response(make_data(assumptions=value))
    assert errors == ["'assumptions' must be a list of strings."]


def test_missing_test_cases():
    data = make_data()
    del data["test_cases"]
    assert app.validate_response(data) == ["Missing field: 'test_cases'."]


@pytest.mark.parametrize("value", [[], "x", {}, 5])
def test_test_cases_must_be_non_empty_list(value):
    errors = app.validate_response(make_data(test_cases=value))
    assert errors == ["'test_cases' must be a non-empty list."]


def test_test_case_must_be_object():
    errors = app.validate_response(make_data(test_cases=["x"]))
    assert errors == ["test_cases[1] must be an object."]


@pytest.mark.parametrize(
    "field",
    [
        "test_case_id",
        "category",
        "scenario",
        "preconditions",
        "steps",
        "expected_result",
        "priority",
    ],
)
def test_missing_required_field_is_reported(field):
    case = make_case()
    del case[field]
    errors = app.validate_response(make_data(test_cases=[case]))
    assert any("is missing" in e and field in e for e in errors)


@pytest.mark.parametrize("category", ["Smoke", "positive", "", None, 5])
def test_invalid_category(category):
    errors = app.validate_response(make_data(test_cases=[make_case(category=category)]))
    assert len(errors) == 1
    assert "invalid category" in errors[0]


@pytest.mark.parametrize("category", app.ALLOWED_CATEGORIES)
def test_all_allowed_categories_pass(category):
    assert (
        app.validate_response(make_data(test_cases=[make_case(category=category)]))
        == []
    )


@pytest.mark.parametrize("priority", ["Critical", "high", "", None, 1])
def test_invalid_priority(priority):
    errors = app.validate_response(make_data(test_cases=[make_case(priority=priority)]))
    assert len(errors) == 1
    assert "invalid priority" in errors[0]


@pytest.mark.parametrize("steps", [[], "Click Login.", [1, 2], ["ok", 2], None])
def test_invalid_steps(steps):
    errors = app.validate_response(make_data(test_cases=[make_case(steps=steps)]))
    assert errors == ["test_cases[1] 'steps' must be a non-empty list of strings."]


@pytest.mark.parametrize("field", ["scenario", "preconditions", "expected_result"])
def test_text_fields_must_be_strings(field):
    errors = app.validate_response(make_data(test_cases=[make_case(**{field: 5})]))
    assert errors == [f"test_cases[1] '{field}' must be a string."]


def test_duplicate_test_case_id():
    cases = [make_case(), make_case(scenario="Another check")]
    errors = app.validate_response(make_data(test_cases=cases))
    assert errors == ["Duplicate test_case_id: 'TC001'."]


def test_unique_test_case_ids_pass():
    cases = [make_case(), make_case(test_case_id="TC002")]
    assert app.validate_response(make_data(test_cases=cases)) == []


@pytest.mark.parametrize("bad_id", [["TC001"], {"id": 1}, 1, None, "", "  "])
def test_invalid_test_case_id_is_reported_and_does_not_crash(bad_id):
    errors = app.validate_response(
        make_data(test_cases=[make_case(test_case_id=bad_id)])
    )
    assert errors == ["test_cases[1] 'test_case_id' must be a non-empty string."]


def test_errors_name_the_failing_test_case():
    cases = [make_case(), make_case(test_case_id="TC002", priority="Urgent")]
    errors = app.validate_response(make_data(test_cases=cases))
    assert len(errors) == 1
    assert errors[0].startswith("test_cases[2]")


# --- check_response and find_warnings ---------------------------------------


def test_check_response_valid():
    data, errors = app.check_response(json.dumps(make_data()))
    assert data == make_data()
    assert errors == []


def test_check_response_invalid_json():
    data, errors = app.check_response("not json")
    assert data is None
    assert len(errors) == 1
    assert "not valid JSON" in errors[0]


def test_check_response_schema_error():
    raw = json.dumps(make_data(test_cases=[make_case(priority="Urgent")]))
    data, errors = app.check_response(raw)
    assert data is None
    assert any("invalid priority" in e for e in errors)


def test_warnings_none_when_all_categories_present():
    cases = [
        make_case(test_case_id="TC001", category="Positive"),
        make_case(test_case_id="TC002", category="Negative"),
        make_case(test_case_id="TC003", category="Boundary"),
    ]
    assert app.find_warnings(make_data(test_cases=cases)) == []


def test_warning_for_missing_boundary():
    cases = [
        make_case(test_case_id="TC001", category="Positive"),
        make_case(test_case_id="TC002", category="Negative"),
    ]
    warnings = app.find_warnings(make_data(test_cases=cases))
    assert warnings == ["No 'Boundary' test cases were generated."]


# --- build_messages ---------------------------------------------------------


def test_build_messages_uses_selected_prompt():
    messages = app.build_messages("Some requirement text", "v1")
    assert messages[0] == {"role": "system", "content": app.PROMPT_V1}
    assert messages[1] == {
        "role": "user",
        "content": "Requirement:\nSome requirement text",
    }


def test_build_messages_default_prompt():
    messages = app.build_messages("Some requirement text")
    assert messages[0]["content"] == app.PROMPTS[app.DEFAULT_PROMPT_VERSION]


# --- generate_test_cases (retry loop, model faked) --------------------------


def test_generate_succeeds_first_try(monkeypatch):
    calls = []

    def fake_call(messages):
        calls.append(list(messages))
        return json.dumps(make_data())

    monkeypatch.setattr(app, "call_ollama", fake_call)
    data, errors, _raw = app.generate_test_cases(
        "Users log in with email and password."
    )
    assert data == make_data()
    assert errors == []
    assert len(calls) == 1


def test_generate_retries_with_validation_errors(monkeypatch):
    monkeypatch.setattr(app, "MAX_RETRIES", 1)
    replies = ["not json", json.dumps(make_data())]
    calls = []

    def fake_call(messages):
        calls.append(list(messages))
        return replies[len(calls) - 1]

    monkeypatch.setattr(app, "call_ollama", fake_call)
    data, errors, _raw = app.generate_test_cases(
        "Users log in with email and password."
    )

    assert data == make_data()
    assert errors == []
    assert len(calls) == 2
    assert calls[1][-2] == {"role": "assistant", "content": "not json"}
    retry_prompt = calls[1][-1]["content"]
    assert "rejected" in retry_prompt
    assert "not valid JSON" in retry_prompt


def test_generate_gives_up_after_retries(monkeypatch):
    monkeypatch.setattr(app, "MAX_RETRIES", 1)
    calls = []

    def fake_call(messages):
        calls.append(list(messages))
        return "not json"

    monkeypatch.setattr(app, "call_ollama", fake_call)
    data, errors, raw = app.generate_test_cases("Users log in with email and password.")

    assert data is None
    assert errors
    assert raw == "not json"
    assert len(calls) == app.MAX_RETRIES + 1


# --- call_ollama (network faked) --------------------------------------------


class FakeResponse:
    def __init__(self, body):
        self._body = body

    def read(self):
        return self._body

    def __enter__(self):
        return self

    def __exit__(self, *exc_info):
        return False


def raises(exc):
    def fake_urlopen(*args, **kwargs):
        raise exc

    return fake_urlopen


def test_call_ollama_returns_message_content(monkeypatch):
    body = json.dumps({"message": {"content": "hi"}}).encode("utf-8")
    monkeypatch.setattr(
        app.urllib.request, "urlopen", lambda *a, **k: FakeResponse(body)
    )
    assert app.call_ollama([]) == "hi"


def test_call_ollama_unexpected_format(monkeypatch):
    monkeypatch.setattr(
        app.urllib.request, "urlopen", lambda *a, **k: FakeResponse(b"{}")
    )
    with pytest.raises(app.OllamaError, match="unexpected format"):
        app.call_ollama([])


def test_call_ollama_server_not_running(monkeypatch):
    exc = urllib.error.URLError(ConnectionRefusedError())
    monkeypatch.setattr(app.urllib.request, "urlopen", raises(exc))
    with pytest.raises(app.OllamaError, match="Cannot connect to Ollama"):
        app.call_ollama([])


@pytest.mark.parametrize(
    "exc",
    [urllib.error.URLError(socket.timeout("timed out")), TimeoutError()],
    ids=["url-error-timeout", "bare-timeout"],
)
def test_call_ollama_timeout(monkeypatch, exc):
    monkeypatch.setattr(app.urllib.request, "urlopen", raises(exc))
    with pytest.raises(app.OllamaError, match="timed out"):
        app.call_ollama([])


def test_call_ollama_model_not_downloaded(monkeypatch):
    body = io.BytesIO(b'{"error": "model \'x\' not found"}')
    exc = urllib.error.HTTPError("http://localhost", 404, "Not Found", None, body)
    monkeypatch.setattr(app.urllib.request, "urlopen", raises(exc))
    with pytest.raises(app.OllamaError, match="not downloaded") as info:
        app.call_ollama([])
    assert f"ollama pull {app.MODEL}" in str(info.value)


def test_call_ollama_other_http_error(monkeypatch):
    body = io.BytesIO(b'{"error": "boom"}')
    exc = urllib.error.HTTPError("http://localhost", 500, "Server Error", None, body)
    monkeypatch.setattr(app.urllib.request, "urlopen", raises(exc))
    with pytest.raises(app.OllamaError, match="HTTP 500: boom"):
        app.call_ollama([])
